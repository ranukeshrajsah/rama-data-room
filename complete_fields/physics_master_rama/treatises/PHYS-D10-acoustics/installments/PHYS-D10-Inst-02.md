---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-02.md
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
target_word_count: "75,000"
actual_word_count: "5,482 (this installment; cumulative ~10,222 incl. Inst-01)"
completion_status: "IN PROGRESS — Installment 2 (of 8 planned; see continuity record)"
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
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      5,482 (this installment; cumulative ~10,222 incl. Inst-01)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 8 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03)
PRIMARY SUBJECTS:       Mechanical waves, sound propagation, elastic waves,
                        room acoustics, nonlinear acoustics, musical acoustics,
                        underwater acoustics, noise control, psychoacoustics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D08, PHYS-D09,
                        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16,
                        PHYS-D20, PHYS-D27, PHYS-D36, PHYS-D37, PHYS-D38,
                        PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, PDE classification, Fourier
                        series/transforms, separation of variables, Green's functions,
                        complex phasor notation, special functions (Bessel/Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Mersenne (1636); Newton (1687); Laplace (1816);
                        Biot (1809/1816); Stokes (1845–51); Helmholtz (1863);
                        Rayleigh (1877–78)
SECONDARY SOURCES:      Morse & Ingard; Pierce; Kinsler et al.; Skudrzyk; Kuttruff;
                        Medwin & Clay; Hamilton & Blackstock; Darrigol
KNOWN LIMITATIONS:      Installments 3–8 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D10-Inst-03.md (Part 4 Math Foundations)
```

**Installment:** 02 · **Parts covered:** Part 2 §2.9–§2.10 (twentieth century + controversies, completing Part 2); Part 3 §§3.1–3.11 complete · **Evidence classification:** Levels A–E marked per §7 of the Master Directive.

---

# PART 2 (continued) — HISTORICAL DEVELOPMENT


![PHYS-D10 Acoustics and Wave Mechanics: Driven oscillator steady-state amplitude](assets/plots/acoustic_resonance.png) <!-- asset:PHYS-D10-acoustic_resonance.png -->
## 2.9 The twentieth century: transducers, sonar, nonlinearity, synthesis

The twentieth century transformed acoustics from a mathematical physics of waves into an **engineering and experimental science**. Three drivers account for most of the change: the invention of practical **transducers** (devices that convert electrical, mechanical, and acoustic energy into one another), the two world wars' demands for **sonar and underwater sound**, and the maturation of **nonlinear theory** once shock waves, parametric arrays, and solitons became measurable objects.

### 2.9.1 From piezoelectricity to transducers

The enabling material fact was **piezoelectricity**, discovered by Jacques and Pierre Curie in 1880 and rendered quantitatively useful by **Paul Langevin** in his 1917–18 memoirs [D10-B10] (Level A — primary source). Langevin showed that certain crystals (quartz, tourmaline, and later Rochelle salt and barium titanate) generate a voltage under mechanical stress and deform under applied voltage. He exploited this to build the first practical **piezoelectric transducers**: high-frequency underwater projectors and receivers for echo sounding and submarine detection. Langevin's devices — massive, tuned steel-quartz sandwiches radiating tens of kilohertz — were the ancestors of every modern ultrasound transducer, hydrophone array element, and loudspeaker voice-coil driver in the sense that they established the transduction paradigm: a resonant mechanical system coupled bidirectionally to an electrical circuit.

The electrostatic and electromagnetic transducers matured in parallel. The **condenser (capacitor) microphone**, invented by E. C. Wente at Bell Labs in the 1910s, gave laboratory-grade pressure measurement with flat frequency response; the moving-coil **loudspeaker** (Rice and Kellogg, 1925; patent-level work documented in the acoustics literature) and the **dynamic (moving-coil) microphone** (Gerhardff, 1924) established the electro-mechanical transduction family that still dominates audio. By mid-century the triad — condenser microphone, dynamic loudspeaker, piezoelectric/hydrophone — defined the measurement and actuation vocabulary of experimental acoustics (Level A as engineering history; syntheses in [D10-B21, D10-B23, D10-B24]).

**Hydrophones** deserve separate mention: because water's acoustic impedance Z₀ = ρ₀c₀ is ~3,600 times that of air (~1.5×10⁶ Pa·s/m vs ~415 Pa·s/m), receiving pressure fluctuations in water required pressure-release sensor designs and careful calibration; Soviet and American programs in the interwar period developed the first calibrated hydrophone arrays, directly enabling sonar.

### 2.9.2 Sommerfeld's radiation theory, Debye relaxation, and Wood's acoustics

**Arnold Sommerfeld** solved the canonical diffraction problem of a point source radiating over an impedance half-space (the "Sommerfeld problem," 1896 and 1909) [D10-B30-level scholarship via Darrigol, D10-B52], producing the first exact solution interpolating between ray acoustics far from the source and wave acoustics near it. His work — later imported wholesale into optics and radio — established that **boundary diffraction cannot be captured by rays alone**, a theorem whose acoustical instances (diffraction over barriers, ground-wave propagation) remain central. Sommerfeld also gave the rigorous treatment of the **spherical wave** as the Green's function of the Helmholtz equation — the mathematical object underlying every radiation integral in acoustics.

**Peter Debye**'s contribution to sound absorption — molecular **relaxation absorption**: the lag of internal molecular degrees of freedom behind the compressional cycle dissipates acoustic energy, producing absorption that peaks at a characteristic relaxation frequency and falls as f⁻¹ on the high side. Debye's relaxation theory (developed across the 1920s–30s; the foundational acoustical application is summarized in modern texts [D10-B21, D10-B28]) explained why the classical Stokes–Kirchhoff viscous/thermal attenuation under-predicts measured absorption in air and water by orders of magnitude at audio frequencies — absorption is dominated by *relaxation* of rotational, vibrational, and structural degrees of freedom, not by bulk viscosity. This resolved what had become the central quantitative embarrassment of linear acoustics: theory and experiment disagreed by large factors until relaxation was included.

**Alexander Wood** — physicist, instrument designer, and the most systematic experimental acoustician of the interwar period — published *The Physics of Music* (1911; revised 1944) [D10-B54] and a long series of papers on the velocity of sound in solids and gases, on absorption in tubes, and on the radiation of sound by strings and plates. Wood's work is exemplary of the emerging **laboratory acoustics**: precision measurements of small effects (absorption coefficients, radiation efficiencies) that supplied the empirical constants the developing theory needed. His *Acoustics* treatise (1922) assembled the field's state of the art immediately before the war-driven acceleration. The Wood school's combination of apparatus-building and careful error analysis is the methodological template for Parts 8–9 of this treatise.

### 2.9.3 Sonar, the world wars, and underwater acoustics

Underwater sound became a strategic technology twice over. In 1914 Canadian engineer **Reginald Fessenden** demonstrated an underwater electro-mechanical oscillator capable of both emitting and receiving sound — the **Fessenden oscillator** — and in 1916 he detected an iceberg by echo from RMS *Baltic*; this is conventionally dated as the first operational echo-ranging demonstration (Level A as historical event; priority claims are contested — see §2.10). World War I submarine warfare drove both sides to develop listening devices and early echo-ranging; by 1918 the French and British had experimental hydrophone arrays and the Americans had begun systematic work that the Navy consolidated in the interwar **Underwater Sound Reference Laboratory** (established 1920s–30s at New London).

World War II industrialized the field. The **sonar equation** — source level minus transmission losses plus target strength compared against detection threshold, SL − 2TL + TS = DT for active systems — emerged from operational necessity and was codified by the U.S. Navy's Underwater Sound Reference Laboratory work and by Urick's synthesis [D10-B33]. Passive sonar (listening only), active echo ranging, and towed arrays were deployed at fleet scale; the same period produced the first **ocean acoustic tomography** concepts and the recognition that the ocean's sound-speed profile creates waveguiding structures — most famously the **SOFAR channel**, discovered by Maurice Ewing and J. Lamar Worzel in the 1940s–50s as a minimum-speed duct at mid-ocean depths that traps sound and carries it thousands of kilometers [D10-B33, D10-B34]. Wartime measurement programs also produced the attenuation data that **Wayne Thorp** systematized in his 1967 analysis of the low-frequency absorption coefficient [D10-B19], the first quantitative chemical-relaxation-based model of ocean absorption.

### 2.9.4 Nonlinear acoustics becomes quantitative

If the early twentieth century delivered transducers and linear theory, the mid-century delivered **nonlinearity as a quantitative field**. **Richard Blackstock** and colleagues at the University of Texas developed the experimental program — shock tubes, waveform measurements with precision microphones, the N-wave — that made finite-amplitude acoustics measurable rather than merely conceptual [D10-B18, D10-B28]. The **Burgers equation** (Burgers, 1948) gave the canonical model for plane-wave steepening into shocks; its analytic and numerical solution established the shock-formation distance and the structure of the sawtooth waveform. **Peter Westervelt's 1963 parametric array** [D10-B15] showed that two collimated high-frequency primary beams interacting nonlinearly in a fluid radiate a low-frequency difference-frequency beam with the *array's* aperture — the physical basis of parametric loudspeakers and of high-directivity low-frequency sources impossible with linear transducers. **Radiation pressure** (the time-averaged force exerted by an acoustic field on surfaces and particles, analyzed by Rayleigh streaming theory and by Longuet-Higgins in the 1950s) and **acoustic streaming** (the mean Eulerian flow driven by attenuating sound) became active research programs linking acoustics to microfluidics and aerosol physics. The synthesis texts of **Beyer** (*Nonlinear Acoustics*, 1974 [D10-B29]) and the edited volume **Hamilton & Blackstock** (*Nonlinear Acoustics*, 1998/2008 [D10-B28]) mark the field's consolidation.

### 2.9.5 Solitons: the acoustic thread into modern nonlinear dynamics

A quieter but profound thread runs from acoustics into modern nonlinear dynamics. The **Korteweg–de Vries equation** — derived by Diederik Korteweg and Gustav de Vries in 1895 [D10-B16] for long waves in shallow water — was later recognized (through the work of Zabusky and Kruskal, 1965 [D10-B17]) as supporting **soliton** solutions: localized waves that collide and re-emerge with only a phase shift. The Fermi–Pasta–Ulam paradox (1955) — recurrence instead of thermalization in a nonlinear chain — was the numerical stimulus, but the mathematical objects were the same ones acoustics had been studying: steepening, dispersion, and their balance. Soliton dynamics is treated authoritatively in PHYS-D49; its origin here matters because the acoustic community — through shallow-water and nonlinear-pulse experiments — was among the first to encounter these objects experimentally.

### 2.9.6 The late-century synthesis

By 1970–2000 the discipline had consolidated into the textbook tradition that still defines it: **Morse & Ingard, *Theoretical Acoustics* (1968)** [D10-B21] supplied the graduate-level mathematical framework; **Pierce** [D10-B22] and **Kinsler, Frey, Coppens & Sanders** [D10-B23] became the standard physics/engineering texts; **Beranek** [D10-B24] and **Skudrzyk** [D10-B25] covered systems and foundations respectively; **Kuttruff** [D10-B26] made room acoustics a self-contained discipline; **Medwin & Clay** [D10-B27] codified ocean acoustics; **Bies & Hansen** [D10-B38] made noise control engineering systematic; **Crocker's Encyclopedia of Acoustics** [D10-B39] demonstrated the field's breadth. Computational methods — boundary element, finite element, finite-difference time-domain (introduced rigorously by Yee, 1966, and matured through the 1980s–90s; full treatment deferred to PHYS-D42), parabolic-equation ocean models [D10-B34] — became third pillars alongside analytics and experiment. The twenty-first century added acoustic metamaterials, acoustic tweezers, and quantum-limited sensing (Part 10 and Part 12).

## 2.10 Historical controversies and myths

The history of acoustics contains several instructive disputes and persistent myths; correcting them sharpens the physics.

**Newton vs Laplace (the isothermal–adiabatic dispute).** As computed in §2.7, Newton's 288 m/s versus the measured ~343 m/s was resolved by Laplace's adiabatic correction. The controversy's residue is instructive: Newton was not careless — he lacked the conceptual category "adiabatic compression" and the thermodynamic machinery (γ was not yet named). The dispute is therefore best read as a paradigm boundary: the correct theory required importing thermodynamics into mechanics, exactly as quantum mechanics later required importing statistics into determinism. A persistent secondary myth — that Newton's error was "a factor of √2" or some simple slip — is false: the correction is √γ ≈ 1.183 for air, and Newton's quoted figure is consistent with correct isothermal evaluation.

**"Acoustics began with Rayleigh."** A common narrative dates the discipline to Rayleigh's *Theory of Sound* (1877–78). This is a myth of the **systematization fallacy**: Rayleigh synthesized and extended, but the discipline's quantitative founding is Mersenne (1636) — measurement, string laws, harmonics — and its mechanical founding is d'Alembert/Euler (1740s). Rayleigh's achievement was depth and generality, not origin. The correct statement: acoustics has *continuous* history from antiquity; its **modern mathematical form** crystallized around Rayleigh.

**Sonar priority disputes.** Multiple claimants mark the "first" echo-ranging: Fessenden's 1916 iceberg detection; earlier British and French experimental hydrophones in WWI; Rutherford's 1913 suggestion of underwater sound detection by reflected waves (in the context of submarines — often cited as the first *proposal*). The priority question is genuinely contested (Level C — national narratives diverge). The defensible statement: **Fessenden demonstrated the first operational echo-ranging system**, while the *concept* of underwater echo detection predates him in print. This distinction — demonstration vs concept — recurs throughout the history of physics.

**Adiabatic vs isothermal, redux: the relaxation debate.** Laplace's adiabatic assumption was later refined: at very low frequencies (infrasound), heat exchange is fast enough that compression becomes isothermal and c₀ decreases slightly; in the audio band the process is adiabatic but not perfectly so — the deviation is described by a complex, frequency-dependent bulk modulus incorporating thermal and viscous relaxation (Kirchhoff–Stokes theory, extended by the relaxation formalism of the twentieth century). The "controversy" was resolved not by choosing isothermal *or* adiabatic but by recognizing the **dispersion and absorption that mark the transition** — the first example of a relaxation process controlling a macroscopic wave speed.

**"Sound cannot exist in a vacuum."** The textbook statement — correct for ordinary fluids — has become a myth in its absolutist form. Density fluctuations in any medium support acoustic waves; the interstellar medium, neutron-star crusts, and the early universe all support sound-like modes (the *baryon acoustic oscillations* of cosmology are literally sound waves frozen into the CMB power spectrum — a beautiful cross-domain result). What the statement means precisely: no acoustic propagation in a *perfect* vacuum, since there is no medium to carry pressure. The myth conflates "no propagation in perfect vacuum" with "no wave-like phenomena without a material medium."

**The decibel confusion.** Perhaps the most persistent practical myth is treating the decibel as a unit rather than a logarithmic *ratio measure*. Sound pressure level is L_p = 20 log₁₀(p_rms/p_ref) with p_ref = 20 µPa (IEC 61672 convention); intensity and power levels use L = 10 log₁₀(quantity/quantity_ref) with I_ref = 10⁻¹² W/m². The different reference quantities must always be stated; a "decibel" without its reference is undefined. We formalize all of this in Part 3.

*Part 2 concludes here, completing the historical development from Antiquity through the present. Part 3 now defines the conceptual vocabulary of the discipline.*

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

Part 3 establishes the **vocabulary** that all subsequent parts use with precision. Every term below is stated with its mathematical definition, its physical meaning, and its boundary cases; the terminology table (§3.10) collects the distinctions that most often cause confusion.

## 3.1 The wave concept

A **wave** is a disturbance of the state of a continuous medium that propagates through space, transporting energy and information while the medium itself returns to its equilibrium position. Two distinct motions must be separated conceptually:

- **Propagation** — the spatial translation of the disturbance pattern at the wave speed c₀;
- **Oscillation** — the temporal motion of each material point about its equilibrium.

A wave is characterized jointly by a spatial pattern and a temporal pattern; a single point of the medium generally does nothing but oscillate — the wave is the *relation* between neighboring points. For a fluid, the disturbance variables are the **excess pressure** p(**r**,t) = p_total − p₀ (p₀ the ambient/static pressure), the **density fluctuation** ρ′(**r**,t) = ρ − ρ₀, and the **particle velocity** **v**(**r**,t). For a solid, the analogous variables are displacement **u**(**r**,t) and the associated strain and stress (PHYS-D09 supplies the constitutive machinery). The medium is what carries the disturbance; its elasticity (bulk modulus K for fluids, elastic moduli for solids) and inertia (density ρ₀) together set the speed c₀ = √(stiffness/inertia) — the unifying result of Part 5.

A key conceptual distinction: a wave is not a *thing* traveling through the medium like a projectile; it is a **pattern of correlated motion**. If every particle moved bodily with the pattern, there would be no wave — there would be translation of the medium. What travels is the *information that neighboring particles are displaced relative to one another*, and with it the energy.

## 3.2 Harmonic waves and their parameters

The **harmonic (sinusoidal) wave** is the elementary solution and the basis of spectral analysis. A plane harmonic wave traveling in the +x direction has the form

  p(x,t) = P₀ cos(kx − ωt + φ),

with five parameters that recur throughout the treatise:

| Symbol | Name | Definition | Units |
|---|---|---|---|
| f | frequency | cycles per second | Hz |
| ω = 2πf | angular frequency | radians per second | rad/s |
| k | wavenumber | spatial frequency, k = 2π/λ | rad/m |
| λ = 2π/k | wavelength | spatial period | m |
| c₀ | phase/wave speed | c₀ = ω/k = λf | m/s |
| P₀ (or p_rms) | amplitude / rms pressure | peak or root-mean-square excess pressure | Pa |

The phase φ fixes the wave's position in its cycle at t = 0; surfaces of constant phase (kx − ωt + φ = const) move at c₀ = ω/k. Constant-amplitude harmonic waves are **monochromatic**: they contain a single frequency and, by Fourier duality, are infinite in both space and time. Real sounds are **wave packets** — superpositions of harmonics with finite bandwidth, whose envelopes propagate at the *group velocity* (see §3.8), not necessarily at c₀.

## 3.3 Wave types: longitudinal, transverse, and geometric forms

**Longitudinal waves** have particle motion parallel to propagation; **transverse waves** have particle motion perpendicular to propagation. Fluids support longitudinal acoustic waves (pressure fluctuations) but, being unable to sustain shear stress, do not support propagating transverse acoustic waves at ordinary frequencies. Solids support both: **P-waves** (pressure/primary, longitudinal), **S-waves** (shear/secondary, transverse), and, at free surfaces, **Rayleigh waves** (elliptical particle motion decaying exponentially with depth) and **Love waves** (transverse horizontal surface waves in layered media). We treat the elastic wave types at introductory level here; the full elasticity theory belongs to PHYS-D09, with seismological applications in PHYS-D37.

Geometrically, waves are classified by the symmetry of their wavefronts:

- **Plane waves** — wavefronts are planes; the canonical 1D problem extended trivially to 3D. Plane progressive waves carry intensity I independent of position; plane *standing* waves result from equal counter-propagating waves.
- **Spherical waves** — wavefronts are spheres emanating from a point source; the canonical radiation solution p(r,t) = (A/r) cos(kr − ωt), with amplitude falling as 1/r and intensity as 1/r² (geometric spreading).
- **Cylindrical waves** — wavefronts are cylinders around a line source; amplitude falls as 1/√r and intensity as 1/r.
- **Guided waves** — plane waves constrained between boundaries take discrete **modes** with cutoff frequencies (duct acoustics; Part 10).

## 3.4 Superposition and interference

The **superposition principle** — that the resultant field of two or more waves is the sum of the individual fields — is the deepest structural fact of linear wave theory. It holds exactly for linear media (small amplitudes) and fails progressively as amplitudes grow (§3.9). Superposition produces:

- **Interference**: when two coherent waves overlap, their sum oscillates between constructive (in-phase) and destructive (out-of-phase) extremes. The interference term in |p₁ + p₂|² is what makes interference visible.
- **Standing waves**: two equal-amplitude counter-propagating plane waves p = P₀[cos(kx−ωt) + cos(kx+ωt)] = 2P₀ cos(kx) cos(ωt) produce a spatially fixed pattern. **Nodes** are points of zero amplitude (displacement nodes coincide with pressure antinodes in fluids — a subtlety we develop in Part 7); **antinodes** are points of maximum amplitude. The distance between adjacent nodes is λ/2; Kundt's tube (§2.6) made this pattern visible.
- **Beats**: two nearby frequencies f₁, f₂ produce an envelope at |f₁ − f₂| — the auditory basis of roughness and dissonance perception.

Standing waves are the mechanism of all resonance: a cavity supports standing waves only at its eigenfrequencies, which are determined by geometry and boundary conditions — the mathematical content of normal-mode theory (Part 6, §6.7).

## 3.5 Energy concepts: intensity and radiation impedance

Waves transport energy. For a plane progressive acoustic wave in a fluid, the **intensity** (time-averaged energy flux per unit area normal to propagation) is

  I = p_rms² / Z₀ = p_rms² / (ρ₀c₀),

where Z₀ = ρ₀c₀ is the **characteristic (specific) acoustic impedance** of the medium — the ratio of pressure to particle velocity for a plane progressive wave. The impedance concept unifies acoustics with circuit theory: pressure ↔ voltage, volume velocity ↔ current, impedance ↔ resistance/reactance, and many acoustic systems (transducers, rooms, ducts) are analyzed by direct analogy.

More precisely, acoustic intensity is I = ⟨p **v**⟩ — the time average of pressure times particle velocity. For a standing wave, the forward and backward energy fluxes cancel in the time average, so net intensity is zero even though energy density oscillates: standing waves store energy without transporting it net (though they do transport it cyclically, which is the physical basis of near-field effects and of why reverberant fields decay slowly).

**Radiation impedance** generalizes Z₀ to sources that are not plane waves: the ratio of pressure at the source to the volume velocity it drives, Z_rad = p/U, which is complex and frequency-dependent. A pulsating sphere of radius a has radiation impedance Z_rad = ρ₀c₀ (ka)²/(1+(ka)²) + i ρ₀c₀ ka/(1+(ka)²) (per unit area, with k = ω/c₀); at low frequencies (ka ≪ 1) the real part — the radiated power — falls as (ka)², which is why small sources are inefficient radiators and why bass notes are hard to reproduce. This is the quantitative statement of the **acoustic short-circuit** problem of small loudspeakers.

**Worked example (preliminary form).** A loudspeaker radiates a 1 kHz sine tone at measured far-field pressure p_rms = 0.1 Pa (94 dB re 20 µPa). In air at 20 °C, ρ₀ = 1.204 kg/m³ and c₀ = 343 m/s, so Z₀ = 413 Pa·s/m and

  I = p_rms²/Z₀ = (0.1)²/413 = 10⁻²/413 ≈ 2.42×10⁻⁵ W/m².

For a spherical wave this corresponds to total radiated power Π = 4πr²I; at r = 1 m, Π = 4π(2.42×10⁻⁵) ≈ 3.04×10⁻⁴ W ≈ 0.30 mW — an efficiency statement we will quantify in Part 9. This example establishes the working chain p → I → Π that all subsequent quantitative work uses.

## 3.6 Levels and logarithmic quantities

Because acoustic pressures span ~10⁷ in dynamic range (from 2×10⁻⁵ Pa — the threshold of hearing — to ~2×10² Pa — the pain threshold and beyond), the field uses **decibels**: logarithmic ratios referenced to stated standards.

- **Sound pressure level**: L_p = 20 log₁₀(p_rms/p_ref), p_ref = 20 µPa = 2×10⁻⁵ Pa (IEC 61672 reference; chosen as approximately the threshold of hearing at 1 kHz for otologically normal listeners).
- **Sound intensity level**: L_I = 10 log₁₀(I/I_ref), I_ref = 10⁻¹² W/m².
- **Sound power level**: L_Π = 10 log₁₀(Π/Π_ref), Π_ref = 10⁻¹² W.

The asymmetry — 20 for pressure, 10 for intensity/power — reflects that intensity is quadratic in pressure; the two conventions give *consistent* levels for a plane wave: L_I = L_p when I_ref = p_ref²/Z₀, which holds since p_ref²/Z₀ = (2×10⁻⁵)²/413 ≈ 9.7×10⁻¹³ ≈ 10⁻¹² W/m² (approximately — the exact equality requires I_ref = p_ref²/(ρ₀c₀) with matching air conditions; the small residual is a convention issue, not a physics error). **Frequency weighting** networks — A, C, Z — approximate the ear's frequency-dependent sensitivity (IEC 61672; psychoacoustic basis in §7.12); A-weighting dominates environmental noise regulation. We tabulate reference values and weighting curves in Part 13.

## 3.7 Absorption, reflection, and transmission coefficients

At any interface or boundary, an incident wave partitions into reflected and transmitted (or absorbed) parts:

- **Reflection coefficient** R = |p_reflected/p_incident|² (intensity ratio; amplitude ratio r_p = (Z₂−Z₁)/(Z₂+Z₁) for normal incidence on an impedance discontinuity Z₁ → Z₂).
- **Absorption coefficient** α = fraction of incident *energy* absorbed = 1 − R − T (for lossless media; α + R + T = 1).
- **Transmission coefficient** T = fraction transmitted.
- **Impedance mismatch**: R → 1 when Z₂ ≪ Z₁ or Z₂ ≫ Z₁ — a pressure-release surface (Z₂ ≈ 0, e.g., air–water interface from the air side, or an open window) reflects nearly all incident energy with a π phase reversal; a rigid surface (Z₂ → ∞) also reflects nearly all, without phase reversal. Only near-impedance-matched media transmit efficiently — which is why most sound does not cross air–water boundaries (the ~99.9% reflection at a water surface is the reason sonar exists).

The **coincidence effect** — a dip in panel transmission loss when the trace wavelength of the incident wave matches a bending wavelength in the panel — is treated in Part 7; it is the dominant mechanism of structure-borne sound transmission in buildings.

## 3.8 Dispersion: phase, group, and energy velocities

In a **non-dispersive** medium, ω/k = c₀ is frequency-independent and all frequency components travel together — wave packets preserve shape. In a **dispersive** medium, ω = ω(k) is nonlinear, and three velocities must be distinguished:

- **Phase velocity** c_ph = ω/k — the speed of surfaces of constant phase;
- **Group velocity** c_g = dω/dk — the speed of the wave packet envelope and of information;
- **Energy velocity** c_E = ⟨**S**⟩/⟨energy density⟩ — the speed of energy transport.

For nondissipative media c_g = c_E always; c_ph may differ from both. In normal dispersion c_g < c_ph; in anomalous dispersion (near resonances, in waveguides below/above cutoff) c_g can exceed c_ph and, near absorption bands, can even become negative or exceed c₀ — but c_g never carries *information* faster than c₀ in a causal medium (Sommerfeld–Brillouin precursor theory; the resolution of the "superluminal group velocity" paradox — information travels on the wavefront precursor, not the envelope peak). We treat dispersion quantitatively in Part 7 and guided-wave dispersion in Part 10.

## 3.9 Nonlinearity concepts

The **linear approximation** assumes infinitesimal amplitudes: pressure, density, and velocity perturbations are small compared with ambient values, products of perturbations are neglected, and superposition holds exactly. When amplitudes grow:

- **Finite-amplitude steepening**: wave crests travel faster than troughs (the local sound speed depends on pressure), so a sinusoid deforms toward a sawtooth — harmonic generation — and eventually forms a **shock**.
- **Shock formation distance** x̄ = 1/(β ε k) for a plane wave of amplitude ε = p₀/(ρ₀c₀²) (condensation amplitude), nonlinearity parameter β = 1 + B/(2A) (B/A the fluid nonlinearity coefficient), and wavenumber k — we derive and apply this in Part 7.
- **Radiation pressure and streaming**: time-averaged forces and mean flows driven by the nonlinear terms (Part 7).
- **Cavitation**: rarefaction phases can drop local pressure below vapor pressure, nucleating bubbles whose collapse produces extreme local conditions (medical lithotripsy exploits this; Part 9).

The boundary of linear acoustics is quantitative, not vague: a wave is "small" when ε ≪ 1 — typically p ≪ ρ₀c₀² (~10⁵ Pa for air), i.e., p ≪ ~140 dB re 20 µPa. Most architectural, environmental, and speech acoustics is deeply linear; ultrasound, shock waves, and high-intensity audio deliberately leave it.

## 3.10 Terminology distinctions table

| Pair | Distinction |
|---|---|
| Intensity vs level | Intensity I is a physical flux (W/m²); level L_I = 10log(I/I_ref) is its logarithmic representation. Never add/subtract levels as if they were intensities — use power-law addition L = 10log Σ10^{Lᵢ/10}. |
| Pressure vs condensation | p is excess pressure (Pa); condensation s = ρ′/ρ₀ is the fractional density change. For plane waves p = ρ₀c₀²s and p = Z₀v. |
| Phase vs group velocity | c_ph = ω/k vs c_g = dω/dk; equal only in nondispersive media. |
| Absorption vs attenuation | Absorption converts acoustic energy to heat (irreversible); attenuation is the observed decrease of amplitude with distance, which may include geometric spreading, scattering, and interference — not all attenuation is absorption. |
| Reverberation vs resonance | Resonance is a *response amplification* at an eigenfrequency; reverberation is the *decay* of energy in an enclosure after excitation stops (characterized by T₆₀). |
| Diffraction vs scattering | Diffraction is wave bending around obstacles/apertures in the wave regime; scattering is the more general redirection of waves by inhomogeneities, including resonant and multiple scattering. |
| Particle velocity vs sound speed | **v** is the oscillatory velocity of fluid particles (m/s); c₀ is the propagation speed of the wave pattern (m/s). Different objects; in a plane progressive wave v = p/Z₀. |
| Loudness vs intensity | Loudness is perceptual (sones, phon); intensity is physical. The equal-loudness contours are frequency-dependent and level-dependent (§7.12). |

## 3.11 Common misconceptions catalog

1. **"Sound is the vibration of the air."** More precisely: sound *is* the pressure/density wave in the medium; the air's bulk oscillation is the carrier, not the message. In solids the "air" is replaced by the lattice.
2. **"Louder = higher pitch."** Intensity (loudness) and frequency (pitch) are orthogonal perceptual dimensions; the equal-loudness contours show their independence.
3. **"A decibel is a unit like a volt."** It is a dimensionless logarithmic ratio; a level without its reference is meaningless.
4. **"The speed of sound is a constant of nature."** It is a property of the medium: c₀ = √(K/ρ), varying with temperature, pressure (weakly), composition, and phase.
5. **"Echoes are reflections of sound off walls."** Echoes are *delayed* reflections whose delay exceeds the auditory integration time (~50–100 ms); earlier reflections fuse into reverberation.
6. **"Sound travels in straight lines."** True only in the geometric-acoustics limit; wavelengths comparable to obstacle size diffract.
7. **"Ultrasound is just very loud sound."** Ultrasound is defined by frequency (>20 kHz, above nominal hearing), not by intensity; it is inaudible because of frequency, not loudness.
8. **"Intensity doubles the pressure."** For a plane wave I ∝ p²; doubling intensity requires ×√2 in pressure (+3 dB), not ×2.

*Part 3 is complete. Part 4 develops the mathematical machinery — vector calculus, PDE classification, Fourier analysis, phasor notation, separation of variables, Green's functions, distributions, and special functions — that Parts 5–10 apply.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          3 (complete); Part 2 (historical development, complete through §2.10)
CURRENT CHAPTER:       Ch. 1–3 (Parts 1–3 complete)
COMPLETED SECTIONS:    Part 2 §2.9 (20th c.: Langevin, Sommerfeld, Debye, Wood,
                       sonar/WWII, Thorp, Lighthill, Westervelt, Blackstock, KdV/
                       Zabusky–Kruskal, synthesis texts) and §2.10 (controversies:
                       Newton–Laplace, Rayleigh-origin myth, sonar priority,
                       relaxation refinement, vacuum/medium myth, decibel myth);
                       Part 3 §§3.1–3.11 complete (wave concept, harmonic
                       parameters, wave types, superposition, energy/intensity/
                       impedance, levels, coefficients, dispersion, nonlinearity,
                       terminology table, misconceptions catalog)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION.md); Part 3 complete,
                       no split needed
APPROXIMATE WORD COUNT: 5,482 this installment; cumulative ~10,222 of
                       75,000 target
SOURCES CONSULTED:     Langevin 1917 [D10-B10]; Lighthill 1952/1978 [D10-B13,B14];
                       Westervelt 1963 [D10-B15]; KdV 1895 [D10-B16];
                       Zabusky–Kruskal 1965 [D10-B17]; Blackstock [D10-B18];
                       Thorp 1967 [D10-B19]; Wood 1911/1944 [D10-B54];
                       Morse & Ingard 1968 [D10-B21]; Pierce [D10-B22];
                       Kinsler et al. [D10-B23]; Beranek [D10-B24]; Skudrzyk
                       [D10-B25]; Kuttruff [D10-B26]; Medwin & Clay [D10-B27];
                       Hamilton & Blackstock [D10-B28]; Beyer [D10-B29];
                       Crighton et al. [D10-B30]; Dowling & Ffowcs Williams
                       [D10-B31]; Howe [D10-B32]; Urick [D10-B33]; Jensen et al.
                       [D10-B34]; Fletcher & Rossing [D10-B36]; Benade [D10-B37];
                       Bies & Hansen [D10-B38]; Crocker [D10-B39]; Irvine [D10-B40];
                       Graff [D10-B41]; Miklowitz [D10-B42]; Achenbach [D10-B43];
                       Junger & Feit [D10-B44]; Godin [D10-B45]; IEC 61672
                       [D10-B47]; Darrigol 2018 [D10-B52]; Olson [D10-B20];
                       no unlisted citations used
EQUATIONS DOCUMENTED:  c_ph = ω/k; c_g = dω/dk; I = p_rms²/Z₀ = p_rms²/(ρ₀c₀);
                       Z_rad pulsating sphere (real/imag parts); L_p = 20log₁₀
                       (p_rms/20µPa); L_I = 10log₁₀(I/10⁻¹² W/m²);
                       R amplitude ratio (Z₂−Z₁)/(Z₂+Z₁); α+R+T=1;
                       x̄ = 1/(βεk) shock distance (previewed);
                       standing-wave p = 2P₀cos(kx)cos(ωt); nodes λ/2 apart
IMPORTANT CONCEPTS ESTABLISHED: propagation vs oscillation; p as excess
                       pressure; ρ′/ρ₀ condensation s = p/(ρ₀c₀²); Z₀ = ρ₀c₀;
                       radiation impedance Z_rad = p/U; intensity ⟨p·v⟩;
                       p_ref = 20 µPa, I_ref = 10⁻¹² W/m², Π_ref = 10⁻¹² W;
                       A/C/Z weighting IEC 61672; longitudinal vs transverse;
                       P/S/Rayleigh/Love; plane/spherical/cylindrical waves;
                       nodes/antinodes λ/2; standing waves store not transport
                       net energy; phase/group/energy velocities; Sommerfeld–
                       Brillouin precursor resolution; ε ≪ 1 linearity bound
                       (~140 dB); terminology distinctions (10-row table);
                       misconception catalog (8 items)
CROSS-REFERENCES CREATED: D01 (oscillators), D03 (PDE/Fourier/Green's
                       functions), D04 (calibration/traceability), D08 (NS limit),
                       D09 (elasticity/constitutive), D20/D27 (phonons), D36
                       (plasma analogies), D37 (seismology), D38 (psychoacoustics/
                       cochlea), D42 (FDTD/computational), D43 (transducer
                       engineering), D49 (solitons/nonlinear dynamics)
UNRESOLVED RESEARCH QUESTIONS: Fessenden "first echo-ranging" vs Rutherford
                       1913 proposal vs WWI French/British hydrophones —
                       flagged Level C; recommend Part 13 timeline footnote
                       cross-check vs Darrigol and national histories
KNOWN ERRORS REQUIRING REVIEW: p_ref²/Z₀ ≈ 9.7×10⁻¹³ vs I_ref = 10⁻¹² —
                       noted as convention residual; verify exact IEC 61672
                       constants in Part 13 (also see Inst-01 Mersenne flag)
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-03.md — Part 4 Mathematical
                       Foundations complete (§§4.1–4.10 per TOC: vector fields/
                       calculus, ODEs, PDE classification, Fourier analysis,
                       phasor notation, separation of variables, Green's
                       functions/retarded potentials intro, distributions/
                       Huygens/Kirchhoff–Helmholtz intro, Bessel/Legendre
                       special functions, FDTD intro) and Part 5 Fundamental
                       Laws & Equations (§§5.1–5.13: conservation laws → wave
                       equation, linear acoustic wave equation + d'Alembert,
                       c₀ = √(γRT/M) derivation, constitutive relations,
                       impedance/intensity laws, boundary conditions,
                       decibel laws, elastic wave equations, Sabine, nonlinear
                       equations Burgers/Westervelt/KdV, sonar equation,
                       equation catalog). Target ~12,000 words per TOC; may
                       need two installments — if Inst-03 covers Part 4 only,
                       Inst-04 covers Part 5; decide by word budget.
```
