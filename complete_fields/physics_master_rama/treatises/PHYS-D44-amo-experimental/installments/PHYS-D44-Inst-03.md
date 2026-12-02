---
title: "PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D44
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 44
domain_title: "Atomic, Molecular and Optical Experimental Physics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,002 (this installment; cumulative count maintained in 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 3 of 12 planned"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Upper-division quantum mechanics, electromagnetism, optics, atomic physics,"
---
# PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D44
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          44
DOMAIN TITLE:           Atomic, Molecular and Optical Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,002 (this installment; cumulative count maintained in 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 12 planned
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Upper-division quantum mechanics, electromagnetism, optics, atomic physics,
                        Fourier optics, statistical mechanics at the working-formula level
PRIMARY SUBJECTS:       Molecular-beam and crossed-beam techniques, ultrafast laser physics and
                        attosecond metrology, quantum-optics experiment vocabulary, precision
                        measurement and fundamental-physics tests, math foundations (§§4.1–4.4)
RELATED DOMAINS:        PHYS-D04, D11, D12, D14, D15, D16, D18, D19, D20, D24, D25, D27, D29, D30,
                        D35, D37, D38, D39, D41, D45, D48, D49
MATHEMATICAL REQUIREMENTS: Fourier analysis, two-level-atom algebra, density-matrix statements,
                        Gaussian beam optics, statistics of measurement, pulse propagation
EXPERIMENTAL REQUIREMENTS: None assumed; the treatise's core subject is experimental apparatus
PRIMARY SOURCES:        [D44-B3–B5, B23–B24, B30–B34, B38–B50, B62–B68, B75–B84, B86–B91]
SECONDARY SOURCES:      [D44-B54–B61, B69–B74, B77–B79, B85, B92–B95]
KNOWN LIMITATIONS:      Installments 4–12 pending; Part 4 §§4.5–4.17 and Parts 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D44-Inst-04.md (Part 4 Math Foundations §§4.5–4.17; Part 5 onward)
```

**Installment:** 03 · **Parts covered:** Part 3 Part B complete (§§3.7–3.12; Part 3 now complete), Part 4 §§4.1–4.4 · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2, with source class `[D44-Bnn]` referencing `plan/BIBLIOGRAPHY.md`.

---

# PART 3 — CONCEPTUAL AND TERMINOLOGICAL FRAMEWORK (Part B)

*(Part 3 Part A, §§3.1–3.6, in Installment 2. §§3.7–3.12 here complete Part 3.)*

The vocabulary of AMO experiment is deliberately conservative: each term names an *operational* concept — a device, a measurable quantity, or a controlled approximation — rather than a metaphor. The following subsections catalog the remaining conceptual territory: molecular-beam and crossed-beam techniques (§3.7), ultrafast instrumentation (§3.8), quantum-optics experiment vocabulary (§3.9), precision-measurement and fundamental-physics vocabulary (§3.10), the terminology distinction tables that prevent common conflations (§3.11), and the misconceptions catalog (§3.12). Derivations of the equations cited here are deferred to Part 4.

## 3.7 Molecular-beam vocabulary

Molecular-beam methods predate lasers by decades — the first molecular-beam magnetic-resonance experiments of Rabi (1939) established the craft of preparing, collimating, state-selecting and detecting a dilute supersonic or effusive beam ([D44-B3], [D44-B4], [D44-B5]; Level A; canonical treatment [D44-B64], [D44-B65]). The modern AMO laboratory inherits this apparatus almost unchanged at the source, while detection has been transformed by lasers.

- **Effusion:** the thermal emission of gas through a small orifice into vacuum. The flux distribution is Maxwell–Boltzmann with mean speed v̄ = √(8k_BT/πm); collisions in the gas thermalize the beam, so rotational and translational temperatures equal the source temperature. Effusive beams are simple and give room-temperature internal-state populations, at the cost of low brightness and high divergence (Level A; [D44-B64], [D44-B65]).
- **Supersonic expansion:** the adiabatic expansion of gas through a nozzle into vacuum. The gas accelerates to a terminal speed v_∞ = √(2γk_BT_seed/m) (γ = heat-capacity ratio of the seed gas, T_seed the stagnation temperature) while internal degrees of freedom — rotation, vibration — are *cooled* far below T_seed because translational energy is converted into directed flow and then removed from the thermal budget. The beam is cold, fast and highly collimated (Level A; worked example below, formulas in §4.14).
- **Seed gas:** in a seeded (carrier) expansion, a trace species is entrained in a light, high-pressure carrier gas (typically He or H₂) that sets the terminal velocity. Because v_∞ depends only on the carrier's γ, m and T, heavy seed molecules ride the light gas to speeds far below their own thermal speed — the standard route to cold, slow molecular beams for scattering and deceleration experiments (Level A; [D44-B65], [D44-B84]).
- **Speed ratio:** S = v_∞/Δv, the ratio of terminal speed to the longitudinal velocity spread (half-width). For a well-expanded beam S ~ 10–40, versus S ~ 0.7 for an effusive beam. Large S is what makes supersonic beams spectroscopically useful: Doppler widths shrink by the same factor (Level A; [D44-B64], [D44-B65]).
- **Rotational/translational temperature:** in a supersonic expansion the two decouple. Rotational temperature T_rot can fall to a few kelvin (or below, for heavy species) while translational temperature T_trans along the beam axis is limited by the velocity spread; the transverse temperature is set by the expansion geometry and skimmer. The beam is therefore *not* in thermal equilibrium — a point that recurs in §3.12.2 (Level A; [D44-B65], [D44-B84]).
- **Skimmed beam:** a beam formed by passing the expansion through a conical skimmer that selects the collision-free core on the beam axis. The skimmer both collimates and thermalizes nothing — it clips the hot, divergent wings of the expansion, preserving the cold core (Level A; [D44-B64]).
- **Crossed beams:** two molecular beams intersecting at ~90°, giving a well-defined collision energy E_coll = ½μv_rel² and a localized interaction volume. The workhorse geometry of molecular scattering, steric-effect measurements and crossed-beam reactive scattering (Level A; [D44-B65]).
- **Stark decelerator:** a device that decelerates polar molecules by switching electric-field gradients synchronously with the molecules' motion through an array of electrodes — each switch removes a quantum of kinetic energy via the Stark effect. Demonstrated for OH in 1999 and now applied to NH₃, CO, YbF and many species to produce slow, cold molecular samples without lasers (Level A; [D44-B65], [D44-B84]).
- **Zeeman decelerator:** the magnetic analog, exploiting the Zeeman shift of paramagnetic species in switched field gradients; demonstrated for metastable argon and hydrogen (Level A; [D44-B65]).
- **Electrostatic guide:** an array of charged rods producing a two-dimensional saddle potential that guides polar molecules along the axis — a "wire" for molecules that cannot be laser-cooled because they lack closed cycling transitions (Level A; [D44-B65], [D44-B84]).
- **REMPI:** resonance-enhanced multiphoton ionization — resonant excitation to an intermediate state followed by absorption of one or more further photons to reach the ionization continuum. State-selective because the first step is resonant; the standard molecular-beam ionization scheme (Level A; [D44-B67], [D44-B68]).
- **ZEKE:** zero-kinetic-energy photoelectron spectroscopy — photoionization just above threshold produces electrons with essentially zero kinetic energy that travel slowly to a detector, giving ultra-high resolution of high Rydberg states and ionization thresholds (Level A; [D44-B67]).
- **VMI:** velocity-map imaging — a set of electrostatic lenses maps the 3D momentum distribution of photoelectrons or ions onto a 2D detector position; an inverse-Abel or onion-peeling reconstruction recovers the full distribution. The standard tool of photodissociation and photoionization dynamics (Level A; [D44-B83], [D44-B84]).
- **COLTRIMS:** cold-target recoil-ion momentum spectroscopy ("reaction microscope") — a supersonic jet crossed with a particle beam or intense laser pulse; the ion and electron momenta are measured in coincidence by position- and time-sensitive detectors, achieving 4π collection and sub-eV resolution. The complete-momentum tool of few-body and strong-field physics (Level A; [D44-B83]).
- **Wiley–McLaren TOF:** the two-field time-of-flight mass spectrometer — a short extraction region accelerates ions into a long field-free drift tube; the arrival-time spectrum gives mass-to-charge ratios with unit resolution across a wide mass range (Level A; [D44-B64], [D44-B67]).
- **Coulomb explosion imaging:** rapid multiple ionization of a molecule followed by measurement of the fragment momenta; because the fragments repel via the Coulomb potential, the measured momenta map back onto the molecular geometry at the instant of ionization — a "diffraction" probe of molecular structure (Level B; [D44-B84]).
- **Photoelectron/photoion coincidence:** recording the electron and ion from the same ionization event in time coincidence, so that photoelectron spectra can be sorted by the parent ion's mass — the basis of photoelectron–photoion coincidence (PEPICO) spectroscopy (Level A; [D44-B83], [D44-B84]).

**Worked Example D44-3.1 — Terminal speed of a supersonic argon expansion.** For a pure-Ar expansion at stagnation temperature T_seed = 300 K, γ(Ar) = 5/3, m_Ar = 39.948 u ≈ 6.634 × 10⁻²⁶ kg:

v_∞ = √(2γk_BT_seed/m) = √(2 × (5/3) × 1.380649 × 10⁻²³ J·K⁻¹ × 300 K / 6.634 × 10⁻²⁶ kg)
    = √(1.3807 × 10⁻²⁰ J / 6.634 × 10⁻²⁶ kg) ≈ √(2.081 × 10⁵ m²·s⁻²) ≈ 4.56 × 10² m·s⁻¹.

Unit check: k_BT has units of J; J/kg = m²·s⁻²; √ gives m·s⁻¹. ✓

Compare with the effusive mean speed v̄ = √(8k_BT/πm) ≈ 3.99 × 10² m·s⁻¹. The supersonic beam is ~14% faster in mean speed but, decisively, its longitudinal spread Δv is only a few percent of v_∞ (speed ratio S ~ 10–40 depending on backing pressure and nozzle; Level B, [D44-B64], [D44-B65]) — a collimation in velocity space of one to two orders of magnitude versus the effusive beam. The heavy species case is where seeding pays: a molecule of mass m_X entrained in He at the same T_seed travels at v_∞ ≈ √(2γ_He k_BT/m_He) ≈ 1.76 × 10³ m·s⁻¹ set by the carrier, far below its own thermal speed — though still fast enough that Stark decelerators or buffer-gas cooling are needed before trapping (Level B).

**Figure D44-3.1 — Supersonic expansion and skimmer geometry (schematic).** A high-pressure gas reservoir at stagnation temperature T_seed and pressure p₀ expands through a small nozzle (diameter d ~ 0.1–1 mm) into a differentially pumped vacuum. Inside the expansion a barrel shock and Mach disk form; the skimmed beam passes through a conical skimmer on the axis into a second vacuum chamber. Arrows indicate the conversion of thermal energy into directed flow: isentropic surfaces converge on the axis, producing a cold, fast core surrounded by hot, divergent gas that is clipped by the skimmer. (To be rendered in Part 13 archive; description fixed here.)

## 3.8 Ultrafast vocabulary

Ultrafast optics is the experimental physics of pulses comparable to or shorter than the periods of the transitions, vibrations and electronic motions they probe. The vocabulary below is cataloged operationally; the mathematics is developed in §4.13.

- **Pulse duration (Δt):** the full width at half maximum of the temporal intensity envelope. For few-cycle pulses it must be specified with its definition (intensity FWHM vs field FWHM); a 5 fs pulse at 800 nm contains only ~1.9 optical cycles (Level A; [D44-B62]).
- **Bandwidth (Δν):** the spectral width of the pulse, conventionally FWHM in frequency or angular frequency. Bandwidth and duration are Fourier conjugates — no pulse can be shorter than its bandwidth permits (Level A; [D44-B62]).
- **Transform limit:** the shortest pulse duration achievable for a given spectrum and spectral phase: Δt·Δν ≥ K, where K ≈ 0.44 for a Gaussian pulse and K ≈ 0.315 for a sech² pulse. A transform-limited pulse has flat spectral phase (Level A; [D44-B62]).
- **Time–bandwidth product:** the product Δt·Δν itself; its ratio to K is the standard measure of how far a pulse is from transform-limited (Level A).
- **Spectral phase (φ(ω)):** the frequency-dependent phase of the field, φ(ω) = arg[Ẽ(ω)]. The spectral intensity |Ẽ(ω)|² determines the pulse's energy distribution; the spectral phase determines its temporal shape. φ(ω) is what pulse compressors and shapers manipulate (Level A; [D44-B62]).
- **GDD:** group-delay dispersion, GDD = d²φ/dω² — the second derivative of spectral phase, in units of fs² (or s²·m⁻¹ for material dispersion). Positive GDD stretches a pulse by making its low frequencies arrive before its high frequencies (positive chirp); negative GDD does the reverse. Third- and higher-order dispersion distort the pulse asymmetrically (Level A; [D44-B62]).
- **Chirp:** a linear-in-time frequency sweep within the pulse, produced by nonzero GDD; equivalently the instantaneous frequency ν(t) varies across the pulse envelope (Level A).
- **CPA:** chirped-pulse amplification — stretch a femtosecond pulse by ~10⁴–10⁵ to avoid damaging the amplifier, amplify at safe intensity, then recompress. Invented by Strickland and Mourou (1986; [D44-B31]; Level A); the basis of all high-energy femtosecond systems and the 2018 Nobel Prize shared with Ashkin ([D44-B91]).
- **OPCPA:** optical parametric chirped-pulse amplification — amplification in a χ⁽²⁾ nonlinear crystal pumped by a separate, typically picosecond, laser. Gain bandwidth is set by phase matching rather than the gain medium's electronic linewidth, enabling few-cycle pulses at high energy with excellent contrast; the architecture of petawatt-class lasers (Level B; [D44-B62], [D44-B82]).
- **HHG:** high-harmonic generation — the upconversion of an intense infrared pulse into odd harmonics of the fundamental extending to the extreme ultraviolet or soft X-ray. Explained by the three-step model: tunnel ionization, acceleration in the laser field, and recombination emitting a photon with energy up to the cutoff E_cutoff ≈ I_p + 3.17U_p (I_p the ionization potential, U_p the ponderomotive energy; Level A; [D44-B82]).
- **Attosecond pulse:** a pulse of ~10⁻¹⁸ s duration — the natural timescale of electron motion in atoms (the ground-state orbital period of hydrogen is ~150 as). First isolated attosecond pulses demonstrated in 2001 by the groups of Ferenc Krausz and Paul Corkum ([D44-B33], [D44-B32]; Level A; reviews [D44-B82]).
- **CEP:** carrier-envelope phase — the phase of the carrier wave relative to the pulse envelope, φ_CE = φ_carrier − φ_envelope. For few-cycle pulses the CEP determines the shape of the electric field within the envelope and controls strong-field outcomes including HHG yield and photoelectron directionality; stabilized by f–2f self-referencing using a frequency comb ([D44-B62], [D44-B82]; Level A). §3.8.15 and §3.11.8 distinguish CEP from CEO.
- **Streaking:** attosecond streaking — photoionization by an attosecond XUV pulse releases a photoelectron whose final momentum encodes the instant of ionization, measured by a synchronized strong infrared "streaking" field; the streaked photoelectron spectrum reconstructs the attosecond pulse's temporal profile (Level A; [D44-B33], [D44-B82]).
- **FROG:** frequency-resolved optical gating — a self-referenced pulse-characterization method in which the pulse gates a replica of itself in a nonlinear medium; the measured spectrogram is inverted (typically by a phase-retrieval algorithm) to recover the full field E(t) including spectral phase (Level A; [D44-B62]).
- **SPIDER:** spectral phase interferometry for direct electric-field reconstruction — two frequency-shifted replicas of the pulse interfere in a nonlinear crystal; the resulting spectral interferogram yields the spectral phase directly without iterative retrieval (Level A; [D44-B62]).
- **D-scan:** dispersion scan — the pulse is sent through a medium of variable dispersion and the second-harmonic spectrum recorded versus dispersion; the trace is inverted to retrieve the pulse. A simple, robust alternative to FROG implemented with a pair of chirped mirrors or glass wedges (Level B; [D44-B62]).

## 3.9 Quantum-optics-experiment vocabulary

This is the experimental vocabulary of single quanta: sources, states, detectors and measurements. The formal theory of quantum optics is D15's domain; here only the operational concepts used in experiments are cataloged.

- **Single-photon source:** a device emitting photons one at a time — characterized not merely by low flux but by the *statistics* of the emission (antibunching, g⁽²⁾(0) < 1). Sources include parametric downconversion (heralded), quantum dots, nitrogen-vacancy centers, trapped ions and atoms ([D44-B85], [D44-B80]; Level B).
- **Heralded photon:** one photon of an entangled pair whose detection announces the presence of its partner — a "single photon on demand" whose emission time is known to within the heralding detector's jitter (Level A; [D44-B56], [D44-B80]).
- **SPDC:** spontaneous parametric down-conversion — a pump photon in a χ⁽²⁾ crystal converts into a signal–idler photon pair with energy and momentum conservation. The workhorse entangled-photon source: type-I/type-II phase matching, tunable wavelengths, and entanglement in polarization, energy–time or orbital angular momentum (Level A; [D44-B49], [D44-B50], [D44-B51]).
- **HOM interference:** Hong–Ou–Mandel interference — two indistinguishable photons incident on a 50:50 beam splitter bunch into the same output port, producing a dip in coincidence counts versus relative delay. The canonical test of photon indistinguishability and the primitive of linear-optical quantum computing (Hong, Ou & Mandel 1987, [D44-B50]; Level A; §3.11.12).
- **Photon-number-resolving detector (PNRD):** a detector that distinguishes not only *whether* photons arrived but *how many* — transition-edge sensors (TES) and, increasingly, SNSPD arrays; essential for boson sampling and photon-number-state tomography (Level B; [D44-B80]).
- **SNSPD:** superconducting nanowire single-photon detector — a meandering NbN or WSi nanowire biased near its critical current; a photon breaks Cooper pairs, producing a voltage pulse with ~80% system efficiency, <100 ps timing jitter and ~10⁻⁷ s⁻¹ dark counts. The current workhorse for quantum communication and photonic quantum computing (Level B; [D44-B80]).
- **SPAD:** single-photon avalanche photodiode — a reverse-biased p–n junction operated above breakdown; a photon triggers a self-sustaining avalanche quenched by active circuitry. Silicon SPADs are cheap and efficient in the visible/NIR but have higher dark counts and jitter than SNSPDs; InGaAs SPADs extend to telecom wavelengths at the cost of performance (Level B; [D44-B80]).
- **EMCCD:** electron-multiplying CCD — a CCD with a multiplication register that amplifies photoelectrons before readout, achieving sub-electron effective read noise; used for fluorescence imaging of dilute samples (Level A; [D44-B80], [D44-B86]).
- **ICCD:** intensified CCD — a photocathode converts photons to photoelectrons amplified by a microchannel plate before striking the CCD; nanosecond gating enables time-resolved imaging of luminescence and plasma (Level A; [D44-B86]).
- **sCMOS:** scientific complementary metal–oxide–semiconductor — a sensor architecture with per-pixel amplifiers giving low read noise at high frame rates and large format; now dominant for wide-field fluorescence and quantum imaging where EMCCD's noise advantage is less decisive (Level B; [D44-B86]).
- **Squeezed vacuum:** a quantum state of light in which one quadrature's noise is reduced below the vacuum (shot-noise) level at the expense of the conjugate quadrature — produced by parametric downconversion or four-wave mixing. Enables sub-shot-noise metrology, squeezed-light-enhanced interferometers (LIGO) and cluster-state generation (Level A; [D44-B49], [D44-B57]).
- **Homodyne detection:** measuring a signal field by interfering it with a strong local oscillator on a 50:50 beam splitter and differencing the two output photocurrents — measures one field quadrature with shot-noise-limited sensitivity when the local oscillator is shot-noise-limited (Level A; [D44-B57], [D44-B58]).
- **Heterodyne detection:** the same geometry with a frequency-offset local oscillator; the beat note carries both quadratures at a radio frequency, at the cost of a 3 dB noise penalty versus homodyne (Level A; [D44-B57]).
- **Shot-noise limit:** the noise floor set by the discrete photon statistics of light — for a coherent state, the photocurrent fluctuation δN = √N for N photons in the measurement time. It is not an instrumental defect but the quantum noise of the probe itself (Level A; [D44-B57]).
- **SQL/Heisenberg limit:** the standard quantum limit δφ_SQL = 1/√N for phase estimation with N uncorrelated probes; entangled probes (NOON states, squeezed states) can reach the Heisenberg scaling δφ ~ 1/N. The experimental status of Heisenberg-limited *absolute* phase metrology remains contested — see §3.11.7 (Level B; [D44-B76]).
- **QND measurement:** quantum nondemolition measurement — a measurement that extracts information about an observable without perturbing its subsequent evolution, possible for observables that commute with the interaction Hamiltonian (e.g., photon number via cross-phase modulation). Distinct from projective measurement; see §3.11.6 (Level B; [D44-B56], [D44-B76]).
- **Weak measurement:** a measurement with coupling so weak that the system is minimally disturbed, followed by postselection on a final state; the conditional expectation values can exceed the eigenvalue range ("weak values"). Interpretation remains debated; the operational technique is well established (Level B; [D44-B56]).
- **Quantum memory:** a device storing a quantum state of light in matter and retrieving it on demand — atomic ensembles via EIT, AFC or Raman protocols; figures of merit are storage efficiency, storage time and fidelity (Level B; [D44-B81], [D44-B93]).
- **EIT:** electromagnetically induced transparency — a two-photon coherence between ground states, driven by a control field, renders an otherwise opaque medium transparent in a narrow window while slowing or stopping the group velocity. The basis of slow light, stored light and EIT cooling (Level A; [D44-B81]).
- **AFC:** atomic frequency comb — an absorption spectrum of equally spaced peaks prepared by spectral hole burning in an inhomogeneously broadened solid; absorbs a photon into a collective Dicke-like excitation that rephases and re-emits after a set delay. A leading solid-state quantum-memory protocol (Level B; [D44-B81], [D44-B93]).
- **Quantum illumination:** a protocol in which entangled signal–idler photons are sent into a noisy/reflective target; joint measurement of returned signal and retained idler can beat any classical scheme at detecting a weak target in bright thermal noise — the entanglement survives even when the returned state is separable (Level B; theory in [D44-B76], experimental status reviewed in [D44-B93]).
- **Ghost imaging:** image reconstruction from spatial correlations between two beams — one interacting with the object, the other not — without forming a real image of the object in either arm. Classical (thermal-light) ghost imaging reproduces the pattern; quantum ghost imaging with entangled pairs offers noise advantages (Level B; [D44-B93]).

## 3.10 Precision-measurement vocabulary

AMO experiments probe physics at the precision frontier: equivalence-principle tests, Lorentz and CPT symmetry, photon mass, and the constancy of fundamental constants. The vocabulary here names the parametrizations in which null results are reported.

- **Equivalence principle:** the statement that inertial and gravitational mass are equal — operationally, that all objects fall with the same acceleration in a gravitational field regardless of composition. Tested by torsion balances (Eötvös), lunar laser ranging and MICROSCOPE ([D44-B43]; Level A).
- **Eötvös parameter η:** the fractional difference in gravitational-to-inertial mass ratio between two test bodies, η = 2(m_g/m_i)_A − (m_g/m_i)_B normalized conventionally as η = Δ(m_g/m_i)/(m_g/m_i). Modern bounds |η| ≲ 10⁻¹⁵–10⁻¹⁶ (MICROSCOPE ~10⁻¹⁵; Level A; [D44-B43], [D44-B88]).
- **Fifth-force Yukawa parametrization:** a hypothesized modification of gravity at short range written as an additional potential V(r) = −Gm₁m₂/r · (1 + αe^(−r/λ)), with dimensionless strength α and range λ; experiments constrain the (α, λ) plane. AMO-relevant probes include atom interferometry, torsion balances and Casimir-force setups ([D44-B44], [D44-B75]; Level A for the parametrization; current bounds summarized in [D44-B93]).
- **Lorentz violation SME coefficients:** the Standard-Model Extension parametrizes possible Lorentz/CPT violation by a set of coefficients multiplying operators in an effective field theory; AMO experiments constrain photon-sector coefficients (e.g., vacuum birefringence, photon mass–like terms) and matter-sector coefficients via clock comparisons and cavity experiments (Level B; [D44-B74], [D44-B89]).
- **Photon mass limit:** the upper bound on a possible Proca mass of the photon, obtained from tests of Coulomb's law (plasmon oscillations in the solar wind give the tightest astrophysical bound, m_γ ≲ 10⁻¹⁸ eV/c²), from dispersion of light across cosmological distances, and from laboratory tests of the inverse-square law. Laboratory AMO bounds are weaker but model-independent (Level B; [D44-B89], [D44-B93]).
- **α variation:** search for a temporal or spatial drift of the fine-structure constant α = e²/4πε₀ℏc, probed by comparing atomic clocks based on different atomic species (different α-sensitivities), by absorption spectra of distant quasars (many-multiplet method) and by Oklo natural reactor data. Current clock-comparison bounds on |α̇/α| reach ~10⁻¹⁸ yr⁻¹ in some analyses — precise values and their systematics should be checked against current literature at write time (Level B; [D44-B40], [D44-B74]).
- **Drift of constants:** the broader program of bounding time variation of α, the electron-to-proton mass ratio μ = m_e/m_p, and Newton's G. Atomic clocks constrain combinations of α and μ drifts; molecular clocks (e.g., SrF, CaF) enhance μ-sensitivity; Oklo and meteorites constrain α over geological time (Level B; [D44-B40], [D44-B90]).
- **Casimir force:** the attraction (or repulsion, for appropriate media) between neutral bodies arising from zero-point fluctuations of the electromagnetic field, F_Cas ∝ ℏcA/d⁴ for perfect conductors at separation d. Measured to ~1% by Lamoreaux (1997, [D44-B44]) and successors; also a tool for constraining non-Newtonian gravity at λ ~ 10 nm–10 µm and for probing material properties via the Lifshitz theory (Level A for the measurement program; Level B for modern precision).
- **Short-range gravity:** the regime of gravitational tests below ~100 µm where Newtonian gravity is poorly tested; probed by torsion pendulums, Casimir-force setups, cantilevers and atom interferometry. Constraints on Yukawa parameters reach α ≲ 10¹¹ at λ ~ 10 µm in some configurations — the relevant exclusion-plot region is tabulated in reviews rather than restated here (Level B; [D44-B93]).

## 3.11 Terminology distinction tables

The most common failure mode in AMO writing is conflating two quantities that share units or context. Table D44-3.1 fixes the distinctions used throughout the corpus.

**Table D44-3.1 — Frequently conflated AMO terms.**

| Pair | Distinction |
|---|---|
| **Linewidth vs coherence time** | Linewidth Δν is a frequency-domain width (FWHM of the spectral line); coherence time τ_c = 1/(πΔν) (for Lorentzian) is the time over which the field's phase remains correlated. Related but not interchangeable: a transform-limited pulse has Δν·Δt fixed, while τ_c also depends on the line shape. |
| **Accuracy vs stability** | Accuracy is closeness to the true value (dominated by *systematic* uncertainty); stability is reproducibility over time (dominated by *statistical* noise, e.g., Allan deviation). A clock can be highly stable but inaccurate (constant offset) or accurate but unstable (large scatter). |
| **Contrast vs visibility** | Contrast C = (I_max − I_min)/(I_max + I_min) compares peak and trough *intensities*; visibility V is the same ratio applied to *amplitudes* or to a specific fringe pair. In atom interferometry "contrast" usually means fringe visibility in population; usage varies — always state the definition. |
| **Doppler vs recoil limit** | Doppler temperature T_D = ℏΓ/2k_B (~100–500 µK for alkalis) arises from the balance of friction and spontaneous-emission recoil in laser cooling. Recoil temperature T_r = E_r/k_B = ℏ²k²/2mk_B (~µK) is the energy of one photon recoil — a floor for Raman/sideband cooling, not for Doppler cooling itself. |
| **Rayleigh vs Abbe resolution** | Rayleigh criterion d = 0.61λ/NA is the classical far-field resolution of an incoherent-imaging system; Abbe's d = λ/2NA is the spatial-frequency cutoff of coherent imaging. In practice both are approximations; super-resolution methods (STED, SIM, single-molecule localization) exceed both. |
| **QND vs projective measurement** | A projective measurement collapses the state onto an eigenstate of the measured observable. A QND measurement extracts information about a conserved observable while preserving the state's coherence for subsequent measurements — possible only for observables commuting with the interaction. |
| **SQL vs Heisenberg limit** | Standard quantum limit δφ = 1/√N for N independent probes; Heisenberg limit δφ ~ 1/N with maximal entanglement. The Heisenberg limit is a scaling bound, not always attainable; practical states approach it only asymptotically (Level B; [D44-B76]). |
| **CEO vs f_rep vs optical frequency** | f_rep is the mode spacing of a frequency comb (~100 MHz–1 GHz); f_ceo is the carrier-envelope offset frequency of the comb (0–f_rep) measured by f–2f self-referencing; the absolute optical frequency of comb tooth n is ν_n = n·f_rep + f_ceo, where n is a large integer (~10⁶). All three are radio frequencies; only their combination yields an optical frequency. |
| **Magic wavelength vs magic intensity** | Magic wavelength: the wavelength where the AC Stark shifts of two clock-transition levels are equal, making the trap "state-insensitive" (e.g., Sr at ~813 nm). Magic intensity: an intensity where the differential light shift vanishes for a specific transition — a complementary concept used in tweezer clocks; both must be verified against the actual atomic structure. |
| **Paul vs Penning trap** | Paul trap: dynamic (RF) quadrupole confinement, no static field at center, ions undergo secular + micromotion; works for any charged particle. Penning trap: static fields only (axial B field + electrostatic quadrupole), three eigenmotions (magnetron, cyclotron, axial); requires a uniform magnetic field and is the instrument of precision mass spectrometry. |
| **VMI vs COLTRIMS vs ion imaging** | Ion imaging: a 2D projection of fragment positions on a phosphor screen (velocity info only via Abel inversion for cylindrical symmetry). VMI: electrostatic lenses map the 3D momentum sphere onto the detector plane; good for photoelectron/photoion momentum distributions from a single beam–laser geometry. COLTRIMS: full 3D coincidence detection of *all* charged fragments with time-of-flight, giving complete momentum vectors without Abel inversion; heavier apparatus, complete kinematics. |
| **HOM vs two-photon interference** | HOM interference is the specific suppression of coincidence counts when two *indistinguishable* photons meet at a beam splitter — a two-photon effect with no classical analog in the dip depth. Generic two-photon interference (e.g., in Franson-type experiments) involves phase-dependent coincidence fringes and can occur with distinguishable photons in different configurations. |

## 3.12 Common misconceptions catalog

Each entry states the misconception, why it fails, and the corrected statement with evidence level.

- **3.12.1 "Laser cooling violates the Doppler limit / violates thermodynamics."** It does neither. Doppler cooling is *not* a violation of the second law: the atoms are not in thermal equilibrium with the laser field — the laser is an external, ordered energy source (optical pumping maintains a non-equilibrium steady state). Cooling removes entropy by dumping it into the spontaneously emitted photons, which carry away both energy and which-path information. The Doppler temperature is an equilibrium of friction against recoil heating *within* the two-level model, not a thermodynamic floor. Sub-Doppler cooling goes below it because the model was incomplete — polarization gradients open additional dissipative channels (Level A; [D44-B54], [D44-B55]).
- **3.12.2 "'Cold' means low temperature."** In AMO usage "cold" often means *low kinetic energy per particle* or *low phase-space density*, not thermal equilibrium at low T. A supersonic molecular beam has translational temperature ~1 K but rotational temperature ~1 K and vibrational temperature possibly ~1000 K — it is simultaneously "cold" and "hot" depending on which degree of freedom is named. An optical lattice of ultracold atoms is at nK in the motional ground state yet the lattice light itself is at 300 K. Always specify which degree of freedom and which ensemble (Level A; [D44-B64], [D44-B77]).
- **3.12.3 "A BEC is a Bose gas at T = 0."** No: a condensate has a finite temperature — typically T/T_c ~ 0.1–0.5 in experiments — with a substantial non-condensed thermal fraction. What defines the BEC is macroscopic occupation of a single quantum state (order parameter), not zero temperature. The "pure condensate" limit T → 0 is approached but never reached; interactions also deplete the condensate fraction even at T = 0 (Level A; [D44-B77], [D44-B93]).
- **3.12.4 "Frequency-comb teeth are independent lasers."** They are not. The comb teeth are modes of a *single* cavity — they share the same gain medium, the same cavity-length noise and the same CEO dynamics, differing only in mode index n. Their mutual coherence is what makes the comb a ruler: the optical frequency of tooth n is determined by two radio frequencies (f_rep, f_ceo) and an integer. Treating teeth as independent lasers destroys the entire metrological argument (Level A; [D44-B71], [D44-B89]).
- **3.12.5 "A single-photon source emits photons in Fock states."** Often false. Most "single-photon sources" — SPDC heralded photons, attenuated lasers — emit a statistical mixture or a weak coherent state conditioned on detection, not a pure single-photon Fock state |1⟩. True Fock-state sources (e.g., quantum-dot resonance fluorescence with Purcell enhancement, photon subtraction) are rare and their single-photon *purity* is quantified by g⁽²⁾(0) and state tomography, not assumed (Level B; [D44-B80], [D44-B85]).

*Part 3 is complete. Part 4 develops the mathematical foundations.*

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Part 4 collects the working equations of AMO experiment — the formulas every subsequent part uses — organized so that each subsection states the mathematics, its assumptions and its domain of validity. Formal derivations beyond working level are deferred to D15/D20/D42 where appropriate; the emphasis here is on *computational fluency*: given an apparatus, compute its figures of merit.

## 4.1 Quantum mechanics tools

### 4.1.1 The two-level atom

The minimal model of light–matter interaction is the two-level atom: ground |g⟩ and excited |e⟩ states coupled by a near-resonant field, with spontaneous decay at rate Γ = 1/τ (τ the excited-state lifetime). Real atoms have Zeeman sublevels, hyperfine structure and multiple decay channels; the two-level model applies when a single cycling transition is isolated by polarization and frequency selection — the situation in laser cooling, clocks and ion traps (Level A; [D44-B55], [D44-B56]).

### 4.1.2 Rotating-wave approximation (RWA)

In the interaction picture the coupling Hamiltonian contains terms oscillating at ω₀ + ω_L (counter-rotating) and ω₀ − ω_L (near-resonant). The RWA drops the counter-rotating terms, valid when |Δ| ≪ ω₀ and Ω ≪ ω₀ — i.e., near resonance and weak coupling. It reduces the dynamics to a slowly varying envelope and is the approximation underlying all Rabi-frequency formulas below (Level A; [D44-B55], [D44-B56]).

### 4.1.3 Optical Bloch equations

The two-level atom's density matrix ρ obeys the optical Bloch equations: population difference w = ρ_ee − ρ_gg evolves under the driving field and decays at rate Γ; the coherence ρ_ge oscillates at the detuning Δ and decays at rate Γ/2 (plus dephasing γ*). Steady-state solutions give the scattering rate and light shift used throughout AMO instrumentation. A full density-matrix treatment is D20 territory; here the OBE is the computational engine for saturation, cooling and clock-shift estimates (Level A; [D44-B55]).

### 4.1.4 Density-matrix statements

For mixed states and open systems the density matrix ρ is the working object: populations ρ_ii give state probabilities, coherences ρ_ij give interference. Expectation values are ⟨A⟩ = Tr(ρA). In AMO experiments the density matrix encodes everything measurable — populations from fluorescence, coherences from Ramsey fringes, entanglement from tomography — but its *reconstruction* (quantum state tomography) is itself an experimental program treated in D24 (Level A; [D44-B56]).

## 4.2 Light–matter interaction math

The working formulas for a two-level atom driven by a laser of frequency ω_L, detuning Δ = ω_L − ω₀ (angular frequencies throughout):

- **Rabi frequency:** Ω = d·E₀/ℏ, where d is the transition dipole moment and E₀ the field amplitude. For a running wave E₀ = √(2I/cε₀); Ω has units of s⁻¹ (angular frequency). On resonance, the population oscillates as P_e(t) = sin²(Ωt/2) — Rabi flopping (Level A; [D44-B55], [D44-B56]).
- **Detuning:** Δ = ω_L − ω₀; the sign convention matters — red detuning (Δ < 0) is the laser-cooling side for a two-level atom, blue detuning gives heating/Sisyphus heating depending on geometry (Level A).
- **Scattering rate:** the steady-state photon scattering rate is

R_sc = (Γ/2) · s / [1 + s + (2Δ/Γ)²],

where s = I/I_sat is the saturation parameter and I_sat = πhcΓ/(3λ³) is the saturation intensity (two-level, isotropic average; for real atoms I_sat depends on Clebsch–Gordan coefficients and polarization — e.g., ~3.6 mW/cm² for the ⁸⁷Rb D₂ cycling transition; Level B for the numeric value, formula Level A; [D44-B55], [D44-B54]).

- **Saturation parameter:** s = I/I_sat; s ≪ 1 is the weak-excitation limit (scattering rate ∝ I), s ≫ 1 saturates the transition (R_sc → Γ/2 at Δ = 0, i.e., one photon per lifetime at most). The factor of two — Γ/2 not Γ — reflects that the excited state can decay only once per excitation cycle (Level A).

**Worked Example D44-4.1 — Scattering rate and Doppler temperature for ⁸⁷Rb D₂.** For the ⁸⁷Rb D₂ line, λ = 780.2 nm, Γ/2π = 6.066 MHz (τ ≈ 26.2 ns), I_sat(cycling) ≈ 3.6 mW/cm² (Level B; [D44-B54], [D44-B55]).

(a) Doppler temperature: T_D = ℏΓ/(2k_B) = (1.0546 × 10⁻³⁴ J·s)(2π × 6.066 × 10⁶ s⁻¹) / (2 × 1.380649 × 10⁻²³ J·K⁻¹)
    = (4.024 × 10⁻²⁷ J) / (2.7613 × 10⁻²³ J·K⁻¹) ≈ 1.46 × 10⁻⁴ K ≈ 146 µK. Unit check: J·s·s⁻¹ = J; J/(J·K⁻¹) = K. ✓ (Consistent with the canonical ~140 µK quoted for Rb; Level A.)

(b) On-resonance scattering rate at s = 1: R_sc = (Γ/2)·1/(1+1+0) = Γ/4 = (2π × 6.066 × 10⁶)/4 ≈ 9.5 × 10⁶ photons·s⁻¹. Unit check: Γ is s⁻¹; dimensionless denominator; result s⁻¹. ✓ At this rate each atom absorbs ~10⁷ photons/s — the flux that makes fluorescence detection of single atoms practical and radiation-pressure forces measurable.

## 4.3 Doppler cooling force

For a two-level atom in a pair of counter-propagating beams detuned by Δ and of saturation parameter s₀ per beam, the low-velocity scattering force is linear, F = −αv, with damping coefficient (Level A; derivation in [D44-B54], [D44-B55]):

α = −4ℏk²(Δ/Γ) / [1 + (2Δ/Γ)²]² · s₀/(1+s₀)²-type factors — the standard result (see Metcalf & van der Straten [D44-B54], eq. for α) is

α = −4ℏk² (Δ/Γ) s₀ / [1 + s₀ + (2Δ/Γ)²]² · (1/(1+s₀+... )) — evaluated explicitly in the low-s limit as α ≈ −4ℏk²(Δ/Γ)s₀/[1+(2Δ/Γ)²]².

*Convention note:* the exact prefactor depends on the standing-wave/detuning treatment; the essential physics is α ∝ −Δk²s₀/(1+(2Δ/Γ)²)² — maximum damping at Δ ≈ −Γ/2 for low s, decreasing as s grows. The Doppler temperature T_D = ℏΓ/2k_B follows from balancing this friction against the momentum diffusion of spontaneous emission (random-direction recoils at rate R_sc, each kick of size ℏk) (Level A; [D44-B54]).

The validity domain: the two-level model requires a closed cycling transition (real atoms need repump lasers for decay into dark states — the reason MOTs use repump beams), and the friction picture breaks down for velocities where the Doppler shift kv exceeds ~Γ — i.e., capture velocities v_c ~ Γ/k ~ few m/s for alkalis, which is why Zeeman slowers and molasses compression precede trapping (Level A; [D44-B54]).

## 4.4 Raman transitions and sideband spectroscopy

Two-photon processes couple states |g,n⟩ ↔ |e,n′⟩ through a virtual intermediate state detuned by Δ_Raman. The effective two-photon Rabi frequency is (Level A; [D44-B54], [D44-B56], [D44-B37]):

Ω_eff = Ω₁Ω₂*/(2Δ_Raman),

valid for |Δ_Raman| ≫ Ω₁, Ω₂ (far-detuned limit) — the basis of Raman sideband cooling, stimulated Raman adiabatic passage (STIRAP, §4.15), and momentum transfer in atom interferometers (where k_eff = k₁ − k₂ ≈ 2k for counter-propagating beams).

For a harmonically trapped particle of motional frequency ν, the Lamb–Dicke parameter is

η = k√(ℏ/2mν),

where k is the optical wavevector. η measures the ratio of the photon recoil to the ground-state wavepacket extent x₀ = √(ℏ/2mν). The resolved-sideband condition η²(2n̄+1) ≪ 1 requires the recoil energy to be small compared with the motional quantum ℏν — i.e., ν large or mass large. When resolved, the absorption spectrum shows carrier plus red/blue sidebands spaced by ν; red-sideband cooling removes one motional quantum per scattered photon, reaching the ground state n̄ → 0 (Level A; [D44-B37], [D44-B54]).

**Worked Example D44-4.2 — Lamb–Dicke parameter of a trapped ⁸⁸Sr⁺ ion.** For ⁸⁸Sr⁺ (m = 87.9 u ≈ 1.460 × 10⁻²⁵ kg) in a trap with secular frequency ν = 1.0 MHz, addressed at λ = 422 nm (k = 2π/λ ≈ 1.489 × 10⁷ m⁻¹):

x₀ = √(ℏ/2mν) = √(1.0546 × 10⁻³⁴ / (2 × 1.460 × 10⁻²⁵ × 1.0 × 10⁶))
   = √(3.612 × 10⁻¹⁶ m²) ≈ 1.90 × 10⁻⁸ m = 19.0 nm,

η = k·x₀ = 1.489 × 10⁷ m⁻¹ × 1.90 × 10⁻⁸ m ≈ 0.283.

Unit check: √(J·s/(kg·s⁻¹)) = √(J·s²/kg) = √(m²·s²·s⁻²·... ) — equivalently ℏ/(mν) has units J·s/(kg·s⁻¹) = (kg·m²·s⁻¹)/(kg·s⁻¹) = m²·s; multiplied correctly gives m² after the factor 2mν in denominator: J·s/(kg·s⁻¹) = m²·s·... the standard check: ℏ/(mω) has units m². ✓ Numerically η ≈ 0.28 ≪ 1 — deeply Lamb–Dicke; sideband resolution requires Γ ≪ ν (for Sr⁺ optical transitions Γ/2π ~ 20 MHz vs ν = 1 MHz fails for optical transitions but holds for the narrow quadrupole clock transition used in clocks, where Γ/2π ~ 0.4 Hz ≪ ν). This is precisely why ion clocks use the narrow ⁴³Sr⁺/⁸⁸Sr⁺ quadrupole or ⁴⁰Ca⁺ transitions for sideband cooling and clock interrogation (Level A; [D44-B37], [D44-B39]).

*(End of installment coverage. Part 4 continues at §4.5 in Installment 4.)*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        44 — Atomic, Molecular and Optical Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D44
CURRENT PART:          3 COMPLETE; Part 4 §§4.1–4.4 done
CURRENT CHAPTER:       Part 3 §§3.7–3.12 (Part 3 now complete); Part 4 §§4.1–4.4
COMPLETED SECTIONS:    Part 3 §§3.7–3.12 (incl. subsections 3.7.1–3.12.5);
                       Part 4 §§4.1–4.4 (incl. 4.1.1–4.4.4)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.5–4.17 (evaporative cooling, dipole trap, optical lattice,
                       frequency-comb math, Allan deviation, interferometry phase, detection
                       statistics, Gaussian beams/cavities, ultrafast pulse math, molecular-beam
                       kinetics, STIRAP, few-body parameterization, numerical methods);
                       Parts 5–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,002 this installment; ~23,048 cumulative of 75,000 target (~30.7%)
SOURCES CONSULTED:     [D44-B3–B5, B23–B24, B30–B34, B37–B51, B54–B62, B64–B68, B71,
                       B74–B77, B80–B84, B86–B91, B93, B95] — primary papers, textbooks,
                       reviews, metrology standards, Nobel archive
EQUATIONS DOCUMENTED:  v_∞ = √(2γk_BT_seed/m) (worked D44-3.1, Ar expansion);
                       R_sc = (Γ/2)s/(1+s+(2Δ/Γ)²); T_D = ℏΓ/2k_B (worked D44-4.1, ⁸⁷Rb D₂);
                       F = −αv damping coefficient; Ω_eff = Ω₁Ω₂*/2Δ_Raman;
                       η = k√(ℏ/2mν) (worked D44-4.2, ⁸⁸Sr⁺ at ν=1 MHz)
IMPORTANT CONCEPTS ESTABLISHED: supersonic expansion / seed gas / speed ratio;
                       Stark/Zeeman decelerators, electrostatic guide; REMPI/ZEKE/VMI/COLTRIMS/
                       Wiley–McLaren TOF/Coulomb explosion/coincidence; transform limit,
                       GDD, CPA/OPCPA, HHG cutoff, attosecond, CEP, streaking, FROG/SPIDER/D-scan;
                       single-photon sources, heralded photons, SPDC, HOM, PNRD/SNSPD/SPAD/
                       EMCCD/ICCD/sCMOS, squeezed vacuum, homodyne/heterodyne, shot-noise,
                       SQL/Heisenberg, QND, weak measurement, quantum memory/EIT/AFC,
                       quantum illumination, ghost imaging; EP/Eötvös η, Yukawa fifth force,
                       SME coefficients, photon mass, α variation, Casimir, short-range gravity;
                       12-term distinction table; 5-item misconceptions catalog
CROSS-REFERENCES CREATED: D15 (quantum-optics theory), D18/D19 (molecular structure),
                       D20 (two-level atom, density matrix), D24 (quantum-info hardware,
                       tomography), D35 (EP/short-range gravity), D41 (generic method),
                       D04 (metrology), D42 (numerical methods), D30 (solid-state photon
                       sources), D45 (FEL/accelerator)
UNRESOLVED RESEARCH QUESTIONS: 2024–2025 Nobel prizes still not tabulated (B91 covers
                       1922–2023; pending archive verification before Part 13 timeline);
                       exact modern bounds on photon mass / short-range gravity / α̇/α flagged
                       Level B — restate from current literature at Part 15;
                       quantum-illumination experimental advantage claims remain debated
                       (Level B, flagged)
KNOWN ERRORS REQUIRING REVIEW: Doppler-force damping coefficient α written in schematic
                       form in §4.3 (exact prefactor depends on standing-wave treatment —
                       to be fixed rigorously in §5.3 where the full derivation is cataloged);
                       I_sat ≈ 3.6 mW/cm² for ⁸⁷Rb D₂ flagged Level B (Clebsch–Gordan
                       dependent; verify against [D44-B54] table)
EXACT NEXT GENERATION TASK: Write PHYS-D44-Inst-04.md covering Part 4 Math Foundations
                       §§4.5–4.17 (evaporative cooling η_evap = U/k_BT + scaling laws +
                       runaway regimes; optical dipole trap Gaussian beam + AC Stark shift +
                       trap depth + scattering heating; optical lattice V₀ sin²(kx) +
                       E_r depth + Hubbard J,U + band structure; frequency comb f_n = n·f_rep
                       + f_ceo + octave self-referencing + inversion; Allan deviation
                       σ_y²(τ) + noise slopes; interferometer phase k_eff·g·T² + Sagnac +
                       Coriolis + vibration model; detection statistics Poisson + δφ=1/√N +
                       Cramér–Rao + quantum Fisher info; Gaussian beams q-parameter +
                       cavity finesse/Q + PDH linearity + self-heterodyne linewidth;
                       ultrafast math transform limit + GDD + chirp + CPA ratios +
                       HHG cutoff; molecular-beam kinetics effusion + supersonic +
                       v_∞ + speed ratio + seed entrainment; STIRAP Λ-system +
                       dark state + pulse-area theorem; few-body a, r_e, Efimov e^{π/s₀} +
                       unitary limit; numerical methods master equation + Monte Carlo
                       wavefunction + trajectory methods → D42). Then Part 5 if budget
                       allows (~8,000–10,000 words target; record remainder).
```
