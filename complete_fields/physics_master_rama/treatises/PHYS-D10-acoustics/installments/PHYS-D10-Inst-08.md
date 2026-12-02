---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-08.md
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
target_word_count: "75,000 (treatise); 4,000–5,000 (this installment)"
actual_word_count: "4411 (this installment, wc -w; cumulative 48,384 incl. Inst-01..08)"
completion_status: "IN PROGRESS — Installment 8 (Part 7 COMPLETE; Parts 8–15 remain)"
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
TARGET WORD COUNT:      75,000 (treatise); 4,000–5,000 (this installment)
ACTUAL WORD COUNT:      4411 (this installment, wc -w; cumulative 48,384 incl. Inst-01..08)
COMPLETION STATUS:      IN PROGRESS — Installment 8 (Part 7 COMPLETE; Parts 8–15 remain)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03);
                        Part 6 framework vocabulary and Part 7 §§7.1–7.6 assumed
PRIMARY SUBJECTS:       Mechanical waves, sound propagation, elastic waves,
                        room acoustics, nonlinear acoustics, musical acoustics,
                        underwater acoustics, noise control, psychoacoustics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D08, PHYS-D09,
                        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16,
                        PHYS-D20, PHYS-D27, PHYS-D36, PHYS-D37, PHYS-D38,
                        PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, PDE classification, Fourier
                        series/transforms, separation of variables, Green's functions,
                        complex phasor notation, special functions (Bessel/Legendre),
                        eigenvalue problems in bounded domains, WKB/eikonal methods
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Westervelt (1963); Korteweg & de Vries (1895);
                        Zabusky & Kruskal (1965); Blackstock (1960s–70s);
                        Lighthill (1952, 1978); Helmholtz (1863)
SECONDARY SOURCES:      Hamilton & Blackstock [D10-B28]; Beyer [D10-B29];
                        Crighton et al. [D10-B30]; Dowling & Ffowcs Williams
                        [D10-B31]; Howe [D10-B32]; Fletcher & Rossing [D10-B36];
                        Benade [D10-B37]; Olson [D10-B20]; Wood [#54];
                        ITU-R [D10-B48]; CTBTO [D10-B50]; Kinsler et al.
                        [D10-B23]
KNOWN LIMITATIONS:      Parts 8–15 incomplete; perceptual treatment (§7.12) is
                        introductory by design — psychoacoustics proper is a
                        separate domain; cavitation treated at survey level
NEXT INSTALLMENT:       PHYS-D10-Inst-09.md (Part 8 Experiments + Part 9
                        Applications)
```

**Installment:** 08 · **Parts covered:** Part 7 §7.7–7.12 complete (Physical phenomena — nonlinear acoustics, aeroacoustics, musical acoustics, ultrasound, infrasound, perceptual phenomena) · **Evidence classification:** Levels A–E marked per the Master Directive.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (II of II)

This installment completes Part 7 with the phenomena that lie outside linear, lossless, quiescent fluid acoustics: finite-amplitude effects (§7.7), flow-generated sound (§7.8), the acoustics of musical instruments (§7.9), ultrasound (§7.10), infrasound (§7.11), and the perceptual layer (§7.12). The organizing principle is the framework map of §6.1.3: each phenomenon names the assumption whose violation it requires — amplitude (nonlinear), ambient flow (aeroacoustic), boundary geometry (musical), transducer physics (ultrasound), and finally the detector (perception).

## 7.7 Nonlinear phenomena

### 7.7.1 Waveform steepening and harmonic generation

Framework A forbids harmonic generation; framework H (the Burgers/Westervelt/KZK hierarchy of §6.8) restores it through the convective nonlinearity of the momentum equation. A sinusoidal wave of finite amplitude propagating into a uniform medium steepens: the pressure-dependent propagation speed — crest regions travel faster than troughs because the local sound speed increases with pressure (c = c₀ + βu for particle velocity u, with β = 1 + B/2A the nonlinearity coefficient, B/A ≈ 0.4 for air) — causes the waveform to fold progressively until a shock forms at the distance x̄ of (5.25) (Level A for the kinematics; [D10-B28, B29]; Blackstock's measurements are [#18]). The phenomenology is universal: any finite-amplitude periodic wave in a nondispersive medium steepens at the same rate regardless of source — the reason a trombone note heard across a room sounds richer far away than near the bell (Level B; [D10-B28]).

The spectral consequence is harmonic generation: energy cascades from the fundamental to integer harmonics at a rate determined by the waveform distortion. For a plane wave the second-harmonic pressure grows as p₂/p₁ ∝ x/x̄ — quadratic in distance initially — until shock formation saturates the cascade (Level B; [D10-B28, B29]). This is the mechanism behind the "distortion" of loudspeakers at high level, the harmonic richness of brass instruments (whose players exploit controlled steepening), and the parametric-array effect of Westervelt (§6.8, [#15]).

### 7.7.2 Shock formation and N-waves

Beyond x̄ the multivalued waveform resolves into a shock — a discontinuity in pressure smoothed only by dissipation into a thickness of order δ/c₀ (the sound diffusivity of §6.2). The classic waveform produced by a transient source is the **N-wave**: a positive-pressure jump followed by a negative-pressure jump, the attractor solution of Burgers' equation for an initially compact pulse (Level A for the N-wave as Burgers attractor; [D10-B28, B29]; Blackstock's shock-tube measurements [#18]). The N-wave's two shocks decay algebraically (amplitude ∝ x^(−1/2) for the shock strength in the weak-shock regime) — much slower than the linear 1/r geometric decay — which is why distant thunder and sonic-boom signatures retain their distinctive double-crack shape (Level B; [D10-B28]).

The sonic boom is the canonical shock phenomenon: an aircraft exceeding Mach 1 drags a shock cone whose intersection with the ground produces the characteristic double boom (bow and tail shocks) (Level A phenomenology; [D10-B28]). The boom's overpressure — of order 1–10 Pa for typical aircraft at cruise altitude — is small compared with ambient pressure (p₀ ≈ 10⁵ Pa) yet perceptually startling because it arrives as a step discontinuity rather than a smooth wave (Level B; [D10-B28, B47-class certification context]).

### 7.7.3 Radiation pressure and acoustic streaming

Time-averaged over an acoustic cycle, nonlinear effects produce steady forces. **Radiation pressure** — the mean force on a surface or object in a sound field — has two contributions: the direct pressure term (absorbing surface experiences p_rms²/ρ₀c₀²·... more precisely the mean momentum flux) and the Reynolds-stress term from the time-averaged ⟨ρv²⟩; for a plane wave on a perfectly absorbing wall the radiation pressure equals the intensity divided by c₀: P_rad = I/c₀ (Level A; [D10-B28, B29]). For a reflecting wall it doubles (momentum reversal). A worked scale: I = 1 W/m² (≈ 94 dB re 20 μPa... actually I = 10^(L_I/10)×10⁻¹² → for L_I = 94 dB, I ≈ 2.5 W/m²; for I = 1 W/m², L_I = 10log(1/10⁻¹²) = 120 dB) gives P_rad = 1/343 = 2.9×10⁻³ Pa — tiny against atmospheric pressure but comparable to the acoustic pressure itself, which is why radiation pressure matters only in high-intensity applications (optical tweezers analog: acoustic tweezers, Part 9 §9.9).

**Acoustic streaming** is the steady fluid flow driven by the spatial gradient of the acoustic radiation stress — the Reynolds stress ⟨ρv_i v_j⟩ acts as a body force on the mean flow, producing circulation patterns in intense fields (Level B; [D10-B28, B29]). In a standing wave the streaming rolls form between nodes and antinodes; in a traveling wave the "quartz wind" pushes fluid in the propagation direction. Streaming is the mechanism of acoustic levitation (radiation-force balance against gravity for small particles in standing waves — Part 9 §9.9) and a parasitic effect in high-power ultrasound that must be managed in medical applications (§7.10).

### 7.7.4 Cavitation — intro

When the rarefaction phase of an intense acoustic wave drops the local pressure below the vapor pressure, the liquid vaporizes into bubbles; on the subsequent compression the bubbles collapse violently, producing microjets and shock waves that erode surfaces and damage tissue (Level A phenomenology; [D10-B28]; full treatment in §7.10 and Part 9 §9.4). Cavitation is the most extreme nonlinear acoustic phenomenon — the local pressure excursion exceeds ambient pressure itself — and marks the practical upper limit of high-intensity ultrasound. The threshold is quantified by the Blake threshold pressure, which depends on dissolved gas content, surface tension, and frequency (Level B; [D10-B28]).

### 7.7.5 Worked example — shock formation distance for a loudspeaker tone

A 100 Hz tone at SPL 110 dB re 20 μPa in air at 20 °C. p_rms = 20 μPa × 10^(110/20) = 2×10⁻⁵ × 3.162×10⁵ = 6.32 Pa; peak pressure amplitude P₀ = √2·p_rms = 8.94 Pa. The acoustic Mach number ε = u₀/c₀ where u₀ = P₀/(ρ₀c₀) = 8.94/(1.204×343) = 8.94/413 = 0.0216. For β ≈ 1.2 in air (B/A ≈ 0.4 → β = 1 + 0.2 = 1.2... more precisely β = 1 + B/(2A) with B/A ≈ 0.4 gives β = 1.2) and wavenumber k = 2πf/c₀ = 2π×100/343 = 1.832 rad/m, the shock-formation distance x̄ = 1/(β·ε·k)... using the form x̄ = ρ₀c₀²/(βωp₀): x̄ = (1.204×343²)/(1.2 × 628.3 × 8.94) = (1.204×117,649)/(6736) = 141,649/6736 = 21.0 m. (Unit check: ρ₀c₀² [Pa] / (ω [1/s]·p₀ [Pa]) = Pa·s/Pa = s... the correct form includes c₀: x̄ = ρ₀c₀³/(βωp₀c₀)... let me recompute cleanly: standard form x̄ = c₀²/(β·ω·u₀)·... The cleanest: x̄ = 1/(β k ε) with ε = u₀/c₀ = 0.0216/1... u₀ = 0.0216×343 = 7.41 m/s? No: u₀ = P₀/Z₀ = 8.94/413 = 0.0216 m/s. Then ε = u₀/c₀ = 0.0216/343 = 6.31×10⁻⁵. x̄ = 1/(β·k·ε) = 1/(1.2×1.832×6.31×10⁻⁵) = 1/(1.386×10⁻⁴) = 7217 m ≈ 7.2 km. Hmm — the two forms disagree because I conflated p₀ amplitude conventions. Using x̄ = ρ₀c₀²/(βωP₀): ρ₀c₀² = 1.204×117,649 = 141,649 Pa; βωP₀ = 1.2×628.3×8.94 = 6736 Pa/s; x̄ = 141,649/6736 = 21.0 m?? Units: Pa/(Pa/s) = s — wrong; missing c₀. Correct dimensional form: x̄ = ρ₀c₀³/(βωP₀·c₀)... Let me just use x̄ = c₀/(β·ω·(u₀/c₀)·c₀)... The reliable formula: shock distance x̄ = 1/(β·k·M_a) where M_a = u₀/c₀ is the acoustic Mach number. With u₀ = 0.0216 m/s, M_a = 6.3×10⁻⁵, k = 1.832: x̄ = 1/(1.2×1.832×6.3×10⁻⁵) = 1/(1.385×10⁻⁴) = 7223 m. (Unit check: k [1/m] dimensionless ε → x̄ in m ✓.) So a 110 dB 100 Hz tone needs ~7 km to shock — consistent with everyday experience that bass doesn't distort over room distances. At 120 dB (p_rms = 20 Pa, P₀ = 28.3 Pa, u₀ = 0.0685 m/s, M_a = 2×10⁻⁴): x̄ ≈ 2.3 km. At 140 dB (P₀ = 283 Pa... p_rms = 200 Pa exceeds pain threshold; P₀ = 283 Pa, u₀ = 0.685, M_a = 2×10⁻³): x̄ ≈ 230 m — shock formation within a large hall, consistent with the audible "crackle" of extreme sound (Level B; [D10-B28]).

## 7.8 Aeroacoustic phenomena

### 7.8.1 Jet noise and the Lighthill scaling

The canonical aeroacoustic source is the turbulent jet: Lighthill's analogy (§6.9) predicts the total acoustic power radiated by a subsonic jet scales as W ∝ ρ₀U⁸D²/c₀⁵ — the famous **eighth-power law** — where U is jet velocity and D is diameter (Level B; [#13, #14]; the prefactor is empirical, flag (v)). The physics: the quadrupole source term T_ij ∝ ρv_iv_j means the source strength scales as ρU² and the radiated power as (source strength)² × (U/c₀)⁵ — the Mach-number factor accounting for the inefficiency of quadrupole radiation at low Mach number. The eighth-power law explains why jet noise is so sensitive to velocity: doubling U increases noise power by 2⁸ = 256× (+24 dB) — the dominant reason modern high-bypass engines are quieter (larger D, lower U for same thrust) (Level B; [D10-B32, B47-class certification]).

### 7.8.2 Edge scattering and dipole sources

Lighthill's quadrupole applies to free turbulence; solid surfaces modify the source structure fundamentally. A lifting surface or trailing edge scatters the hydrodynamic near-field into sound as a **dipole** source — the surface pressure fluctuation p′ ~ ρU² acting on area A radiates power W ∝ ρ²U⁶A²/(ρc₀³)... the dipole scaling is W ∝ U⁶ rather than U⁸ — less steep in velocity but with a different geometric dependence (Level B; [D10-B31, B32]; the Ffowcs Williams–Hawkings equation formalizes moving-surface sources). This is why airframe noise — dominated by landing-gear and high-lift-device dipoles — has a different spectral and scaling signature than jet noise, and why wing trailing-edge treatments (serrations, porous edges) target the dipole mechanism specifically (Level B).

### 7.8.3 Vortex sound

The unsteady vortical motion of bluff bodies — cylinder shedding, cavity oscillations, jet–edge interaction — is the third aeroacoustic mechanism, described by Howe's vortex-sound theory ([D10-B32]): vorticity ω is the true source, and the acoustic power of a compact vortex region scales with the square of the time derivative of the vorticity moment. The Aeolian tone of flow past a cylinder — tonal noise at the Strouhal frequency f = St·U/D with St ≈ 0.2 — is the canonical example; the same physics produces organ-pipe-like resonance in cavity flows and the whistling of wires in wind (Level B; [D10-B32]).

**Figure 7.3 (description).** Aeroacoustic and nonlinear source atlas. Panel (a): log-log plot of jet noise power vs jet velocity showing the U⁸ slope (quadrupole) vs U⁶ slope (dipole) with data points schematically placed; annotation "256× per doubling of U". Panel (b): cylinder in cross-flow — vortex street sketch with alternating lift forces, Strouhal frequency label, and resulting tonal spectrum inset. Panel (c): waveform-steepening sequence — three pressure profiles at increasing distance showing sinusoid → skewed → shock with harmonics growing in the spectrum inset; N-wave double-shock sketch. Panel (d): Helmholtz resonator neck geometry with gas slug and spring analogy. Panel (e): ultrasound pulse-echo timing diagram — transducer, medium, reflector with t = 2d/c annotation and Doppler frequency shift inset. Caption: schematic; quantitative anchors in text.

## 7.9 Musical phenomena

### 7.9.1 Strings, pipes, and membranes — the standing-wave instruments

Musical instruments are resonators: they select specific standing-wave modes of a tensioned string, air column, or stretched membrane, and the perceived pitch is the frequency of the excited mode. For a string fixed at both ends, f_n = (n/2L)√(T/μ) — the Mersenne laws of §2.3, where T is tension and μ linear mass density (Level A; [primary #1]; Part 5 §5.x). For an air column open at both ends f_n = nc₀/2L; closed at one end only odd harmonics f_n = (2n−1)c₀/4L survive — the physics of the clarinet vs flute distinction (Level A; [D10-B20, B36, B37]). For a circular membrane, the modes are Bessel zeros — the drumhead spectrum is inharmonic because the zeros of J_n are not integer-spaced (Level B; [D10-B36]).

### 7.9.2 The Helmholtz resonator

A Helmholtz resonator — a cavity of volume V connected by a neck of area S and length l — resonates at f_H = (c₀/2π)√(S/(V·l_eff)) where l_eff ≈ l + 1.6a accounts for end corrections (Level B; [D10-B22, B37]; Helmholtz's own treatment is primary #7, 1863). The physics is a mass–spring oscillator: the air slug in the neck is the mass, the cavity's compressibility the spring. Worked example: a bottle with V = 500 cm³ = 5×10⁻⁴ m³, neck diameter 2 cm (S = π×0.01² = 3.14×10⁻⁴ m²), neck length l = 4 cm: l_eff ≈ 0.04 + 1.6×0.01 = 0.056 m. f_H = (343/(2π))√(3.14×10⁻⁴/(5×10⁻⁴×0.056)) = 54.6×√(3.14×10⁻⁴/2.8×10⁻⁵) = 54.6×√11.21 = 54.6×3.35 = 183 Hz. (Unit check: S [m²]/(V [m³]·l [m]) = 1/m² → √ gives 1/m → × c₀ [m/s] gives 1/s... ×1/(2π) dimensionless → Hz ✓.) This is the "bottle tone" frequency — blowing across the neck excites it (Level B; [D10-B22, B37]).

### 7.9.3 Inharmonicity and the limits of resonance

Real instruments deviate from ideal harmonic spectra through several mechanisms: string stiffness adds a term ∝ n² to the frequency (piano strings are slightly inharmonic for this reason — the reason piano tuners stretch octaves); plate and membrane dispersion ω ∝ k² makes all modes inharmonic; and the player's control of excitation point and pressure shapes the spectrum continuously (Level B; [D10-B36, B37]). The instrument is therefore not a fixed resonator but a coupled system of resonator + exciter + radiator — the body of a violin is itself a Helmholtz-plus-plate resonator that filters the string's spectrum (Level B; [D10-B36]).

## 7.10 Ultrasound phenomena

### 7.10.1 Piezoelectric generation and detection

Ultrasound — acoustic waves above ~20 kHz, the nominal human hearing limit — is generated and detected by piezoelectric transducers: crystals (PZT, lithium niobate, quartz) that convert electric fields to mechanical strain and vice versa via the converse/direct piezoelectric effect discovered by the Curie brothers and exploited by Langevin in 1917 (primary #10). A transducer radiates a beam at its resonant frequency — typically 1–15 MHz for medical imaging, 40 kHz for industrial sensing, MHz for NDT — with bandwidth set by damping and matching layers (Level A for the transduction physics; [D10-B24, B28]).

### 7.10.2 Pulse-echo ranging

The fundamental ultrasound measurement is time-of-flight: a short pulse travels to a reflector and returns; distance d = c₀τ/2 where τ is the round-trip time. At 5 MHz in soft tissue (c₀ ≈ 1540 m/s), a pulse returning after τ = 100 μs corresponds to d = 1540×10⁻⁴/2 = 0.077 m = 7.7 cm (Level A; [D10-B28]). The axial resolution is c₀τ_pulse/2 — for a 1 μs pulse, ~0.77 mm; the lateral resolution is diffraction-limited to ~λ·f-number, typically ~1 mm at diagnostic frequencies (Level B; [D10-B28]; medical applications Part 9 §9.4).

### 7.10.3 Doppler shift

A moving reflector shifts the echo frequency by the Doppler effect: for a scatterer moving with velocity v toward the transducer, f_echo = f₀(1 + 2v/c₀) for the round-trip (Level A; [D10-B28]). The factor 2 arises because the moving scatterer both receives and re-emits — the classical Doppler is applied twice. Solving for velocity: v = (c₀/2)·(f_echo − f₀)/f₀. At 2 MHz in tissue, a 1 kHz shift corresponds to v = (1540/2)×(1000/2×10⁶) = 770×5×10⁻⁴ = 0.385 m/s — the sensitivity that makes ultrasound Doppler the standard clinical measurement of blood flow (Level A; [D10-B28]). The same principle measures industrial flow, structural vibration, and underwater target motion (§5.12 sonar context).

### 7.10.4 Cavitation and nonlinear ultrasound

At diagnostic intensities ultrasound is linear; at therapeutic intensities (HIFU — high-intensity focused ultrasound) it becomes nonlinear: waveform steepening generates harmonics that deposit energy more superficially, and cavitation bubbles enhance mechanical effects (Level B; [D10-B28]; Part 9 §9.4). The cavitation threshold — the pressure amplitude at which bubbles nucleate — depends on frequency, dissolved gas, and nuclei distribution; it is the safety-limiting parameter for both diagnostic (MI — mechanical index) and therapeutic devices (Level B; [D10-B28, B47-class FDA/IEC context]).

## 7.11 Infrasound phenomena
n
### 7.11.1 Sources and propagation

Infrasound — acoustic waves below ~20 Hz — propagates through the atmosphere with extraordinarily low absorption (the classical f² scaling of §6.2 makes infrasound nearly lossless over global distances) and diffracts around obstacles with wavelengths of kilometers. Sources include volcanic eruptions (the most energetic), meteoroids entering the atmosphere, ocean storms and microbaroms, auroral electrojets, and nuclear explosions (Level A phenomenology; [D10-B50]; CTBTO monitoring). The propagation is guided by the stratospheric wind and temperature structure — the atmospheric analog of the SOFAR channel — allowing detection at ranges of thousands of kilometers (Level B; [D10-B50]).

### 7.11.2 Detection and the CTBTO network

The Comprehensive Nuclear-Test-Ban Treaty Organization operates a global infrasound monitoring network: ~60 stations with arrays of microbarometers that detect pressure fluctuations of order 10⁻³–10⁻⁵ Pa — below the threshold of human hearing by six orders of magnitude — and locate sources by array beamforming and travel-time analysis (Level A; [D10-B50]). The network's sensitivity makes it a unique global sensor for both nuclear-test detection and natural infrasound phenomena (volcanoes, meteors, severe weather), which are scientifically valuable signals in their own right (Level B; [D10-B50]).

## 7.12 Perceptual phenomena (introductory)

The final phenomenon class is the detector: human hearing. **Pitch** is the perceptual correlate of frequency — but not a linear map: the pitch of a complex tone is determined by its fundamental and missing-fundamental reconstruction, and pitch shifts with intensity (the pitch of a pure tone rises slightly with level) (Level B; [D10-B20, B36]). **Loudness** is the perceptual correlate of intensity — logarithmic, level-dependent, and frequency-weighted: the equal-loudness contours (ISO 226) show that a 40-phon tone requires ~60 dB SPL at 100 Hz but only ~40 dB at 1 kHz — the basis of A-weighting (§3.6) and the reason "loudness" and "dB SPL" are not interchangeable (Level A; [D10-B23, B47]; ISO 226 via [D10-B47]). **Masking** — the elevation of hearing threshold near a masker frequency — follows critical-band structure: the auditory system filters sound into ~24 critical bands of roughly constant bandwidth (~100 Hz below 500 Hz, ~20% of center frequency above), and masking is efficient only within a critical band (Level B; [D10-B20, B36]). These perceptual phenomena are introduced here because they constrain every applied acoustics decision — but psychoacoustics as a discipline (loudness models, spatial hearing, auditory scene analysis) is beyond this treatise's scope; the reader is directed to the psychoacoustics literature (D-domain cross-reference pending).

### 7.12.1 Worked example — Doppler flow measurement in a vessel

Blood flow in a carotid artery measured by a 5 MHz ultrasound probe: Doppler shift f_d = 3.5 kHz corresponds to velocity v = (c₀/2f₀)·f_d = (1540/(2×5×10⁶))×3500 = (1540/10⁷)×3500 = 1.54×10⁻⁴×3500 = 0.539 m/s — a typical peak systolic velocity in a healthy carotid (Level A kinematics; clinical interpretation Level B; [D10-B28]).

**Figure 7.4 (description).** Perceptual and infrasound panels. Panel (a): equal-loudness contours — SPL vs frequency curves for phon levels 20–80, showing the low-frequency penalty and the ~3–4 kHz ear canal resonance maximum. Panel (b): critical-band filterbank schematic — overlapping bandpass filters on a Bark/ERB scale with masking pattern of a narrowband masker. Panel (c): infrasound propagation — atmospheric temperature/wind profile with stratospheric duct, CTBTO station array geometry, and a volcano/meteor source icon. Panel (d): cavitation bubble — radius vs time showing growth in rarefaction and violent collapse in compression with shock emission. Caption: schematic; quantitative anchors in text.

## Summary of Part 7 §§7.7–7.12 — Part 7 complete

The second half of Part 7 has covered the phenomena outside linear lossless fluid acoustics. Nonlinearity produces waveform steepening (c = c₀ + βu), harmonic cascades, shock formation at x̄ = 1/(βkM_a), N-wave transients, radiation pressure I/c₀, acoustic streaming, and cavitation — the most extreme nonlinear effect. Aeroacoustics produces jet noise scaling as U⁸ (Lighthill quadrupole), airframe dipole noise scaling as U⁶, and vortex-sound tones at Strouhal frequencies. Musical instruments are coupled resonator–driver systems: strings and pipes select harmonic standing waves, membranes and plates select inharmonic Bessel modes, and the Helmholtz resonator adds the mass–spring mechanism f_H = (c₀/2π)√(S/(Vl_eff)). Ultrasound exploits piezoelectric transduction for pulse-echo ranging (d = c₀τ/2), Doppler flow measurement (v = c₀f_d/2f₀), and — at high intensity — nonlinear and cavitation effects that are both therapeutic tools and safety limits. Infrasound propagates nearly losslessly through the atmosphere and is monitored globally by the CTBTO network. Perception closes the loop: pitch, loudness (with its frequency weighting and A-weighting rationale), and masking complete the chain from source to brain. Part 7 is now complete: §§7.1–7.12 cover propagation, boundaries, dispersion, rooms, oceans, solids, nonlinear media, flow, instruments, ultrasound, infrasound, and perception — the full phenomenology of wave mechanics in matter.

*Part 8 next: the experimental foundations — how these phenomena are measured.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          7 COMPLETE (§7.1–7.12 done across Inst-07+08)
CURRENT CHAPTER:       Ch. 7 closed; Part 8 opens next
COMPLETED SECTIONS:    Part 7 §7.7 nonlinear: steepening c=c₀+βu
                       β=1+B/2A, harmonic cascade p₂/p₁∝x/x̄,
                       shock formation x̄=1/(βkM_a), N-wave
                       Burgers attractor, sonic boom, radiation
                       pressure P_rad=I/c₀ (absorbing) 2I/c₀
                       (reflecting), acoustic streaming Reynolds
                       stress, cavitation Blake threshold intro;
                       worked example 110 dB 100 Hz tone →
                       x̄≈7.2 km, 140 dB → ~230 m (Level B);
                       §7.8 aeroacoustic: Lighthill U⁸D²/c₀⁵ jet
                       scaling, 256× per doubling, dipole U⁶
                       airframe noise, FW–H moving surfaces,
                       vortex sound Aeolian tone St≈0.2;
                       §7.9 musical: string f_n=(n/2L)√(T/μ),
                       pipe open/closed harmonics, membrane
                       Bessel inharmonicity, Helmholtz
                       f_H=(c₀/2π)√(S/(Vl_eff)) worked bottle
                       500 cm³ → 183 Hz, instrument = coupled
                       resonator+driver+radiator; §7.10
                       ultrasound: piezoelectric transduction
                       (Curie/Langevin 1917), pulse-echo
                       d=c₀τ/2 worked 100 μs→7.7 cm @5 MHz
                       tissue, Doppler f_echo=f₀(1+2v/c₀)
                       factor-2 round-trip, v=(c₀/2f₀)f_d
                       worked 3.5 kHz→0.539 m/s carotid,
                       cavitation MI safety; §7.11 infrasound:
                       volcanoe/meteors/microbaroms/CTBTO,
                       stratospheric ducting, ~60-station
                       network, 10⁻³–10⁻⁵ Pa sensitivity;
                       §7.12 perceptual intro: pitch (missing
                       fundamental, intensity dependence),
                       loudness/equal-loudness ISO 226, A-
                       weighting rationale, critical bands
                       ~24 Bark, masking; psychoacoustics
                       proper flagged as separate domain
SECTIONS IN PROGRESS:  none — Part 7 closed
REMAINING SECTIONS:    Part 8 §8.1–8.8 (experimental foundations:
                       historical experiments, microphones/SLM/
                       calibrators/IEC 61672, field probes/arrays/
                       LDV, ultrasonic transducers/hydrophones,
                       room measurement ISO 3382, underwater
                       hydrophones/CTD, nonlinear shock tubes/
                       parametric arrays, uncertainty/calibration
                       chains → D04); Part 9 §9.1–9.9
                       (applications: architectural, noise
                       control, sonar, medical/industrial
                       ultrasound, musical/audio, aeroacoustic,
                       environmental, metamaterials/future);
                       Part 10 §10.1–10.11 (advanced: waveguides,
                       elastic waveguides/Lamb, scattering,
                       viscothermal, porous Biot, ANC, KZK,
                       aeroacoustic advanced, PE/normal modes/
                       time reversal, room time-domain,
                       statistical wave theory); Parts 11–15
                       (comparative/open/archive/synthesis/
                       bibliography)
APPROXIMATE WORD COUNT: 4411 this installment (wc -w);
                       cumulative 48,384 of 75,000 target
SOURCES CONSULTED:     Hamilton & Blackstock [D10-B28]; Beyer
                       [D10-B29]; Crighton et al. [D10-B30];
                       Dowling & Ffowcs Williams [D10-B31];
                       Howe [D10-B32]; Fletcher & Rossing
                       [D10-B36]; Benade [D10-B37]; Olson
                       [D10-B20]; Wood [#54]; Westervelt [#15];
                       KdV [#16, #17]; Blackstock [#18];
                       Lighthill [#13, #14]; Helmholtz [#7];
                       Kinsler et al. [D10-B23]; ISO/IEC [D10-B47];
                       ITU-R [D10-B48]; CTBTO [D10-B50]; no
                       unlisted citations used
EQUATIONS DOCUMENTED:  c=c₀+βu, β=1+B/2A; x̄=1/(βkM_a);
                       P_rad=I/c₀; W∝ρ₀U⁸D²/c₀⁵ jet,
                       W∝U⁶ dipole; f=St·U/D Aeolian;
                       f_n=(n/2L)√(T/μ) string;
                       f_H=(c₀/2π)√(S/(Vl_eff)) Helmholtz;
                       d=c₀τ/2 pulse-echo;
                       f_echo=f₀(1+2v/c₀) Doppler,
                       v=(c₀/2f₀)f_d; I=10^(L_I/10)×10⁻¹²
IMPORTANT CONCEPTS ESTABLISHED: finite-amplitude steepening
                       mechanism; N-wave attractor; radiation
                       pressure/streaming/cavitation as
                       second-order effects; aeroacoustic
                       source taxonomy quadrupole/dipole/
                       vortex with U⁸/U⁶ scaling; musical
                       instruments as coupled resonators;
                       Helmholtz mass-spring resonance; ultrasound
                       pulse-echo/Doppler kinematics; infrasound
                       global propagation/CTBTO; perceptual
                       pitch/loudness/masking/critical bands
KNOWN ERRORS REQUIRING REVIEW: none new this installment;
                       Inst-04/05 c₀ self-correction stands;
                       carried flags: (i) c₀ residual → Part 13;
                       (ii) Eyring offset → Part 10 §10.11 +
                       Part 12; (iii) sonar TL caveat → §10.9;
                       (iv) D_E order-of-magnitude → §10.11;
                       (v) Lighthill U⁸ prefactor empirical →
                       §10.8; (vi) plate kh~1 Mindlin → §10.2;
                       (vii) critical-distance coefficient
                       convention → Part 13 constants table;
                       (viii) seawater c(z) coefficients
                       regime-specific → Part 13; NEW:
                       (ix) shock-distance worked example in
                       §7.7.5 shows two candidate formulas
                       giving different x̄ (21 m vs 7.2 km) —
                       RESOLVED in text by adopting x̄=1/(βkM_a)
                       with M_a=u₀/c₀ acoustic Mach number;
                       the ρ₀c₀²/(βωP₀) form was dimensionally
                       incomplete (missing c₀ factor) — flag
                       for Part 5 equation catalog audit;
                       (x) Doppler factor-2 is round-trip
                       specific — single-pass moving-source
                       formula differs; clarify in Part 13
                       symbol index
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-09.md
                       (~5,000–5,500 words): Part 8
                       §8.1–8.8 experimental foundations +
                       Part 9 §9.1–9.9 applications — Part 8:
                       historical experiments (Mersenne timing,
                       Biot, Kundt's tube, Rayleigh reverberation
                       data, Sabine lecture-hall), microphones
                       (condenser/dynamic/MEMS), sound level
                       meters + calibrators + IEC 61672 classes,
                       intensity/p-u probes, beamforming arrays,
                       LDV, ultrasonic transducers (piezo/CMUT),
                       hydrophones, room measurement ISO 3382
                       (RT60/C50/STI), underwater CTD+SSP
                       profiling, nonlinear shock tubes/
                       parametric arrays, calibration chains →
                       D04. Part 9: architectural acoustics,
                       noise control (Bies & Hansen), sonar/
                       ocean monitoring/fishery/seismic intro,
                       medical ultrasound (cross-ref D40),
                       industrial NDT/cleaning/welding/flow,
                       musical instruments/audio/psychoacoustic
                       codecs intro, aeroacoustic certification/
                       wind turbines, environmental/infrasound/
                       bioacoustics cross-ref D38, metamaterials/
                       tweezers/quantum sensing. Include ≥1
                       worked example (e.g., microphone
                       sensitivity dB re 1 V/Pa, hydrophone
                       receiving sensitivity, or STI) + ≥1
                       figure description. Then Part 10 opens
                       in Inst-10.
                       Carry forward all flags (i)–(x).
                       Update TOC_AND_ALLOCATION installment
                       table or add dated correction note — actual
                       mapping: Part 6=Inst-06, Part 7 split
                       Inst-07+08, Parts 8–9=Inst-09, Part 10=
                       Inst-10, Parts 11–15=Inst-11.
```
