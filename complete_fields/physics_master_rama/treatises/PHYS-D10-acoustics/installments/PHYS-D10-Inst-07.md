---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-07.md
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
target_word_count: "75,000 (treatise); 5,500–6,500 (this installment)"
actual_word_count: "6,266 (this installment, wc -w; cumulative 43,966 incl. Inst-01..07)"
completion_status: "IN PROGRESS — Installment 7 (Part 7 §§7.1–7.6 complete;"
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
TARGET WORD COUNT:      75,000 (treatise); 5,500–6,500 (this installment)
ACTUAL WORD COUNT:      6,266 (this installment, wc -w; cumulative 43,966 incl. Inst-01..07)
COMPLETION STATUS:      IN PROGRESS — Installment 7 (Part 7 §§7.1–7.6 complete;
                        Part 7 §§7.7–7.12 and Parts 8–15 remain)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03);
                        linear elasticity is assumed at the level of stress–strain
                        tensor definitions (D09 cross-reference); Part 6 framework
                        vocabulary (frameworks A–I, model hierarchy §6.11) assumed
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
PRIMARY SOURCES:        Rayleigh, Theory of Sound (1877–78); Sabine (1922/1930);
                        Thorp (1967); Blackstock (1960s–70s); Westervelt (1963)
SECONDARY SOURCES:      Morse & Ingard [D10-B21]; Pierce [D10-B22]; Kinsler et al.
                        [D10-B23]; Beranek [D10-B24]; Kuttruff [D10-B26]; Medwin &
                        Clay [D10-B27]; Hamilton & Blackstock [D10-B28]; Beyer
                        [D10-B29]; Crighton et al. [D10-B30]; Dowling & Ffowcs
                        Williams [D10-B31]; Howe [D10-B32]; Urick [D10-B33];
                        Jensen et al. [D10-B34]; Irvine [D10-B40]; Graff [D10-B41];
                        Miklowitz [D10-B42]; Achenbach [D10-B43]; Junger & Feit
                        [D10-B44]; Godin [D10-B45]; ISO/IEC/ANSI [D10-B47];
                        Darrigol [D10-B52]
KNOWN LIMITATIONS:      Parts 7 §7.7–7.12 and Parts 8–15 incomplete; phenomena
                        descriptions are survey-level pending deeper Part 10
                        treatments
NEXT INSTALLMENT:       PHYS-D10-Inst-08.md (Part 7 §7.7–7.12 — nonlinear,
                        aeroacoustic, musical, ultrasound, infrasound, perceptual
                        phenomena)
```

**Installment:** 07 · **Parts covered:** Part 7 §7.1–7.6 (Physical phenomena in the first half of the survey — propagation and spreading, boundaries and transmission, dispersion, room acoustics, underwater acoustics, elastic waves in solids) · **Evidence classification:** Levels A–E marked per the Master Directive.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (I of II)

Parts 4–6 supplied the mathematics and the frameworks; Part 7 asks what those frameworks *do* — the observable phenomena they predict and the mechanisms that generate them. This installment covers the first six phenomenon classes: how waves spread (§7.1), what boundaries do to them (§7.2), where dispersion enters (§7.3), what happens inside enclosures (§7.4), what is special about water (§7.5), and how waves behave in solids (§7.6). The remaining phenomenon classes — nonlinearity, aeroacoustics, musical instruments, ultrasound, infrasound, perception — close Part 7 in the next installment. Throughout, each phenomenon is anchored to the framework of Part 6 that predicts it: where the phenomenon is a *linear, lossless, fluid* effect it is framework A; where it requires losses, geometry, elasticity, or finite amplitude the framework is named explicitly.

## 7.1 Wave propagation phenomena

### 7.1.1 Plane, spherical, and cylindrical spreading

The simplest propagation solutions of the wave equation are the three canonical geometries, distinguished by the symmetry of the source and the dimensionality of the medium. **Plane waves** — p′(r,t) = f(t − n̂·r/c₀) — arise from sources large compared with the wavelength (or far from compact sources) and carry constant intensity: energy conservation requires no geometric spreading, so I = p_rms²/Z₀ stays constant along the ray (Level A; [D10-B21, D10-B22]). **Spherical waves** from a point source in three dimensions conserve total power: since the wavefront area grows as 4πr², the intensity falls as I(r) = W/(4πr²) and the pressure amplitude as |p| = (ρ₀c₀k/(4π))·(W-related factor)/r — the characteristic 1/r amplitude decay, equivalently 6.02 dB per doubling of distance in pressure level and 6.02 dB per doubling in intensity level (Level A; [D10-B21]; worked examples in §5.8). **Cylindrical waves** — the appropriate geometry for line sources in three dimensions or point sources in two — have wavefronts of circumference 2πr and amplitude ∝ 1/√r, giving 3.01 dB per doubling in pressure (Level A; [D10-B21]).

These spreading laws are not approximations but exact statements about solutions of the *homogeneous* wave equation in unbounded media. They carry an implicit assumption worth stating: the source must be compact relative to the observation distance (r ≫ source dimension), and no boundaries may intervene. Real propagation adds three systematic corrections — absorption (framework B, α from (6.3) and relaxation), geometric spreading beyond the asymptotic regime (near-field corrections of order (ka)⁻¹ for a source of characteristic size a), and refraction where c₀ varies (§7.5). The spreading laws therefore serve as the *baseline* against which all propagation anomalies are measured: a measured level exceeding the 6.02 dB/doubling law signals focusing, ducting, or a boundary; a faster decay signals absorption or destructive interference.

### 7.1.2 Diffraction — wave theory's distinctive content

Diffraction is the phenomenon that separates wave acoustics from ray acoustics: where rays predict sharp shadows and caustics, the wave field penetrates them. The canonical problem is the semi-infinite rigid screen: a plane wave incident on a half-plane produces, in the geometric-optics limit, a sharp shadow boundary; the exact solution (Sommerfeld's problem, solved in closed form for acoustics by Rayleigh and others) shows the field in the shadow decays smoothly and the field just inside the geometrical shadow is governed by a Fresnel-integral transition whose width scales as √(λ·distance) (Level A; [D10-B21, D10-B22]; framework D of §6.4). The physical mechanism is Huygens' principle — every point of the wavefront is a secondary source — which the Kirchhoff–Helmholtz integral (6.5) makes precise: the field at any point is the superposition of contributions from the entire wavefront, not merely the ray connecting source to receiver.

Two practical signatures matter. First, **Fresnel zones**: for a source–receiver path of length L, the first Fresnel zone has radius r_F1 = √(λL/2) at its midpoint; obstacles smaller than the zone radius produce weak shadowing, obstacles larger than it produce near-geometric shadows. The criterion explains why low frequencies diffract around buildings (λ = 343/100 ≈ 3.4 m at 100 Hz) while high frequencies cast sharp shadows (λ ≈ 3.4 cm at 10 kHz) — the entire basis of noise-barrier design, where barrier effectiveness is governed by Fresnel-zone clearance rather than height alone (Level B; [D10-B22, D10-B24]; ISO 9613 barrier models in [D10-B47]). Second, **edge diffraction** is the dominant mechanism by which sound enters shadow zones — diffraction around barrier tops and building edges — and is treated quantitatively by the geometrical theory of diffraction (Keller's GTD, cited in §6.3) which attaches diffracted rays to geometrical rays with frequency-dependent coefficients (Level C; [D10-B30]).

### 7.1.3 Interference — coherent superposition

Two coherent sources produce interference: at points where path lengths differ by integer wavelengths the fields add in phase (constructive, level +6 dB for equal amplitudes); where they differ by half-integer wavelengths the fields cancel (destructive). For *incoherent* sources — independent emitters with uncorrelated phases — intensities add instead of amplitudes, and the mean level rises only 3 dB for two equal sources (Level A; §5.8's 10logΣ10^{L_i/10} law, [D10-B21]). The distinction between coherent and incoherent addition is the single most consequential practical rule in applied acoustics: it determines whether doubling a loudspeaker array doubles perceived loudness at a point (+3 dB incoherent vs +6 dB coherent at antinodes) and whether two machines' noise adds energetically or interferometrically.

Interference in extended media produces standing waves — the spatial pattern of nodes and antinodes — which is §7.1.4's subject. In bounded geometries interference becomes modal structure (§7.4). In random media it becomes scintillation and the statistical field of §6.6.

### 7.1.4 Standing waves

When two counter-propagating waves of equal amplitude and frequency occupy a region, they form a standing wave: p′(x,t) = 2P₀ cos(kx) sin(ωt) for pressure-release boundaries at x = 0, L, with nodes (pressure nodes for rigid boundaries the velocity nodes interchange) spaced λ/2 apart. In one dimension between rigid walls the resonant frequencies are f_n = nc₀/(2L), n = 1, 2, ...; in three dimensions the modal spectrum generalizes to (5.x)'s cavity formula. Standing waves are interference made spatially permanent: they are the mechanism of musical resonance (§7.9), room coloration (§7.4), and the comb-filter effects in audio. Their practical signature — a listener moving through a room hears level vary sinusoidally with position — is the most commonly experienced interference phenomenon (Level A; [D10-B21, B22]).

### 7.1.5 Worked example — Fresnel-zone clearance for a highway noise barrier

A road-noise barrier of height h_b stands midway between a line of traffic (treated acoustically as the source) and a receiver house at distance L = 100 m, with the barrier top 2.0 m above the direct line-of-sight path. Evaluate whether the barrier blocks 1 kHz sound.

Step 1 — wavelength: λ = c₀/f = 343 m/s / 1000 Hz = 0.343 m.

Step 2 — Fresnel-zone radius at midpoint for the source–receiver path: r_F1 = √(λL/2) = √(0.343 × 100/2) = √17.15 = 4.14 m. (Unit check: λ [m] × L [m] under a square root → m ✓.)

Step 3 — clearance: the barrier top protrudes only 2.0 m into the 4.14 m first Fresnel zone — i.e., the obstacle blocks less than half the zone's effective height. Fresnel-zone theory predicts substantial diffraction over the top; the received level will be only modestly reduced (typical measured reductions for such geometries are of order 3–8 dB at 1 kHz depending on exact geometry; Level C — full calculation requires ISO 9613-4 diffraction coefficients [D10-B47] or BEM).

Step 4 — frequency scaling: at 100 Hz, λ = 3.43 m, r_F1 = √(3.43×100/2) = √171.5 = 13.1 m — the same 2 m barrier blocks only ~15% of the zone; low frequencies diffract over essentially freely. At 4 kHz, λ = 0.086 m, r_F1 = √(0.086×50)... more precisely √(0.086×100/2) = √4.3 = 2.07 m — the barrier now just fills the zone and becomes effective. Conclusion: barrier height adequate at 4 kHz is grossly inadequate at 100 Hz — the classic explanation of why traffic-noise barriers underperform at low frequencies (Level B; [D10-B22, D10-B24, B47]).

**Figure 7.1 (description).** Three-panel propagation diagram. Panel (a): spherical wavefronts from a point source with 1/r amplitude contours labeled; cylindrical wavefronts from a line source with 1/√r contours. Panel (b): plane wave incident on a semi-infinite screen — geometric shadow boundary (dashed) vs exact field with smooth transition region shaded and labeled "Fresnel transition ~√(λL)"; inset shows first Fresnel-zone ellipsoid around the direct ray with an obstacle drawn inside it. Panel (c): two-source interference — hyperbolic nodal lines (destructive) and antinodal lines (constructive) for coherent sources; a vertical slice showing sinusoidal level variation with position for a standing wave between rigid walls. Caption: all panels are schematic solutions of framework A (Level A for (a), (c); Level B for (b) diffraction magnitudes).

## 7.2 Reflection and transmission at boundaries

### 7.2.1 Impedance mismatch and the reflection coefficient

When a plane wave encounters a boundary between media of characteristic impedances Z₁ and Z₂, the pressure reflection coefficient for normal incidence is R_p = (Z₂ − Z₁)/(Z₂ + Z₁) and the intensity reflection coefficient is R_I = |R_p|² (Level A; Part 5 §5.7). Two limits organize the phenomenology: the **rigid boundary** (Z₂ → ∞, e.g., a massive wall at low frequency) gives R_p → +1 — pressure doubles at the surface and the particle velocity vanishes; the **pressure-release boundary** (Z₂ → 0, e.g., the air–water interface from the air side, or an open end of a tube) gives R_p → −1 — pressure cancels and velocity doubles (Level A; [D10-B21, B22]). Real boundaries interpolate through the impedance boundary condition of §6.1, with the locally-reacting impedance Z_b(ω) determining frequency-dependent reflection.

The air–water interface deserves emphasis because it illustrates the impedance asymmetry that drives all underwater acoustics: Z_air ≈ 415 Pa·s/m vs Z_water ≈ 1.48×10⁶ Pa·s/m at 20 °C — a ratio of ~3600 (Level A; [D10-B27, B33]). A sound wave in air striking the water surface reflects with |R_p| ≈ 0.9994 — essentially total reflection — while the small transmitted fraction carries only ~(4Z₁Z₂/(Z₁+Z₂)²) ≈ 0.11% of the intensity. Conversely, a wave in water hitting the surface from below also reflects almost totally. This near-total reflection is why the ocean surface is acoustically hard from below despite being pressure-release-like from above — and why sonar is unaffected by surface "leakage" but strongly affected by surface *scattering* of the rough interface.

### 7.2.2 Transmission loss through partitions

For a partition of mass per unit area m″ separating two fluids of equal impedance, the mass law gives the field-incidence transmission loss TL ≈ 20 log₁₀(ωm″/2Z₀) for ωm″ ≫ 2Z₀ (Level B; §5.x's carried formula; [D10-B21, B24]). The physics: a thin partition responds to the pressure difference across it as a driven oscillator; below its coincidence frequency (§7.2.3) it is stiffness/mass-controlled and TL rises 6 dB per octave; the mass law fails near coincidence and for porous/decoupled constructions. Real partitions deviate systematically — stiffness-controlled at low frequency, coincidence-dip at the critical frequency, and edge/flanking transmission that caps achievable TL — which is why measured partition TL curves exhibit the characteristic "coincidence dip" that pure mass law misses (Level B; [D10-B24, B38-class content via Bies & Hansen is cited at Part 9; framework B boundary losses of §6.2 apply at high frequency).

### 7.2.3 The coincidence effect

The coincidence (critical) frequency is where the trace wavelength of an obliquely incident wave matches the bending wavelength of a panel: f_c = c₀²/(1.8·h·c_L) for a thin plate of thickness h and longitudinal wave speed c_L in the plate material (Level B; [D10-B22, B24]). At coincidence the panel offers essentially no impedance mismatch — the bending wave is driven resonantly and transmission loss collapses, often by 10–20 dB below the mass-law prediction. For a 6 mm gypsum board (c_L ≈ 3500–4000 m/s in the panel): f_c ≈ (343²)/(1.8 × 0.006 × 3600) ≈ 117,649/(38.9) ≈ 3000 Hz — squarely in the speech-intelligibility band, which is why single-leaf partitions always have an audible coincidence weakness that double-leaf or damped constructions are designed to avoid (Level B; worked numbers Level C pending material constants). The phenomenon is the acoustic analog of the "coincidence dip" in vibration isolation and the reason λ/2-spacing rules of thumb in double glazing are set by the coincidence frequency of the glass.

### 7.2.4 Reflection from extended surfaces — specular vs diffuse

A boundary rough on the scale of the wavelength scatters specularly reflected energy into other directions; a boundary smooth on the wavelength scale reflects specularly (angle of reflection = angle of incidence). The transition is governed by the Rayleigh roughness criterion: a surface is acoustically smooth when the rms roughness height σ_h satisfies kσ_h ≲ 0.5, i.e., σ_h ≲ λ/(4π) (Level B; [D10-B21, B27] for the underwater version). This single criterion explains why the same concrete wall is a mirror at 100 Hz (λ = 3.4 m) and diffusely scattering at 10 kHz (λ = 3.4 cm), why concert-hall surfaces are diffusors at high frequency but specular at low, and why the ocean surface — with wave heights of meters — is a diffuse scatterer at all sonar frequencies while a calm laboratory water surface is a near-perfect mirror (Level B; [D10-B27, B33]).

## 7.3 Dispersion phenomena

### 7.3.1 Sources of dispersion

Dispersion — frequency-dependent phase velocity — arises whenever the wave equation acquires terms beyond c₀²∇²p = ∂²p/∂t². Three mechanisms dominate acoustics. (i) **Boundaries**: waveguides and plates quantize the transverse wavenumber, yielding ω(k) relations that are nonlinear — e.g., the plate bending dispersion ω = √(D/ρ_s)k² of §6.11, where phase velocity ω/k = √(D/ρ_s)·k grows with frequency (Level A within Kirchhoff plate theory; [D10-B40, B41]). (ii) **Relaxation**: molecular vibrational relaxation (§6.2.3) makes the effective stiffness frequency-dependent, producing slight dispersion alongside absorption — the Kramers–Kronig consistency between the two is a Level A constraint of linear response theory. (iii) **Geometry of stratification**: in media with c₀(z), different frequency components sample the profile differently and their effective velocities differ — a form of *geometric* dispersion distinct from the constitutive kind. Level A for the mechanisms; their magnitudes are Level B/C.

### 7.3.2 Waveguide dispersion

In a duct of cross-section supporting discrete modes, each mode has a cutoff frequency f_c and a propagation constant β(ω) = √(k² − k_c²) for ω > ω_c. The axial phase velocity c_ph = ω/β exceeds c₀ and diverges at cutoff; the group velocity c_g = dω/dβ is less than c₀ and vanishes at cutoff — the product c_ph·c_g = c₀² (Level A; [D10-B21, B22]). The physical consequence is modal dispersion: a broadband pulse launched into a duct arrives as a train of mode arrivals, lowest mode first (it has the highest group velocity), each dispersed according to its own β(ω). This is the acoustic analog of optical-fiber dispersion and the reason waveguide acoustics (Part 10 §10.1) treats each mode separately: the multimode field is a superposition of dispersive channels.

### 7.3.3 Plate and interface dispersion

The bending-wave dispersion ω ∝ k² of thin plates is the most consequential dispersion relation in structural acoustics: it makes group velocity half the phase velocity (c_g = 2c_ph for ω ∝ k²), generates the coincidence effect of §7.2.3 (where trace and bending wavenumbers match), and produces the inharmonicity of musical membranes and plates (§7.9). At a fluid–solid interface, the slowest surface wave — Rayleigh — has a speed c_R ≈ 0.92–0.95 c_T depending on Poisson ratio (Level A; the implicit Rayleigh equation of Part 5 §5.9), below both bulk-wave speeds; water-loaded interfaces additionally support the Scholte wave at the fluid–solid boundary, slower still (Level B; [D10-B27, B40, B42]). Dispersion at interfaces is the mechanism underlying seismo-acoustic coupling: earthquakes and underwater explosions couple inefficiently to the water column precisely because most elastic energy travels as interface-guided rather than radiating compressional waves.

### 7.3.4 Worked example — group-velocity dispersion of the first mode in a duct

A rectangular duct 0.2 m × 0.1 m carries the (1,0) mode with cutoff f_c = c₀/(2a) for width a = 0.2 m: f_c = 343/(2×0.2) = 857.5 Hz. At f = 2 kHz the free-space wavenumber is k = 2πf/c₀ = 2π×2000/343 = 36.63 rad/m; the mode cutoff wavenumber k_c = 2πf_c/c₀ = 15.71 rad/m. Then β = √(k² − k_c²) = √(1341.8 − 246.8) = √1095 = 33.09 rad/m.

Phase velocity: c_ph = ω/β = 2π×2000/33.09 = 12,566/33.09 = 379.7 m/s.
Group velocity: c_g = dω/dβ = c₀²/c_ph = 343²/379.7 = 117,649/379.7 = 309.8 m/s. (Unit check: ω [rad/s] / β [rad/m] = m/s ✓; rad dimensionless.)

Verification: c_ph·c_g = 379.7 × 309.8 = 117,611 ≈ c₀² = 117,649 ✓ (rounding). At cutoff (f → f_c⁺), β → 0, c_ph → ∞, c_g → 0 — the mode carries energy arbitrarily slowly just above cutoff, which is why duct higher-order modes appear "late" in impulse responses (Level A; [D10-B21, B22]).

## 7.4 Room acoustics phenomena

### 7.4.1 Reverberation

Sound in an enclosure persists after the source stops because energy is trapped between boundaries: the reverberation time T₆₀ — the time for energy density to decay by 60 dB — is governed by Sabine's formula T₆₀ = 0.161V/ΣαS in SI units (Level A for the formula's empirical status; [primary #11, #12]; Part 5 §5.10). The phenomenology is richer than the formula: real decays are often multi-exponential — an initial fast decay of early reflections followed by a slower late-field decay governed by the diffuse-field absorption — and coupled spaces (a reverberant room opening into an anechoic one) produce characteristic two-slope decays that pure Sabine misses (Level B; [D10-B26]; the statistical machinery of §6.6 predicts the single-exponential limit and its failure modes).

### 7.4.2 Absorption and the critical distance

Absorption converts acoustic energy to heat at boundaries (porous absorbers, panel absorbers, audience) and in the air itself (framework B losses, negligible at audio frequencies over room dimensions). The **critical distance** r_c — also called the reverberation radius — is where direct sound and reverberant-field sound are equal in intensity: below r_c the direct field dominates and speech/intelligibility is good; above it the diffuse field dominates and levels become position-independent but quieter-detail is masked. For a source of power W in a room with reverberation time T₆₀, r_c ≈ 0.057√(W·T₆₀/V)·... more usefully r_c ≈ 0.14√(Q·V/T₆₀) with Q the directivity factor (Level B; [D10-B24, B26]). Worked example for a 200 m³ room with T₆₀ = 1.0 s and omnidirectional source: the reverberant intensity at distance r in the diffuse field is I_rev = W·4/(c₀·ΣαS)·... using ΣαS = 0.161V/T₆₀ = 0.161×200/1.0 = 32.2 m²: I_rev = 4W/(c₀ΣαS) = 4W/(343×32.2) = W/2758 (W/m² per W of source power). Direct intensity I_dir = W/(4πr²). Setting equal: 1/(4πr²) = 1/2758 → r² = 2758/(4π) = 219.3 → r_c = 14.8 m. (Unit check: I in W/m²; W cancels ✓.) Interpretation: in this fairly live room the reverberant field dominates beyond ~15 m — concert-hall design targets r_c ≈ 2–4 m for speech sources, achieved by higher absorption or directional sources (Level B; [D10-B24, B26]).

### 7.4.3 Modes and the Schroeder crossover

Below the Schroeder frequency f_sch = 2000√(T₆₀/V) the room supports resolvable discrete modes (§6.7); above it modes overlap into the statistical field (§6.6). The crossover is where modal overlap M(f) ≈ 3 — three modes within a bandwidth of 1/T₆₀ (Level B; [D10-B26]). Below f_sch a room sounds "boomy" at modal frequencies and dead between them; above it the response smooths statistically but coloration persists through the frequency-dependent absorption and the air absorption rising ∝ f² (Level A/B; [D10-B23, B26]).

### 7.4.4 Flutter echo and related discrete-reflection phenomena

A flutter echo is the audible repetition produced by a single strong specular reflection returning after a delay exceeding ~50–100 ms — the auditory system resolves it as a distinct echo rather than reverberation (Level B; [D10-B24, B26]). It requires a large smooth surface at distance d giving delay τ = 2d/c₀ — a 10 m path difference gives τ ≈ 58 ms, right at the echo threshold. Flutter echoes are a pathological case of what ray acoustics (§6.3) predicts generally: discrete strong arrivals in an otherwise diffuse field. Their cure — diffusing or absorbing the offending surface — is a standard architectural-acoustics intervention (Level B).

### 7.4.5 Worked example — modal spacing in a small room

A rectangular room 5 m × 4 m × 3 m (V = 60 m³) at 20 °C: modal density dN/df = 4πVf²/c₀³ (Weyl, §6.7) = 4π×60×f²/343³ = 753.98×f²/4.035×10⁷ = 1.869×10⁻⁵·f² modes/Hz. At f = 100 Hz: dN/df = 0.187 modes/Hz → mean modal spacing ≈ 5.3 Hz. For T₆₀ = 0.4 s the modal bandwidth is ~1/T₆₀ = 2.5 Hz, so overlap M ≈ 0.187×2.5 ≈ 0.47 < 1 — well below Schroeder (f_sch = 2000√(0.4/60) = 2000×0.0816 = 163 Hz). Below ~163 Hz this room responds mode-by-mode: distinct resonances at f_{nml} = (c₀/2)√[(n/5)²+(m/4)²+(l/3)²]; the lowest non-trivial mode (n=1,m=0,l=0) is at 343/(2×5) = 34.3 Hz — below the room's useful band but the (0,1,0) mode at 42.9 Hz and (0,0,1) at 57.2 Hz produce audible "boom" if T₆₀ is long at those frequencies (Level B; [D10-B21, B26]).

## 7.5 Underwater acoustics phenomena

### 7.5.1 The ocean sound-speed profile and refraction

Sound speed in seawater c(z) ≈ 1449 + 4.6T − 0.055T² + 0.00029T³ + (1.34 − 0.01T)(S−35) + 0.016z m/s (T in °C, S in ‰, z in m depth; Level B empirical formula; [D10-B27, B33]) varies with temperature, salinity, and pressure — typically decreasing with depth in the warm surface layer (thermocline) then increasing with pressure below ~1000 m. The resulting sound-speed profile creates a minimum near 1000 m depth — the axis of the **SOFAR channel** (SOund Fixing And Ranging) — where rays are trapped by refraction, propagating with very low loss over thousands of kilometers (Level A phenomenon; [D10-B27, B33, B34]). The mechanism is the acoustic analog of optical fiber guidance: rays launched near the channel axis oscillate about it rather than escaping to the surface or bottom.

### 7.5.2 Surface and bottom interaction

The pressure-release sea surface (from below, Z_water/Z_air ≈ 3600 → R_p ≈ −0.9994) reflects with phase inversion; the seafloor — ranging from soft mud (low impedance, partial absorption) to hard basalt (high impedance, near-rigid) — reflects with coefficients from ~0 to +1 depending on grazing angle and sediment properties (Level B; [D10-B27, B33]). Bottom interaction is the dominant loss mechanism in shallow water: each bottom bounce removes energy, and the interplay of surface and bottom reflections creates the Lloyd's-mirror interference pattern — alternating zones of constructive and destructive interference between direct and surface-reflected paths (Level A for the pattern; [D10-B27]). The pattern's fringe spacing Δr ≈ λ·r/(2h) for source/receiver depth h explains the characteristic striations in shallow-water transmission-loss data.

### 7.5.3 Scattering from bubbles and organisms

The ocean contains scatterers across all scales: microbubbles (resonant at MHz), fish schools and zooplankton (Rayleigh-to-Mie scattering depending on ka), and surface/bottom roughness (boundary scattering). The scattering cross-section of a resonant bubble exceeds its geometric cross-section by orders of magnitude near its Minnaert resonance f₀ = (1/2πa)√(3γp₀/ρ₀) — for a 100 μm radius bubble in water at 1 atm, f₀ ≈ (1/(2π×10⁻⁴))√(3×1.4×10⁵/1000) ≈ 1592×√420 ≈ 32.6 kHz (Level B; [D10-B27, B33]) — making bubble clouds powerful scatterers and absorbers at ultrasonic frequencies. Biological scattering (swim bladders are the dominant fish-scattering mechanism) underlies fisheries acoustics: echo-sounder returns quantify fish biomass because the swim bladder's gas-filled volume provides a large acoustic contrast (Level B; [D10-B27]).

### 7.5.4 Worked example — SOFAR channel trapping condition

For a ray to be trapped in the SOFAR channel it must satisfy the ray invariant: the horizontal slowness p = cosθ/c(z) remains constant, where θ is the grazing angle. Trapping requires the ray's turning points (where θ → 90° locally, i.e., c(z) = c_min/p) to exist above and below the channel axis. For a source at the axis depth z₀ where c = c_min, a ray launched at grazing angle θ₀ has p = cosθ₀/c_min. It turns where c(z) = c_min/cosθ₀. Since c increases away from the axis in both directions, any θ₀ < 90° produces two turning points symmetric about z₀ — trapping is guaranteed for all launch angles except exactly horizontal... more precisely, rays with θ₀ sufficiently large turn shallow and deep; only rays with θ₀ near 90° (nearly vertical) escape. The channel therefore accepts a wide angular sector. For θ₀ = 10° from horizontal: turning points where c = c_min/cos10° = c_min/0.985 = 1.015·c_min — a 1.5% sound-speed excess, reached roughly ±50–100 m from the axis in typical profiles (Level C — profile-dependent). Horizontal range per bounce ~ 2×(depth excursion)/tanθ₀ ≈ 2×100/0.176 ≈ 1130 m per cycle; over 5000 km this permits ~4400 cycles with only boundary losses at the turning points — none, since turning is refractive not reflective — which is why SOFAR propagation achieves such extraordinary range (Level A phenomenology; [D10-B27, B33, B34]).

## 7.6 Elastic-wave phenomena in solids

### 7.6.1 Wave types and their polarization

In isotropic elastic solids three bulk wave types propagate (§6.5): compressional P waves (polarization parallel to propagation, speed c_L = √((λ+2μ)/ρ)), shear S waves (polarization perpendicular, speed c_T = √(μ/ρ), two degenerate polarizations), and — at free surfaces — Rayleigh waves (elliptical retrograde particle motion, speed c_R satisfying the implicit Rayleigh equation, c_R < c_T) plus, at fluid–solid or layered interfaces, Scholte and Love waves (Level A; [D10-B40–B43]). The ordering c_L > c_T > c_R is universal for Poisson ratios in the physical range −1 < ν < 0.5, and the polarization differences make each wave type independently detectable: P waves compress, S waves shear, Rayleigh waves roll (Level A).

### 7.6.2 Mode conversion at interfaces

When a P wave strikes a free surface or an interface at oblique incidence, mode conversion produces reflected and transmitted P and SV waves with amplitudes governed by the Zoeppritz equations (the elastic analog of Fresnel's equations); an SV wave can convert to P and vice versa, and beyond the critical angles certain converted waves become evanescent (Level A; [D10-B40, B43]). Mode conversion is the mechanism by which earthquake P-wave energy reaches the surface as damaging S and surface waves, and by which ultrasonic flaw detectors exploit mode-converted waves to interrogate components at angles inaccessible to the incident wave (Level B; Part 9 §9.5).

### 7.6.3 Guided waves in rods, plates, and shells

Bounded elastic structures support guided modes that are the elastic analogs of acoustic waveguide modes (§7.3.2) but with richer polarization structure: longitudinal and flexural modes in rods; symmetric and antisymmetric Lamb modes in plates; and circumferential/longitudinal modes in shells. The dispersion curves ω(k) for Lamb waves are solutions of the Rayleigh–Lamb frequency equations — transcendental equations whose roots give the modal branches; at low frequency the antisymmetric branch reduces to the thin-plate bending law ω = √(D/ρ_s)k² of §6.11, while at high frequency all branches asymptote to Rayleigh-wave behavior (Level B; [D10-B41, B42]). Guided-wave nondispersive modes — the so-called "zeroth-order" modes that propagate at nearly constant velocity — are the basis of ultrasonic nondestructive testing: a transmitter excites a mode, and echoes from flaws return after a predictable delay (Level B; Part 9 §9.5).

### 7.6.4 Attenuation mechanisms in solids

Elastic waves attenuate through mechanisms absent in fluids: grain scattering at polycrystalline boundaries (∝ f⁴ in the Rayleigh regime, ∝ f² at higher frequency), dislocation and point-defect damping (∝ f), thermoelastic damping (peak near a characteristic frequency), and hysteretic/anelastic losses that are roughly frequency-independent (Level B; [D10-B40, B43]). The multiplicity of mechanisms — each with distinct frequency scaling — makes solid attenuation a diagnostic tool: ultrasonic spectroscopy can infer microstructure (grain size, porosity, dislocation density) from the attenuation spectrum, which is why elastic-wave attenuation is used both for flaw detection and for material characterization (Level B).

### 7.6.5 Worked example — P and S arrival times in a steel plate

A 20 mm steel plate (ρ = 7850 kg/m³, λ_Lamé = 1.15×10¹¹ Pa... using typical structural steel: Young's E = 200 GPa, ν = 0.30 → μ = E/(2(1+ν)) = 200e9/2.6 = 76.9 GPa; λ = Eν/((1+ν)(1−2ν)) = 200e9×0.3/(1.3×0.4) = 115.4 GPa). Then c_L = √((λ+2μ)/ρ) = √((115.4+153.8)e9/7850) = √(269.2e9/7850) = √3.429e7 = 5856 m/s; c_T = √(μ/ρ) = √(76.9e9/7850) = √9.80e6 = 3130 m/s. Rayleigh c_R ≈ 0.926·c_T ≈ 2898 m/s for ν = 0.30 (Level B; the Rayleigh equation gives c_R/c_T ≈ 0.926 at ν = 0.3).

An ultrasonic pulse at one edge of a 1.0 m plate: P arrival at t_P = 1.0/5856 = 171 μs; S arrival at t_S = 1.0/3130 = 320 μs; Rayleigh arrival at t_R = 1.0/2898 = 345 μs. The time separation S−P = 149 μs is the basis of seismic phase identification — in earthquake seismology the S−P interval locates the event; in NDT the mode arrivals separate the wave types unambiguously (Level A for the kinematics; [D10-B40, B42, B43]).

**Figure 7.2 (description).** Multi-panel phenomena atlas. Panel (a): spreading laws — log-log plot of pressure level vs distance showing −6.02 dB/doubling (spherical) and −3.01 dB/doubling (cylindrical) lines with annotations of the crossover where a finite source transitions from spherical to cylindrical (line-source) behavior. Panel (b): boundary gallery — four mini-panels showing pressure doubling at rigid wall, cancellation at pressure-release surface, oblique incidence with mode conversion arrows (P↔SV), and a partition TL curve with mass-law slope and coincidence dip marked. Panel (c): room plan view with direct/reverberant field regions separated by critical-distance circle, modal pressure distribution at a low mode (n,l,m), and a decay curve showing early/late slopes. Panel (d): ocean profile — c(z) curve with SOFAR axis, trapped ray paths oscillating about axis, surface/bottom bounce rays in shallow water, and a bubble-resonance inset. Panel (e): elastic wave polarization sketches — P (longitudinal), S (transverse), Rayleigh (retrograde ellipse) particle-motion diagrams with velocity vectors. Caption: schematic; quantitative values in text.

## Summary of Part 7 §§7.1–7.6

The first half of Part 7 has traced phenomena from free propagation to bounded media. Spreading laws (1/r spherical, 1/√r cylindrical, constant plane) are exact solutions of framework A; diffraction — wave theory's unique content — softens every geometric shadow over a Fresnel-zone scale √(λL); interference distinguishes coherent (+6 dB) from incoherent (+3 dB) addition and generates standing waves wherever boundaries quantize the field. Boundaries reflect according to impedance contrast: rigid walls double pressure, pressure-release surfaces invert it, real partitions follow the mass law until the coincidence frequency collapses their TL. Dispersion enters through waveguide cutoffs (c_ph·c_g = c₀²), plate bending (ω ∝ k²), and relaxation; in rooms it separates the modal regime below f_sch from the statistical regime above, with critical distance marking where reverberation overtakes direct sound. Underwater, the sound-speed profile creates the SOFAR channel, surfaces and bottoms sculpt Lloyd's-mirror fringes, and bubbles scatter resonantly at ultrasonic frequencies. In solids, P/S/Rayleigh/Love waves carry distinct polarizations at ordered speeds, convert modes at interfaces, guide energy in plates and shells, and attenuate through grain and defect mechanisms that double as diagnostic signals. Four worked examples — Fresnel-zone barrier clearance, duct-mode group velocity, room critical distance and modal spacing, SOFAR trapping, steel-plate arrival times — supply the numerical anchors; carried flags (c₀ residual, Eyring offset, TL caveat, diffusion-constant order-of-magnitude) route forward unchanged.

*Part 7 continues in the next installment with nonlinear, aeroacoustic, musical, ultrasound, infrasound, and perceptual phenomena (§7.7–7.12).*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          7 IN PROGRESS (§7.1–7.6 done; §7.7–7.12 remain)
CURRENT CHAPTER:       Ch. 7 half complete
COMPLETED SECTIONS:    Part 7 §7.1 propagation: plane/spherical/
                       cylindrical spreading laws (1/r, 1/√r, const),
                       diffraction/Fresnel zones/edge diffraction GTD,
                       coherent vs incoherent interference (+6/+3 dB),
                       standing waves; worked example barrier Fresnel
                       clearance 1 kHz λ=0.343 m, r_F1=4.14 m at
                       L=100 m, 2 m barrier insufficient (Level C
                       magnitudes); §7.2 boundaries: R_p=(Z₂−Z₁)/(Z₂+Z₁),
                       rigid R→+1 / pressure-release R→−1, air–water
                       Z ratio ~3600 → |R_p|≈0.9994, mass law TL ≈
                       20log(ωm″/2Z₀), coincidence f_c = c₀²/(1.8 h
                       c_L) worked 6 mm gypsum → ~3 kHz, Rayleigh
                       roughness kσ_h ≲ 0.5 specular/diffuse;
                       §7.3 dispersion: boundary (waveguide β=
                       √(k²−k_c²), c_ph·c_g=c₀², duct worked
                       example f_c=857.5 Hz, f=2 kHz → c_ph=379.7,
                       c_g=309.8 m/s), plate ω∝k², relaxation,
                       Rayleigh/Scholte interface waves; §7.4 room:
                       T₆₀ Sabine, critical distance worked r_c=14.8
                       m for 200 m³ T₆₀=1 s room, f_sch crossover,
                       flutter echo τ=2d/c₀ ~58 ms at 10 m, modal
                       spacing worked 5×4×3 m room dN/df=1.87e-5 f²
                       modes/Hz, f_sch=163 Hz; §7.5 underwater:
                       c(z) formula, SOFAR channel ~1000 m axis,
                       trapping invariant p=cosθ/c(z), Lloyd's
                       mirror, bubble Minnaert resonance worked
                       100 μm → ~33 kHz, fisheries swim-bladder
                       scattering; §7.6 elastic: P/S/Rayleigh/Love
                       polarizations c_L>c_T>c_R, Zoeppritz mode
                       conversion, Lamb/Rayleigh–Lamb guided
                       modes, attenuation mechanisms (grain f⁴/
                       f², thermoelastic, hysteretic), worked
                       steel plate c_L=5856, c_T=3130, c_R≈2898
                       m/s arrival times 171/320/345 μs
SECTIONS IN PROGRESS:  none — §7.1–7.6 complete this installment
REMAINING SECTIONS:    Part 7 §7.7–7.12 (nonlinear steepening/
                       harmonics/shocks/radiation pressure/
                       streaming/cavitation; aeroacoustic jet/edge/
                       dipole-quadrupole; musical strings/pipes/
                       membranes/Helmholtz/inharmonicity;
                       ultrasound piezo/pulse-echo/Doppler/cavitation;
                       infrasound volcanoes/meteors/CTBTO;
                       perceptual pitch/loudness/masking/critical
                       bands/equal-loudness); then Parts 8–15
APPROXIMATE WORD COUNT: 6,266 this installment (wc -w);
                       cumulative 43,966 of 75,000 target
SOURCES CONSULTED:     Morse & Ingard [D10-B21]; Pierce [D10-B22];
                       Kinsler et al. [D10-B23]; Beranek [D10-B24];
                       Kuttruff [D10-B26]; Medwin & Clay [D10-B27];
                       Hamilton & Blackstock [D10-B28]; Crighton et
                       al. [D10-B30]; Dowling & Ffowcs Williams
                       [D10-B31]; Howe [D10-B32]; Urick [D10-B33];
                       Jensen et al. [D10-B34]; Irvine [D10-B40];
                       Graff [D10-B41]; Miklowitz [D10-B42];
                       Achenbach [D10-B43]; Junger & Feit [D10-B44];
                       ISO/IEC/ANSI [D10-B47]; Rayleigh [#8];
                       Sabine [#11, #12]; Thorp [#19]; no unlisted
                       citations used
EQUATIONS DOCUMENTED:  R_p=(Z₂−Z₁)/(Z₂+Z₁), R_I=|R_p|²; TL ≈
                       20log(ωm″/2Z₀); f_c=c₀²/(1.8hc_L);
                       kσ_h≲0.5 roughness; β=√(k²−k_c²),
                       c_ph=ω/β, c_g=dω/dβ, c_ph·c_g=c₀²;
                       ω=√(D/ρ_s)k² plate; r_F1=√(λL/2);
                       r_c≈0.14√(Q·V/T₆₀); f_sch=2000√(T₆₀/V);
                       dN/df=4πVf²/c₀³; c(z) seawater formula;
                       p=cosθ/c(z) ray invariant; f₀=(1/2πa)
                       √(3γp₀/ρ₀) Minnaert; c_L=√((λ+2μ)/ρ),
                       c_T=√(μ/ρ), c_R≈0.926c_T (ν=0.3);
                       t=distance/c arrival times
IMPORTANT CONCEPTS ESTABLISHED: spreading laws as baseline;
                       Fresnel-zone diffraction criterion;
                       coherent vs incoherent level addition;
                       impedance boundary limits (rigid +1,
                       pressure-release −1); air–water impedance
                       ratio ~3600; mass law + coincidence dip;
                       specular/diffuse transition kσ_h~0.5;
                       waveguide modal dispersion c_ph·c_g=c₀²;
                       plate bending dispersion and inharmonicity;
                       critical distance direct vs reverberant;
                       Schroeder crossover; flutter echo delay;
                       SOFAR channel trapping; Lloyd's mirror;
                       bubble Minnaert resonance; swim-bladder
                       scattering; elastic wave polarization
                       ordering; mode conversion Zoeppritz; Lamb
                       waves; solid attenuation mechanisms
KNOWN ERRORS REQUIRING REVIEW: none new this installment;
                       Inst-04/05 c₀ self-correction stands;
                       carried flags: (i) c₀ residual ~0.3% →
                       Part 13; (ii) Eyring-vs-measurement offset
                       → Part 10 §10.11 + Part 12; (iii) sonar TL
                       single-number caveat → Part 10 §10.9;
                       (iv) D_E order-of-magnitude → §10.11;
                       (v) Lighthill U⁸ prefactor empirical →
                       §10.8; (vi) plate kh~1 Mindlin correction
                       → §10.2; NEW: (vii) critical-distance
                       formula coefficient varies by source
                       convention (0.14 vs 0.057 forms) — flag
                       for Part 13 constants table; (viii)
                       seawater c(z) formula coefficients are
                       temperature/salinity-regime specific —
                       verify against Medwin & Clay tables in
                       Part 13
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-08.md
                       (~3,500–4,500 words): Part 7 §7.7–7.12 —
                       §7.7 nonlinear phenomena (waveform
                       steepening recap, harmonic generation,
                       shock formation distance, N-wave, radiation
                       pressure, acoustic streaming, cavitation
                       intro); §7.8 aeroacoustic phenomena (jet
                       noise U⁸ scaling, edge scattering, Lighthill
                       quadrupole vs dipole sources); §7.9 musical
                       (string standing waves, pipe open/closed
                       resonance, membrane/plate modes,
                       Helmholtz resonator, inharmonicity);
                       §7.10 ultrasound (piezoelectric generation/
                       detection, pulse-echo ranging, Doppler
                       shift, cavitation, medical/industrial);
                       §7.11 infrasound (volcanoes, meteors,
                       CTBTO network); §7.12 perceptual intro
                       (pitch, loudness, masking, critical bands,
                       equal-loudness contours — keep brief,
                       full treatment belongs to D-domain for
                       psychoacoustics if it exists). Include
                       ≥1 worked example (e.g., Helmholtz
                       resonator frequency, Doppler shift, or
                       shock formation distance) + ≥1 figure
                       description. Then Part 7 closes; Part 8
                       Experiments opens in Inst-09.
                       Carry forward all flags (i)–(viii).
                       Update TOC_AND_ALLOCATION installment
                       table or add dated correction note — it is
                       stale (actual mapping: Part 6=Inst-06,
                       Part 7 split Inst-07+08, Parts 8–9=Inst-09,
                       Part 10=Inst-10, Parts 11–15=Inst-11).
```
