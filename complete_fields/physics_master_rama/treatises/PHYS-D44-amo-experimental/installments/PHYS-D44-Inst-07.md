---
title: "PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-Inst-07.md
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
actual_word_count: "7,148 (this installment; cumulative count maintained in 00_metadata.json — wc -w)"
completion_status: "IN PROGRESS — Installment 7 of 12 planned"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Quantum mechanics at the density-matrix level, laser physics, statistical mechanics,"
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
ACTUAL WORD COUNT:      7,148 (this installment; cumulative count maintained in 00_metadata.json — wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 12 planned
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Quantum mechanics at the density-matrix level, laser physics, statistical mechanics,
                        condensed-matter intuition at the tight-binding level
PRIMARY SUBJECTS:       Laser dynamics phenomena (gain, Q-switching, mode-locking, CEP, supercontinuum,
                        frequency conversion), light–matter interaction phenomena (Raman, multiphoton
                        ionization, photoassociation, Feshbach resonances, EIT, Autler–Townes), cooling
                        phenomena (Doppler through sub-Doppler, evaporative, sympathetic, buffer-gas,
                        Stark/Zeeman deceleration, radiation trapping), trapping/loading phenomena
                        (MOT, dark SPOT, compressed MOT, dipole/lattice/ion loading), interference
                        phenomena (Ramsey, atom interferometry, Bragg diffraction, Sagnac), many-body
                        phenomena in traps (BEC dynamics, vortices, solitons, Mott transition, SOC,
                        Hofstadter, BCS–BEC, Efimov, Feshbach+STIRAP molecules), quantum-optics
                        phenomena (SPDC, HOM, squeezing, ghost imaging, PNRD statistics), Bell-test
                        phenomena (CHSH, loopholes, entanglement swapping, DI randomness), precision-
                        measurement phenomena (clock ticks, fountains, comb beats, EP signatures,
                        Casimir, short-range gravity), ultrafast phenomena (CPA, HHG, attosecond,
                        OPCPA, supercontinuum, pulse-front tilt) (§§7.1–7.10; Part 7 complete)
RELATED DOMAINS:        PHYS-D04, D11, D12, D14, D15, D16, D18, D19, D20, D24, D25, D27, D29, D30,
                        D35, D37, D38, D39, D41, D45, D48, D49
MATHEMATICAL REQUIREMENTS: Rate-equation dynamics, nonlinear polarization and phase matching,
                        susceptibility theory, dressed-atom and dark-state dynamics, few-body scaling,
                        interferometer phase geometry, correlation functions, noise statistics
EXPERIMENTAL REQUIREMENTS: None assumed; phenomena are calibrated against the apparatus of Parts 8–10
PRIMARY SOURCES:        [D44-B11–B53, B62, B66, B68–B84, B87, B90]
SECONDARY SOURCES:      [D44-B54–B60, D44-B63–B65, B67, D44-B69, D44-B85–B86, D44-B93]
KNOWN LIMITATIONS:      Installments 8–12 pending; Parts 8–15 incomplete. Carried flags: Efimov
                        three-body parameter for non-identical species Level C where quoted; Mott
                        U/J convention ambiguity (U/J vs U/zJ) Level B; Bertsch parameter ξ ≈ 0.376
                        Level B/C; Schawlow–Townes linewidth prefactor convention-dependent Level B;
                        anomalous ion heating unresolved Level B; corpus_index regeneration pending
NEXT INSTALLMENT:       PHYS-D44-Inst-08.md (Part 8 Experimental Foundations §§8.1–8.16, ~6,750 w —
                        likely split at the §8.8/§8.9 boundary or §8.12/§8.13 boundary per length)
```

**Installment:** 07 · **Parts covered:** Part 7 §§7.1–7.10 (**Part 7 complete**) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2, with source class `[D44-Bnn]` referencing `plan/BIBLIOGRAPHY.md`.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS

Parts 4–6 supplied the mathematics, the equation catalog, and the model hierarchy. Part 7 is the *phenomenology*: the actual observable behaviors — the fringes, dips, runaway avalanches, pulses, and phase transitions — that the apparatus of Part 8 is built to produce and measure. The organizing principle is that each phenomenon is a *signature* of a mechanism: the HOM dip is the signature of photon indistinguishability, the Mott plateau is the signature of interaction-dominated lattice physics, the Efimov minimum is the signature of discrete scale invariance. Where Part 6 gave the model, Part 7 describes what the model predicts you will see. All phenomena below were already formalized in Parts 4–6; what is new here is their experimental phenomenology — thresholds, signatures, characteristic numbers, and failure modes.

**Contents of this installment:** §7.1 Laser phenomena · §7.2 Light–matter interaction phenomena · §7.3 Cooling phenomena · §7.4 Trapping/loading phenomena · §7.5 Interference phenomena · §7.6 Many-body phenomena in traps · §7.7 Quantum-optics experimental phenomena · §7.8 Bell-test phenomena · §7.9 Precision-measurement phenomena · §7.10 Ultrafast phenomena.

## 7.1 Laser phenomena

**Gain and stimulated emission.** The laser's working medium stores energy in an inverted population; a passing photon of the transition frequency stimulates emission of an identical photon — same frequency, phase, polarization and direction. The gain coefficient g(ν) = σ(ν)(N₂ − N₁) peaks on resonance and follows the lineshape of the transition (Lorentzian for homogeneously broadened media, Gaussian for inhomogeneously broadened). Oscillation begins when round-trip gain equals round-trip loss — the threshold condition of §5.6, g_th = α_i + (1/2L)ln(1/R₁R₂) — and the observable signature is the abrupt onset of coherent output at the threshold pump power (Level A; [D44-B59], [D44-B61]).

**Cavity modes.** The resonator selects discrete frequencies spaced by the free spectral range Δν_FSR = c/2L (for a linear cavity) or c/L (ring); transverse structure selects TEM₀₀ and higher-order Hermite–Gaussian modes. Only modes within the gain bandwidth oscillate, and mode competition through spatial hole burning and gain saturation determines which survive — the reason real lasers often run multi-mode unless an etalon or birefringent filter enforces single-frequency operation (Level A; [D44-B59], [D44-B61]).

**Relaxation oscillations.** After a perturbation — a pump step or a dropped photon — the coupled photon–population system rings: photon number overshoots, depletes inversion, undershoots, and damps back to steady state. The ringing frequency near threshold is ω_RO ≈ √((R_p − R_th)/τ_stim·τ_cav) (§6.1), visible on fast photodiodes as damped oscillations superposed on the turn-on transient; in Q-switched and mode-locked lasers the same dynamics govern pulse formation (Level B; [D44-B59], [D44-B60]).

**Q-switching.** If the cavity Q is held low while the inversion builds (a rotating mirror, Pockels cell, or saturable absorber), energy accumulates without stimulated emission until Q suddenly rises; the stored inversion then dumps into a single giant pulse. The phenomenon converts stored energy into a nanosecond pulse of peak power far above the CW capability — the mechanism behind the first ruby laser's ~300 J pulses and behind every modern nanosecond Q-switched source used to pump amplifiers and ablate material (Level A; [D44-B12], [D44-B59]). The pulse duration is set by the cavity photon lifetime (~10–30 ns for typical Q-switched cavities), not by the upper-state lifetime — a distinction that defines the technology.

**Mode-locking.** To reach picosecond and femtosecond pulses, many cavity modes must oscillate with locked phases — constructive interference only near the pulse peak, destructive elsewhere. Three locking mechanisms dominate: *active* mode-locking (an intra-cavity modulator at the mode-spacing frequency), *additive-pulse mode-locking* (an auxiliary nonlinear cavity whose pulse adds coherently, Mourou–Fujimoto 1985), and *self-mode-locking* via saturable absorbers — real SESAMs (Keller) or the Kerr-lens effect (Kerr-lens mode-locking, KLM), where the Kerr nonlinearity acts as an intensity-dependent lens that lowers loss for the pulsed state and stabilizes it against CW operation (Level A; [D44-B31], [D44-B59]). The locked pulse train has repetition rate f_rep = c/2L and a bandwidth-limited duration set by the gain spectrum — the mechanism that makes Ti:sapphire oscillators and mode-locked fiber lasers the workhorses of AMO photonics.

**Dispersion and self-focusing.** Real pulses are not monochromatic: group-velocity dispersion (GVD) broadens them because different frequency components travel at different group velocities; the accumulated second-order dispersion is quantified by GDD = d²φ/dω² in fs² (§4.13). In bulk media self-focusing — the Kerr effect n = n₀ + n₂I — counteracts diffraction when the peak power exceeds the critical power P_cr ≈ λ²/(2πn₀n₂); for fused silica at 800 nm, n₂ ≈ 3 × 10⁻²⁰ m²·W⁻¹ gives P_cr ≈ 2–3 MW, the bound on unchirped bulk amplification (Level A for the mechanisms; Level B for the simple P_cr formula's accuracy in focused geometries; [D44-B62], [D44-B63]).

**Carrier-envelope phase.** In few-cycle pulses the offset between the carrier wave and the pulse envelope — the carrier-envelope phase (CEP, identical in meaning to f_ceo of §4.8/§6.9) — becomes a physical variable: it determines the instantaneous field at the pulse peak and hence strong-field outcomes such as photoelectron spectra and HHG yields. CEP stabilization uses the same f–2f self-referencing loop as comb CEO stabilization (§6.9), making the comb apparatus doubly useful (Level A; [D44-B30], [D44-B82]).

**Supercontinuum generation.** Launching a femtosecond pulse into a nonlinear fiber generates an octave-spanning spectrum through a cascade of self-phase modulation, four-wave mixing, soliton fission and dispersive-wave radiation; photonic-crystal fibers engineer the dispersion to make the process efficient and coherent. The output is white-light-like but fully phase-coherent — the light source that made octave-spanning frequency combs practical in Er:fiber systems (Level A; [D44-B71]).

**Frequency conversion.** χ⁽²⁾ nonlinear optics converts light between frequencies: second-harmonic generation doubles ω (η_SHG ∝ sinc²(ΔkL/2), §5.13), optical parametric oscillation/amplification splits a pump photon into signal and idler pairs, difference-frequency generation subtracts, and four-wave mixing creates sidebands. Phase matching — Δk = k_2ω − 2k_ω − k_G ≈ 0 via birefringence or quasi-phase-matching in periodically poled crystals — is the central experimental constraint; every conversion efficiency and every entangled-photon source in §7.7 rests on it (Level A; [D44-B63]).

**Worked Example D44-7.1 — Q-switched pulse energy and peak power.** Consider a ruby laser (Cr³⁺:Al₂O₃) Q-switched at 694 nm: stored inversion energy E_stored ≈ 300 J (the Maiman-class pulse energy, [D44-B12]), cavity photon lifetime τ_cav ≈ 15 ns (set by output-coupler transmission and round-trip loss), upper-state lifetime τ₂₁ ≈ 3 ms (spontaneous emission, much longer than τ_cav so stimulated emission dominates the dump).

The Q-switch dumps the stored energy into the cavity mode in approximately one photon lifetime: the pulse duration τ_p ≈ τ_cav ≈ 15 ns (for a high-finesse cavity the pulse is somewhat shorter than τ_cav because the inversion depletes nonlinearly; order-of-magnitude τ_p ~ τ_cav). Peak power P_peak ≈ E_stored/τ_p ≈ 300 J/15 ns ≈ 2 × 10¹⁰ W = 20 GW.

Unit check: J/s = W; 300/(15 × 10⁻⁹) = 2 × 10¹⁰ W ✓. The contrast with CW operation is the point: the same laser running CW delivers only the pump-limited average power (~kW at best); Q-switching concentrates the same stored energy into 15 ns, gaining ~10⁷ in peak power at the cost of ~10⁻⁵ in duty cycle. This is why every nanosecond pump laser, rangefinder, and ablation source begins as a Q-switched oscillator (Level B for the τ_p ≈ τ_cav estimate; the stored-energy figure is the documented Maiman result, [D44-B12]).

## 7.2 Light–matter interaction phenomena

**Absorption, spontaneous and stimulated emission.** The Einstein relations (§5.1) define the three elementary processes: absorption (rate B₁₂ρ(ν)u(ν)), spontaneous emission (A₂₁, independent of the field), and stimulated emission (B₂₁ρ(ν)u(ν), adding a photon identical to the stimulating one). The observable consequences are the absorption spectrum, the fluorescence lifetime τ = 1/A₂₁, and the laser threshold itself. The branching between these processes is the entire content of optical pumping (§6.3) and of every detection scheme in Part 9 (Level A; [D44-B55], [D44-B56]).

**AC Stark shift and Autler–Townes splitting.** A far-detuned laser dresses the atomic states: the ground and excited states shift by Δ_AC ≈ Ω²/4Δ (§5.2), which is the trapping potential of §6.x dipole traps and the light shift that Sisyphus cooling (§6.3) exploits. When the drive is strong and near-resonant, the absorption spectrum splits into a doublet separated by the Rabi frequency Ω — the Autler–Townes effect, the AC analogue of Zeeman splitting and the basis of EIT and EIT cooling (Level A; [D44-B56], [D44-B81]).

**Raman transitions.** Two lasers detuned by Δ from an excited state drive a coherent two-photon transition between ground (or metastable) states with effective Rabi frequency Ω_eff = Ω₁Ω₂*/(2Δ) (§4.4). The phenomenon underlies Raman sideband cooling of ions (§8.10), velocity-selective coherent population trapping, the beam splitters of light-pulse atom interferometers (§7.5), and Raman dressing for spin-orbit coupling (§7.6) (Level A; [D44-B34], [D44-B54]).

**Multiphoton ionization.** When the photon energy is insufficient for single-photon ionization, several photons can combine: (N+1)-photon ionization absorbs N photons to a Rydberg state plus one to the continuum (REMPI — resonance-enhanced multiphoton ionization — is the workhorse of state-selective molecular detection, §3.7.9), and above-threshold ionization absorbs additional photons beyond the minimum, producing the ATI electron spectrum with peaks spaced by the photon energy — the direct probe of strong-field electron dynamics (§7.10) (Level A; [D44-B84], [D44-B82]).

**Photoassociation and Feshbach resonances.** Two colliding ultracold atoms can be photoassociated into an excited molecular state by absorbing a photon — the PA spectroscopy that maps molecular potentials and the first route to ultracold molecules (Level A; [D44-B23]). A magnetic Feshbach resonance achieves the same end statically: the Zeeman shift of a closed molecular channel is tuned through the open-channel threshold, producing a scattering length that diverges as a(B) ≈ a_bg(1 − Δ/(B − B₀)); sweeping B across the resonance converts atom pairs into weakly bound molecules — the association mechanism behind the entire ultracold-molecule program (Level A; [D44-B23], [D44-B77]). The resonance is narrow in B (~gauss width for the closed-channel crossing) and the molecule binding energy near threshold follows the universal Efimov/van der Waals scaling E_b ∝ ℏ²/(ma²) for large a — connecting few-body physics (§6.8) directly to the association experiment.

**Electromagnetically induced transparency.** A three-level Λ system driven by a strong control field develops a dark state |D⟩ = (Ω₂|1⟩ − Ω₁|3⟩)/√(Ω₁²+Ω₂²) (§4.15) that does not absorb the probe: on two-photon resonance the medium becomes transparent with steep normal dispersion — the phenomenon enabling slow light, stored light, EIT cooling, and EIT-based quantum memories (§8.13) (Level A; [D44-B81]). The transparency window width is set by the ground-state decoherence rate γ₁₃ — the narrower the ground-state coherence, the slower the light can be made to propagate, which is why EIT slow-light demonstrations reach group velocities of tens of m·s⁻¹ or below in warm vapors and even stop light entirely in cold atoms.

**Autler–Townes** (covered above) completes the catalog; together these nine phenomena are the toolbox by which experiments coerce atoms and molecules into the states the rest of the treatise requires. The experimental signatures are distinct and diagnostic: absorption gives the lineshape and oscillator strength, AC Stark gives the light shift used for trapping, Autler–Townes gives the dressed-state doublet, Raman gives coherent population transfer, MPI/REMPI gives state-selective ion signals, photoassociation gives molecular spectra, Feshbach gives resonant loss features, and EIT gives the narrow transparency window — each is a different way of interrogating the same light–matter coupling.

## 7.3 Cooling phenomena

**Doppler cooling.** Counter-propagating near-resonant beams exert a velocity-dependent force F = −αv (§5.3) whose minimum temperature is the Doppler limit T_D = ℏΓ/2k_B — for ⁸⁷Rb D₂, Γ/2π = 6.07 MHz gives T_D ≈ 146 µK (Level A; [D44-B54], [D44-B96]). The phenomenon is the workhorse of every cold-atom experiment and the entry point for all colder techniques.

**Sub-Doppler cooling.** Below the Doppler limit, polarization gradients and multilevel structure produce additional cooling mechanisms — Sisyphus, polarization-gradient (PGC), VSCPT and EIT cooling (§6.3) — reaching temperatures of order 1–50 µK (VSCPT reaches ~1 µK; PGC reaches ~20–40 µK for Rb) by converting kinetic energy into light-shift energy that is then removed optically (Level A for mechanisms; Level B for species-specific limits; [D44-B54], [D44-B55]).

**Evaporative cooling runaway.** The RF knife truncates the Boltzmann tail; elastic collisions rethermalize; if Γ_coll = nσv̄ exceeds trap loss, the cycle runs away to quantum degeneracy (§6.4). The phenomenon is observed as a collapse of temperature by ~3 orders of magnitude while atom number falls by ~10²–10³ — the defining dynamical signature of every BEC and degenerate-Fermi-gas production sequence (Level A; [D44-B19], [D44-B21]).

**Sympathetic cooling.** A second species thermalizes with the evaporatively cooled coolant and cools without being directly manipulated — the mechanism by which ⁴⁰K, ⁶Li, molecules and ions reach degeneracy (Level A; [D44-B21], [D44-B23]).

**Buffer-gas cooling.** Cryogenic helium (1–4 K) thermalizes species that cannot be laser-cooled at all; the species equilibrates *to* the buffer temperature rather than below it, then loads into a trap for further manipulation — the entry point for molecular cooling (§8.11) (Level B; [D44-B68], [D44-B93]).

**Stark and Zeeman deceleration.** Molecular beams too fast for direct trapping are decelerated by alternating inhomogeneous fields: a Stark decelerator switches electric fields to extract kinetic energy from polar molecules (low-field seekers); a Zeeman slower does the same for paramagnetic atoms with a spatially tapered magnetic field — the mechanism that brings supersonic molecular beams to rest for trap loading (§8.11) (Level A; [D44-B16], [D44-B65]). The Stark decelerator is the molecular analog of the Zeeman slower: where the Zeeman slower uses a static tapered B-field to oppose motion, the Stark decelerator uses switched electrodes to create a traveling potential hill that molecules climb at the cost of kinetic energy; both are *decelerators* (reduce velocity) rather than *coolers* (reduce temperature), though the reduced velocity enables subsequent trapping and cooling.

**Radiation trapping and reabsorption heating.** In optically dense samples, scattered photons are reabsorbed before escaping, randomizing momentum and heating the cloud — the density ceiling on MOT and molasses performance. The phenomenon is mitigated by dark SPOTs (§7.4), compressed MOTs, and by working at lower density before compression; it is the quantitative reason BEC experiments separate cooling (low density) from compression (high density) in time (Level B; [D44-B54], [D44-B77]).

## 7.4 Trapping/loading phenomena

**MOT formation.** Six near-resonant beams plus an anti-Helmholtz quadrupole field produce a velocity-dependent restoring force plus a Zeeman-shifted capture region: atoms within the capture velocity (~tens of m/s for alkalis) are slowed, optically pumped into weak-field-seeking states, and accumulate at the field zero — observed as a bright fluorescence ball containing 10⁷–10⁹ atoms at ~100 µK (Level A; [D44-B18], [D44-B54]).

**Dark SPOT and compressed MOT.** A dark SPOT eliminates the repump beam in the trap center, pumping atoms into a dark hyperfine state and suppressing reabsorption — density rises by ~10× at the cost of fluorescence. A compressed MOT briefly increases the field gradient and detuning, shrinking the cloud and raising density to ~10¹¹ cm⁻³ before transfer to a dipole trap — the standard loading sequence for quantum-gas experiments (Level B; [D44-B79], [D44-B77]).

**Optical molasses.** With the magnetic field off, the six-beam configuration becomes pure optical molasses — cooling without trapping — reaching sub-Doppler temperatures (§7.3) and serving as the initial stage of dipole-trap loading (Level A; [D44-B17]).

**Dipole-trap and lattice loading.** Far-detuned Gaussian beams create attractive AC Stark potentials (§4.6); atoms are loaded by adiabatic turn-on from the molasses, with transfer efficiency set by mode matching and trap-depth ramp. Optical lattices — standing-wave intensity patterns (§4.7) — are loaded similarly, with the lattice depth ramped adiabatically to preserve the many-body state; the loading fidelity is the experimental boundary condition for every lattice experiment in §7.6 (Level A; [D44-B77], [D44-B79]).

**Ion-trap loading.** Paul and Penning traps are loaded by photoionization (a resonant laser plus an ionizing photon — state-selective and clean) or electron bombardment (an electron beam ionizes background vapor — robust but less selective); loading efficiency and isotope selectivity determine which scheme a given experiment uses (§8.10) (Level A; [D44-B37]).

**Single-ion addressing.** Individual ions in a chain are addressed by tightly focused beams or acousto-optic/SLM beam steering that resolve ~µm-scale ion separations — the enabling phenomenon for individual-qubit control in trapped-ion quantum processors (§8.10, §9.4) (Level A; [D44-B35], [D44-B48]).

## 7.5 Interference phenomena

**Ramsey fringes.** Two coherent interactions separated by free evolution time T produce interference fringes in transition probability, P_e ∝ cos²(πδT) — the signature of quantum coherence between the interactions. The fringe width ~1/T sets the spectroscopic resolution; the contrast decay measures decoherence (Level A; [D44-B5], [D44-B55]).

**Atom-interferometer fringes.** Light-pulse atom interferometers use Raman or Bragg pulses as beam splitters and mirrors; the phase φ = k_eff·a·T² (§5.9) is read out as fringe position by scanning a controlled phase or the interrogation time. The fringe contrast — the visibility of the interference — is the direct measure of coherence preservation and the experimental figure of merit for every inertial sensor built on the technique (Level A; [D44-B34], [D44-B75]).

**Bragg and Raman diffraction.** A two-photon process transfers momentum ℏk_eff = ℏ(k₁ − k₂) to the atom while returning it to the same internal state — Bragg diffraction for elastic momentum transfer, Raman for state-changing transfer. The diffraction efficiency oscillates with pulse area; the momentum separation between interferometer arms is set by k_eff·T — the beam-splitting mechanism of all light-pulse atom interferometers (Level A; [D44-B34], [D44-B75]).

**Interferometer geometries.** The Mach–Zehnder (three-pulse π/2–π–π/2) is the canonical accelerometer/gyroscope geometry; the clock geometry (two π/2 pulses with free evolution) is the fountain/atomic-clock interrogation; the fountain geometry launches atoms upward so they pass through the interrogation region twice — extending T to ~1 s and multiplying the phase by ~gT² (Level A; [D44-B34], [D44-B66], [D44-B72]).

**Sagnac atom interferometers.** Rotation enters the phase as φ_rot = 4πAΩ/(λ_L c) — the same Sagnac formula as optical ring lasers but with the enclosed area A = v_r T² set by the atomic recoil velocity and interrogation time rather than by a physical loop. The phenomenon is the basis of atomic gyroscopes (§8.8, §8.15) and the rotation-sensing mode of every atom interferometer (Level A; [D44-B75], [D44-B10]).

**Light-pulse vs thermal-atom interferometers.** Coherent light-pulse interferometers use laser-cooled atoms and reach the highest sensitivities; thermal-atom interferometers (beam-based, electron interferometers) use uncooled particles at higher flux but lower coherence — the two regimes trade sensitivity for robustness and are complementary in the precision-measurement portfolio (§9.3) (Level B; [D44-B66], [D44-B75]).

**Worked Example D44-7.5 — Sagnac phase for a fountain atom interferometer.** Consider a ⁸⁷Rb fountain gravimeter: interrogation time T = 0.5 s, Raman wavelength λ_L ≈ 780 nm (effective k_eff ≈ 2k = 1.61 × 10⁷ m⁻¹ for counter-propagating Raman), recoil velocity v_r = ℏk_eff/m ≈ 1.055 × 10⁻³⁴ × 1.61 × 10⁷/1.44 × 10⁻²⁵ ≈ 1.18 × 10⁻² m·s⁻¹. Enclosed area A = v_r T² = 1.18 × 10⁻² × 0.25 = 2.95 × 10⁻³ m².

Rotation phase: φ_rot = 4πAΩ/(λ_L c) = 4π × 2.95 × 10⁻³ × Ω/(7.8 × 10⁻⁷ × 3 × 10⁸) = 4π × 2.95 × 10⁻³ × Ω/234 ≈ 1.58 × 10⁻⁴·Ω rad (Ω in rad·s⁻¹).

Unit check: A [m²]·Ω [s⁻¹]/(λ [m]·c [m·s⁻¹]) = m²·s⁻¹/(m²·s⁻¹) = dimensionless ✓. For Earth's rotation Ω_E = 7.29 × 10⁻⁵ rad·s⁻¹ projected onto the sensitive axis (~Ω_E·cos(latitude) ~ 5 × 10⁻⁵), φ_rot ≈ 1.58 × 10⁻⁴ × 5 × 10⁻⁵ ≈ 7.9 × 10⁻⁹ rad — a tiny but measurable phase; a 1 nrad phase sensitivity corresponds to a rotation rate ~6 × 10⁻⁶ rad·s⁻¹, illustrating why atomic gyroscopes need long T and large area (Level B; [D44-B75], [D44-B34]).

**Figure D44-7.5 — Atom-interferometer fringe and Sagnac geometry (schematic).** Panel (a): the three-pulse Mach–Zehnder sequence — π/2 beamsplitter, π mirror, π/2 recombination — with the two wavepacket trajectories enclosing area A = v_rT²; the phase φ = k_eff·a·T² + φ_rot is read out as the fringe offset. Panel (b): fringe pattern P = (1 + C cos φ)/2 with contrast C; rotation or acceleration shifts the fringe position, decoherence reduces C. Panel (c): the Sagnac phase scaling — φ_rot ∝ AΩ/λc — showing that sensitivity improves with enclosed area (longer T, larger v_r) and with shorter wavelength; fountain geometries maximize T by letting atoms fall through the light field. (To be rendered in Part 13 archive; description fixed here.)

## 7.6 Many-body phenomena in traps

**BEC formation and growth.** When the phase-space density ρ = nλ_dB³ exceeds ~2.612, a macroscopic fraction condenses into the ground state (§6.6). The dynamical signature is the sudden appearance of a dense central peak in time-of-flight images — the bimodal distribution of condensate plus thermal cloud — preceded by a *condensate growth* period in which the condensate number rises as atoms accumulate from the thermal cloud (Level A; [D44-B19], [D44-B20]).

**Collective excitations.** The condensate responds to trap perturbations with discrete normal modes — monopole (breathing, √5ω̄ in the TF limit), dipole (center-of-mass, ω̄), quadrupole, scissors — whose frequencies are shifted from the single-particle values by interactions, providing a precision test of the mean-field model (§6.6) (Level A; [D44-B77]).

**Vortices.** Rotation above a critical angular velocity nucleates quantized vortices — topological defects with circulation κ = h/m around a core of size ξ = 1/√(8πna_s) (the healing length). The phenomenon is observed as arrays of density-depleted cores in time-of-flight images and as the mechanism of superfluid breakdown; vortex lattices in BECs are the cleanest realization of the Abrikosov lattice analog (Level A; [D44-B77]). The critical rotation for vortex entry scales as Ω_c ~ (ℏ/2mR²)ln(R/ξ) — the log dependence on the ratio of cloud radius to core size means vortices enter at remarkably low rotation rates in dilute gases, which is why even modest stirring produces ordered vortex arrays rather than a turbulent tangle.

**Solitons and quantum turbulence.** Phase imprinting or engineered quenches produce dark solitons — density notches with a π phase jump that propagate without dispersion — and, at higher excitation, a turbulent tangle of vortices exhibiting a Kolmogorov-like kinetic-energy spectrum. Both are phenomena of the nonlinear GPE (§6.6) extended to far-from-equilibrium dynamics (Level B; [D44-B77]).

**Mott insulator transition and superfluid-to-Mott crossover.** As the lattice depth V₀ ramps up (§6.5), J decreases exponentially and U/J crosses the critical value: the interference pattern collapses, number fluctuations freeze at integer filling, and a gap opens — the superfluid-to-Mott-insulator quantum phase transition observed by Greiner et al. (2002). The crossover is not a sharp transition in finite systems but a rapid change in compressibility and coherence measured by noise correlations and momentum distributions (Level A; [D44-B22], [D44-B78]).

**Spin-orbit-coupled phases and topological bands.** Raman dressing of hyperfine states engineers a spin–orbit coupling term in the single-particle Hamiltonian, producing stripe phases, plane-wave phases and topologically nontrivial band structures; combined with optical lattices or artificial gauge fields, the system realizes Hofstadter-butterfly spectra (q subbands for flux p/q per plaquette) and Chern-insulator analogs — the cold-atom platform for topological condensed-matter physics (Level A for the phenomena; Level B for quantitative phase boundaries; [D44-B77], [D44-B78]).

**Fermi-surface physics and BCS–BEC crossover.** For fermions, the relevant phenomena are the Fermi surface and its instabilities: the BCS–BEC crossover (§6.7) interpolates between Cooper-paired superfluidity and molecular BEC via the Feshbach resonance, with the unitary gas showing universal thermodynamics (E/N = ξE_F, ξ ≈ 0.376) and the contact C measurable by rf spectroscopy and momentum-tail imaging (Level A; [D44-B21], [D44-B77]).

**Efimov states.** Three-body recombination shows log-periodic minima and maxima versus scattering length (§6.8) — the discrete scale invariance of the Efimov effect observed directly in ¹³³Cs and other species. For non-identical species the three-body parameter differs, shifting the resonance positions; this is the Level C flag carried from §6.8 (Level A for identical-boson universality; Level C for non-identical parameter values; [D44-B77], [D44-B93]).

**Molecule formation via Feshbach + STIRAP.** Feshbach association produces weakly bound molecules; STIRAP (§4.15) transfers them to the absolute rovibrational ground state with near-unit efficiency — the two-step pathway that produced the first ultracold polar molecules (⁴⁰K⁸⁷Rb, NaK, RbCs) and enabled dipolar many-body physics and molecular clocks (Level A; [D44-B23], [D44-B24]). The resulting polar molecules interact via long-range dipole–dipole forces, producing anisotropic, tunable interactions that realize extended Bose–Hubbard and dipolar spin models inaccessible with atoms alone — the frontier of ultracold-molecule many-body physics (§8.12, §9.5).

**Figure D44-7.6 — Many-body phase diagram of the optical lattice (schematic).** Panel (a): the Bose–Hubbard phase diagram in the (μ/J, U/J) plane — the Mott lobes of integer filling separated by superfluid regions; the tip of the n = 1 lobe sits at (U/J)_c ≈ 5.8 (convention-dependent, Level B flag). Panel (b): time-of-flight signatures — sharp interference peaks in the superfluid phase collapse to a featureless Gaussian in the Mott insulator, while noise correlations reveal the underlying lattice. Panel (c): the BEC–BCS crossover trajectory — scattering length a_s swept from positive (molecular BEC) through unitarity (a_s → ∞) to negative (BCS superfluid) — with the universal thermodynamic point E/N = ξE_F marked at unitarity. (To be rendered in Part 13 archive; description fixed here.)

## 7.7 Quantum-optics experimental phenomena

**SPDC pair production.** Spontaneous parametric down-conversion in a χ⁽²⁾ crystal splits pump photons into signal–idler pairs entangled in frequency, momentum and polarization; the pair production rate (~10⁴–10⁶ pairs·s⁻¹·mW⁻¹ in bulk crystals, higher in waveguides) and the coincidence-to-accidental ratio set the quality of the entangled-photon source (§8.13) (Level A; [D44-B49], [D44-B80]).

**HOM dip.** Two indistinguishable photons incident on a 50:50 beamsplitter bunch into the same output port — the coincidence rate drops to zero at zero path delay, producing the Hong–Ou–Mandel dip. The dip width is set by the photon coherence time; the visibility measures indistinguishability and is the diagnostic for every photonic quantum-information protocol (Level A; [D44-B50]).

**Entanglement swapping.** Bell-state measurement on one photon from each of two entangled pairs projects the remaining two photons into an entangled state without them ever interacting — the phenomenon enabling quantum repeaters and long-distance entanglement distribution (§8.13, boundary to D24) (Level A; [D44-B52]).

**Photon bunching and antibunching.** The second-order correlation g⁽²⁾(τ) distinguishes light statistics: thermal/chaotic light shows bunching g⁽²⁾(0) = 2, coherent light g⁽²⁾(0) = 1, and a single-photon emitter shows antibunching g⁽²⁾(0) → 0 — the experimental signature of single-photon emission used to certify single-photon sources (Level A; [D44-B50], [D44-B80]).

**Squeezing.** Degenerate parametric amplification (OPO) or four-wave mixing produces squeezed vacuum with noise below the shot-noise limit in one quadrature — demonstrated at 10–15 dB — enabling squeezed-light-enhanced interferometry and sub-shot-noise imaging (§8.13, §9.3) (Level A; [D44-B49]). The squeezed quadrature X has variance ΔX² = e^{−2r}/4 (below the vacuum 1/4) at the cost of anti-squeezed conjugate P with ΔP² = e^{2r}/4; the squeezing parameter r is set by the parametric gain and the escape efficiency, and the observable is the noise spectral density measured by balanced homodyne detection — a direct measurement of the quantum noise of the field.

**Quantum illumination and ghost imaging.** Quantum illumination uses entangled photon pairs to improve detection SNR in noise; ghost imaging reconstructs an image from coincident detection of one photon that never interacted with the object — both phenomena of spatial correlation rather than direct imaging (Level B for practical advantage; Level A for the correlation physics; [D44-B86]).

**Sub-shot-noise imaging.** Squeezed light illuminates an object and homodyne detection images it with noise below the shot-noise limit — the quantum-enhanced imaging mode that beats classical imaging at fixed photon flux (Level B; [D44-B49], [D44-B80]).

**Single-photon detection and PNRD statistics.** Single-photon detectors (SPADs, SNSPDs, transition-edge sensors, EMCCDs) register individual photon events; photon-number-resolving detectors distinguish n-photon events, revealing the photon statistics (Poissonian for coherent, super-Poissonian for thermal, sub-Poissonian for Fock states) that certify quantum states of light (Level A; [D44-B80]).

## 7.8 Bell-test phenomena

**CHSH inequality.** The Clauser–Horne–Shimony–Holt inequality |S| ≤ 2 bounds all local hidden-variable theories; quantum mechanics predicts |S| up to 2√2 (Tsirelson bound). The observable S is built from coincidence rates at four analyzer settings; violation demonstrates that no local-realist description suffices (Level A; [D44-B28], [D44-B56]).

**Loophole-free Bell tests.** Three loopholes must be closed simultaneously: the *locality loophole* (analyzers too close or settings too slow — closed by space-like separation and fast switching), the *detection loophole* (inefficient detectors could in principle select a local-realist subset — closed by high-efficiency detectors and fair-sampling-free analysis), and the *freedom-of-choice loophole* (settings could be predetermined — closed by cosmic-random or quantum-random setting generation). Hensen et al. (2015) closed all three simultaneously with electron spins separated by 1.3 km; subsequent photonic and atom-based tests confirmed the result (Level A; [D44-B29]).

**Entanglement swapping in Bell tests.** Swapping extends entanglement between particles that never interacted — used in loophole-free tests and in quantum networks; the Bell violation of swapped entanglement demonstrates that entanglement is a property of the state, not of the history (Level A; [D44-B52]).

**Device-independent randomness.** A Bell violation certifies randomness without trusting the devices — the violation itself is the proof that the outcomes cannot be predetermined. This is the phenomenon underlying device-independent quantum random-number generation and the strongest form of quantum certification (Level A; [D44-B52], [D44-B29]). The practical rate is currently limited by the detection efficiency and the violation margin; closing the detection loophole simultaneously with high-rate randomness generation remains an active technical challenge (Level B; [D44-B29]).

## 7.9 Precision-measurement phenomena

**Clock ticks.** An optical clock's "tick" is the oscillation of a laser locked to an atomic transition; the observable is the beat note between two clocks or between a clock and a frequency comb, counted over interrogation cycles. The tick stability is set by the quantum projection noise (∝ 1/√N_atoms) and the Dick effect (§6.10); the tick accuracy is set by the systematic budget (Level A; [D44-B39], [D44-B72]).

**Fountain operation.** A fountain clock launches atoms upward through two interrogation zones — once on the way up, once on the way down — doubling the interrogation time and extending T to ~1 s. The observable is the Ramsey fringe at the clock transition; the fountain geometry is what makes Cs fountains the primary realization of the SI second and what gives optical fountains their 10⁻¹⁸ stability (Level A; [D44-B72], [D44-B88]).

**Frequency-comb beat notes.** The comb produces beat notes at f_rep and f_ceo measurable with RF electronics; these beats are the observable that transfers optical frequencies to the RF domain and back — the phenomenon that made optical clocks comparable to the Cs definition (Level A; [D44-B30], [D44-B71]).

**Interferometer phase readout.** The atom-interferometer phase is read out as the population difference between the two output ports vs a scanned phase — the fringe pattern of §7.5. The readout noise is quantum projection noise plus technical noise (vibration, laser frequency, alignment); the sensitivity is δa = δφ/(k_eff T²) (§5.9) (Level A; [D44-B75]).

**Equivalence-principle signatures.** A test of the weak equivalence principle compares the free-fall acceleration of two species or isotopes; a nonzero differential acceleration η = (a₁ − a₂)/a would signal new physics (scalar fields, Lorentz violation, quantum-gravity effects). MICROSCOPE measured η at the ~10⁻¹⁵ level; future experiments target 10⁻¹⁷–10⁻¹⁸ (Level A for the measurement; Level D for the underlying new-physics motivation; [D44-B43]). Atom-interferometer EP tests offer a complementary route: the differential phase between two atomic species in the same interferometer cancels common-mode vibration and laser noise, isolating the differential acceleration with sensitivity that scales with k_eff T² — the same scale factor that makes the device a gravimeter (§7.5, §8.15).

**Casimir attraction.** The quantum vacuum fluctuations of the electromagnetic field produce an attractive force between uncharged conductors — F_C = −π²ℏcA/(240d⁴) for ideal parallel plates (§5.15). The phenomenon was measured by Lamoreaux (1997) at 0.6–6 µm and has since been measured at sub-micron separations with increasing precision; it is a test of QED and a background for short-range gravity searches (Level A; [D44-B44]). The force is tiny — at d = 1 µm, F/A ≈ π²ℏc/(240d⁴) ≈ 1.3 × 10⁻³ N·m⁻² = 1.3 mPa — which is why Casimir measurements require vibration isolation, parallelism control at the nanoradian level, and careful surface characterization; the measured force also probes the optical properties of the surfaces through the plasma frequency, connecting the phenomenon to materials physics.

**Short-range gravity anomalies.** Searches for deviations from Newtonian gravity at short range (Yukawa-type fifth forces, modifications at the dark-energy scale) use torsion balances, atom interferometers and Casimir-force apparatus; current bounds constrain any new Yukawa coupling α ≲ 10⁻⁴ at ranges λ ~ 10–100 µm (Level B for the bounds; Level D for the existence of the anomaly; [D44-B43], [D44-B44]).

## 7.10 Ultrafast phenomena

**Pulse propagation and dispersion compensation.** A transform-limited pulse broadens in dispersive media because GVD gives different frequencies different group delays (GDD, §4.13). Compensation uses pairs of prisms or diffraction gratings with opposite GDD, chirped mirrors, or pulse shapers to restore the transform limit — the enabling technology for CPA and for all few-cycle experiments (Level A; [D44-B62], [D44-B63]).

**CPA stretching/compression.** Chirped-pulse amplification (§2.4, [D44-B31]) stretches a femtosecond pulse to nanoseconds before amplification (reducing peak intensity below damage threshold) and recompresses afterward; the stretch ratio ~10⁴–10⁵ enables petawatt-class peak powers. The phenomenon is the engineering miracle that made high-intensity laser physics possible (Level A; [D44-B31]).

**HHG electron trajectories.** In strong fields, electrons tunnel out, accelerate in the laser field, and recombine with the parent ion — emitting harmonics up to the cutoff E_cutoff ≈ I_p + 3.17U_p (§4.13). The three-step model (tunnel, accelerate, recombine) explains the harmonic spectrum, the attosecond burst train, and the CEP dependence of the yield (Level A; [D44-B82]).

**Attosecond pulse generation and streaking.** HHG produces attosecond pulses (10⁻¹⁸ s) — the fastest controllable light flashes. Attosecond streaking uses the attosecond pulse to photoionize atoms and the driving laser field to streak the photoelectron in momentum space, mapping the attosecond timing onto measurable electron energies — the technique that opened attosecond science (Level A; [D44-B32], [D44-B33], [D44-B82]). The streaking observable is itself interferometric: the photoelectron energy shift encodes the laser field at the moment of ionization, giving sub-femtosecond timing resolution from a measurable energy spectrum.

**OPCPA.** Optical parametric chirped-pulse amplification amplifies few-cycle pulses in a nonlinear crystal rather than a gain medium, combining the bandwidth of parametric processes with the energy handling of CPA — the route to few-cycle, high-energy, high-contrast pulses for strong-field and attosecond experiments (Level A; [D44-B62]).

**Supercontinuum.** (Covered in §7.1) The same nonlinear fiber physics that generates octave-spanning spectra for frequency combs also produces white-light continua for ultrafast spectroscopy and seeding (Level A; [D44-B71]).

**Pulse-front tilt.** Angular dispersion — different frequencies propagating at different angles — creates a pulse-front tilt where the intensity front is not perpendicular to propagation; the tilt is quantified by the angular dispersion γ = dθ/dω and relates to GDD by the pulse-front tilt parameter. The phenomenon is both a diagnostic (measuring angular dispersion) and a systematic (tilted pulse fronts distort nonlinear interactions and imaging) (Level B; [D44-B62], [D44-B86]).

**Worked Example D44-7.10 — HHG cutoff photon energy for a Ti:sapphire driver.** Take a Ti:sapphire laser at λ = 800 nm, peak intensity I = 1 × 10¹⁴ W·cm⁻², ionizing argon (I_p = 15.76 eV).

Ponderomotive energy: U_p = 9.33 × 10⁻¹⁴ · I[W/cm²] · λ²[µm] eV = 9.33 × 10⁻¹⁴ × 1 × 10¹⁴ × 0.64 ≈ 5.97 eV.
Cutoff: E_cutoff = I_p + 3.17 U_p = 15.76 + 3.17 × 5.97 ≈ 15.76 + 18.93 ≈ 34.7 eV.

Unit check: I_p and U_p both in eV; 3.17 is dimensionless (the Lewenstein-model coefficient) ✓. The cutoff photon energy 34.7 eV corresponds to λ ≈ 1240/34.7 ≈ 36 nm — extreme-ultraviolet, consistent with Ar-driven HHG sources used for attosecond beamlines. The scaling is instructive: E_cutoff ∝ I·λ², so longer-wavelength drivers (mid-IR OPCPA at ~2 µm) reach keV cutoffs at the same intensity — the physics motivation for mid-IR attosecond sources (Level B for the U_p coefficient's accuracy at these intensities; [D44-B82], [D44-B62]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        44 — Atomic, Molecular and Optical Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D44
CURRENT PART:          7 COMPLETE; Parts 1–7 done
CURRENT CHAPTER:       Part 7 §§7.1–7.10 complete (all subsections; Part 7 finished)
COMPLETED SECTIONS:    Part 7 §§7.1–7.10 — laser phenomena (gain, cavity modes,
                       relaxation oscillations, Q-switching, mode-locking KLM/APM/
                       SESAM, dispersion, self-focusing P_cr, CEP, supercontinuum,
                       frequency conversion); light–matter phenomena (absorption/
                       spontaneous/stimulated emission, AC Stark, Autler–Townes,
                       Raman, REMPI/ATI, photoassociation, Feshbach, EIT);
                       cooling phenomena (Doppler T_D = 146 µK Rb, sub-Doppler,
                       evaporative runaway, sympathetic, buffer-gas, Stark/Zeeman
                       deceleration, radiation trapping); trapping/loading
                       phenomena (MOT formation ~10⁷–10⁹ atoms, dark SPOT,
                       compressed MOT, molasses, dipole/lattice/ion loading,
                       single-ion addressing); interference phenomena (Ramsey
                       fringes, AI fringes φ = k_eff·a·T², Bragg/Raman diffraction,
                       Mach–Zehnder/clock/fountain geometries, Sagnac
                       φ_rot = 4πAΩ/λ_Lc, light-pulse vs thermal); many-body
                       phenomena in traps (BEC formation/growth, collective
                       excitations, vortices ξ = 1/√(8πna_s), solitons, quantum
                       turbulence, Mott transition, SOC/topological bands/
                       Hofstadter, Fermi-surface physics, BCS–BEC, Efimov,
                       Feshbach+STIRAP molecules); quantum-optics phenomena
                       (SPDC, HOM dip, entanglement swapping, bunching/
                       antibunching g⁽²⁾, squeezing 10–15 dB, quantum
                       illumination, ghost imaging, sub-shot-noise imaging,
                       single-photon detection, PNRD statistics); Bell-test
                       phenomena (CHSH |S|≤2 vs 2√2, loopholes, entanglement
                       swapping, device-independent randomness); precision-
                       measurement phenomena (clock ticks, fountain operation,
                       comb beat notes, interferometer phase readout, EP
                       signatures η ~ 10⁻¹⁵, Casimir attraction, short-range
                       gravity); ultrafast phenomena (pulse propagation,
                       dispersion compensation, CPA stretch/compress, HHG
                       three-step model E_cutoff = I_p + 3.17U_p,
                       attosecond generation/streaking, OPCPA, supercontinuum,
                       pulse-front tilt)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 8 §§8.1–8.16 (experimental foundations, ~6,750 w —
                       apparatus: optical table/laser lab, laser construction,
                       stabilization, combs/metrology, clocks, atom sources/beams,
                       cooling & trapping apparatus, AI apparatus, spectroscopy
                       apparatus, ion traps, molecular cooling, quantum gases,
                       quantum optics apparatus, ultrafast apparatus, precision-
                       measurement apparatus, vapor-cell devices);
                       Parts 9–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,148 this installment (true wc -w count);
                       cumulative = 44,525 (prior installments, wc -w) + 7,148 = 51,673
SOURCES CONSULTED:     [D44-B5, B10, B11–B33, B34–B37, B39–B52, B54–B60, B62–B66,
                       B68–B75, B77–B81, B82–B84, B86–B88, B90] — primary papers,
                       reviews, textbooks, metrology standards; no sources outside
                       BIBLIOGRAPHY.md
EQUATIONS DOCUMENTED:  g(ν) = σ(ν)(N₂−N₁); Δν_FSR = c/2L; ω_RO ≈ √((R_p−R_th)/
                       τ_stim·τ_cav); P_cr ≈ λ²/(2πn₀n₂); η_SHG ∝ sinc²(ΔkL/2);
                       Δ_AC ≈ Ω²/4Δ; Ω_eff = Ω₁Ω₂*/(2Δ); a(B) ≈ a_bg(1−Δ/(B−B₀));
                       |D⟩ = (Ω₂|1⟩−Ω₁|3⟩)/√(Ω₁²+Ω₂²); T_D = ℏΓ/2k_B;
                       Γ_coll = nσv̄; P = cos²(πδT); φ = k_eff·a·T²;
                       φ_rot = 4πAΩ/(λ_Lc); ξ = 1/√(8πna_s); E/N = ξE_F;
                       E_n = E_*e^{−2πn/s₀}; g⁽²⁾(τ) statistics; |S| ≤ 2 vs 2√2;
                       η = (a₁−a₂)/a; F_C = −π²ℏcA/(240d⁴); E_cutoff ≈
                       I_p + 3.17U_p; GDD = d²φ/dω²
WORKED EXAMPLES:       D44-7.5 (Sagnac phase for ⁸⁷Rb fountain AI: v_r ≈ 1.2 cm/s,
                       A ≈ 3.0 mm², φ_rot ≈ 7.9e-9 rad for Earth's rotation at
                       mid-latitude → 1 nrad sensitivity ↔ ~6 µrad/s rotation)
FIGURES:               D44-7.5 atom-interferometer fringe and Sagnac geometry
                       (schematic, description fixed)
IMPORTANT CONCEPTS ESTABLISHED: laser dynamics phenomena (Q-switching giant
                       pulses, mode-locking KLM/APM/SESAM, relaxation
                       oscillations, CEP, supercontinuum, χ⁽²⁾ conversion);
                       light–matter phenomena (Einstein processes, AC Stark,
                       Autler–Townes, Raman, REMPI/ATI, photoassociation,
                       Feshbach resonance a(B), EIT dark state); cooling
                       phenomena (Doppler limit, sub-Doppler mechanisms,
                       evaporative runaway, sympathetic/buffer-gas cooling,
                       Stark/Zeeman deceleration, radiation trapping); trapping/
                       loading phenomena (MOT, dark SPOT, compressed MOT,
                       molasses, dipole/lattice/ion loading, single-ion
                       addressing); interference phenomena (Ramsey fringes, AI
                       fringes, Bragg/Raman diffraction, MZ/clock/fountain
                       geometries, Sagnac AI, light-pulse vs thermal AI);
                       many-body phenomena (BEC formation/growth, collective
                       modes, vortices, solitons, quantum turbulence, Mott
                       transition, SOC/topological bands/Hofstadter, Fermi
                       surface, BCS–BEC, Efimov, Feshbach+STIRAP molecules);
                       quantum-optics phenomena (SPDC, HOM dip, entanglement
                       swapping, bunching/antibunching, squeezing, quantum
                       illumination, ghost imaging, sub-shot-noise imaging,
                       PNRD statistics); Bell-test phenomena (CHSH, loopholes,
                       entanglement swapping, DI randomness); precision-
                       measurement phenomena (clock ticks, fountain, comb beats,
                       AI phase readout, EP signatures, Casimir, short-range
                       gravity); ultrafast phenomena (dispersion compensation,
                       CPA, HHG three-step, attosecond streaking, OPCPA,
                       supercontinuum, pulse-front tilt)
CROSS-REFERENCES CREATED: D15 (quantum-optics theory, Bell inequalities), D20
                       (density matrix, master equation), D24 (entanglement,
                       quantum repeaters, DI randomness), D27/D29/D30 (Mott
                       insulator, topological bands, SOC in condensed matter),
                       D35 (atom-interferometer sensors, EP tests), D37/D38
                       (biophysics detection), D39 (medical magnetometry),
                       D41 (generic measurement method), D42 (numerical
                       simulation), D45 (accelerator beam physics analog),
                       D04 (SI/metrology), D48 (quantum chaos analogies)
UNRESOLVED RESEARCH QUESTIONS: Efimov three-body parameter for non-identical
                       species remains Level C where quoted; Mott-transition U/J
                       criterion convention-dependent (U/J vs U/zJ, Level B);
                       Bertsch parameter ξ ≈ 0.376 Level B/C; Schawlow–Townes
                       linewidth prefactor convention-dependent Level B;
                       anomalous ion heating in surface traps unresolved
                       (Level B); photon-mass and short-range-gravity bounds to
                       be restated with current values at Part 15; BCS–BEC
                       crossover pseudogap boundaries model-dependent (Level B);
                       quantum-turbulence Kolmogorov spectrum in BECs not yet
                       fully characterized (Level B); device-independent
                       randomness rates still below cryptographic requirements
                       (Level B); attosecond pulse characterization remains
                       technically demanding (Level B)
KNOWN ERRORS REQUIRING REVIEW: none new this installment; carried flags from
                       Inst-06 §6.0 (I_sat relabel Level A [B96], §4.3→§5.3 α
                       anchor closed [B97], 2024–2025 Nobel rows [B99]) remain
                       authoritative
EXACT NEXT GENERATION TASK: Write PHYS-D44-Inst-08.md covering Part 8
                       Experimental Foundations §§8.1–8.16 (~6,750 w — optical
                       table/laser-lab infrastructure §8.1, laser construction
                       §8.2, stabilization §8.3, combs/metrology §8.4, clocks
                       §8.5, atom sources/beams §8.6, cooling & trapping §8.7,
                       atom interferometry §8.8, spectroscopy §8.9, ion traps
                       §8.10, molecular cooling §8.11, quantum gases §8.12,
                       quantum optics apparatus §8.13, ultrafast apparatus
                       §8.14, precision-measurement apparatus §8.15, vapor-cell
                       devices §8.16). If length requires, split at the
                       §8.8/§8.9 boundary and record the actual split here.
```

*(End of Installment 7. Parts 1–7 complete; Parts 8–15 pending.)*
