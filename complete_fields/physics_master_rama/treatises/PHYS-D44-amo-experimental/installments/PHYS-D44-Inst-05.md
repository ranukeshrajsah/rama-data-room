---
title: "PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-Inst-05.md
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
actual_word_count: "7,167 (this installment; cumulative count maintained in 00_metadata.json — wc -w)"
completion_status: "IN PROGRESS — Installment 5 of 12 planned"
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
ACTUAL WORD COUNT:      7,167 (this installment; cumulative count maintained in 00_metadata.json — wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 12 planned
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Upper-division quantum mechanics, electromagnetism, optics, atomic physics,
                        Fourier optics, statistical mechanics at the working-formula level
PRIMARY SUBJECTS:       Photon/atomic-transition equations, two-level atom and optical Bloch equations,
                        Doppler cooling force derivation, sub-Doppler mechanisms, trapping potentials,
                        laser rate equations and Schawlow–Townes linewidth, comb/clock/interferometer
                        equations, ion-trap Mathieu theory, molecular-beam kinetics, ultrafast and
                        nonlinear-conversion equations, detection noise, precision-measurement
                        equations (§§5.1–5.16; Part 5 complete)
RELATED DOMAINS:        PHYS-D04, D11, D12, D14, D15, D16, D18, D19, D20, D24, D25, D27, D29, D30,
                        D35, D37, D38, D39, D41, D45, D48, D49
MATHEMATICAL REQUIREMENTS: Rate-equation algebra, optical Bloch equations, force linearization,
                        cavity electrodynamics, Mathieu stability theory, noise statistics,
                        dimensional analysis of every formula
EXPERIMENTAL REQUIREMENTS: None assumed; the treatise's core subject is experimental apparatus
PRIMARY SOURCES:        [D44-B30–B37, B49–B66, B68–B84, B87–B90, D44-B93]
SECONDARY SOURCES:      [D44-B54–B59, D44-B67, D44-B69–B74, D44-B85, D44-B95]
KNOWN LIMITATIONS:      Installments 6–12 pending; Parts 6–15 incomplete. Carried flags: §5.3 now
                        resolves the §4.3 schematic damping coefficient α (see §5.3); I_sat ≈
                        3.6 mW/cm² for ⁸⁷Rb D₂ remains Level B; delayed-self-heterodyne linewidth
                        method remains Level B (§4.12); 2024–2025 Nobel Prizes still unverified in
                        [D44-B91]
NEXT INSTALLMENT:       PHYS-D44-Inst-06.md (Part 6 Theoretical Frameworks §§6.1–6.13, ~6,750 w —
                        complete Part 6 in one installment if feasible)
```

**Installment:** 05 · **Parts covered:** Part 5 §§5.1–5.16 (§§5.1–5.16 complete; **Part 5 complete**) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2, with source class `[D44-Bnn]` referencing `plan/BIBLIOGRAPHY.md`.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

Part 4 supplied the mathematical machinery — the working formulas a practitioner manipulates. Part 5 is the *catalog*: the equations of AMO experimental physics stated as physical laws and engineering relations, each with its symbols defined, its units checked, its assumptions and validity domain stated, and its limiting cases identified. The catalog is organized from the most microscopic (photon and atomic transition) outward to the most macroscopic (precision-measurement observables). Where Part 4 already derived a result, the derivation is not repeated; what is new here is the equation *as an object of record*: conventional name, standard form, domain of validity, and cross-references. Equations marked "(ref §x.y)" are developed in Part 4 and are included here for completeness of the catalog.

**Contents of this installment:** §5.1 Photon and atomic-transition equations · §5.2 Two-level atom and optical Bloch equations · §5.3 Scattering force and Doppler cooling (rigorous derivation fixing the §4.3 schematic α) · §5.4 Sub-Doppler cooling mechanisms · §5.5 Trapping potentials · §5.6 Laser rate equations and cavity quantities · §5.7 Frequency-comb equations · §5.8 Metrology equations · §5.9 Atom-interferometer equations · §5.10 Ion-trap equations · §5.11 Molecular-beam equations · §5.12 Ultrafast equations · §5.13 Nonlinear-conversion equations · §5.14 Detection equations · §5.15 Precision-measurement equations · §5.16 Equation catalog table.

## 5.1 Photon and atomic-transition equations

The photon energy–frequency relation is exact and defines the bridge between optical and radio-frequency metrology:

E = hν = ℏω = hc/λ,

with h = 6.626 070 15 × 10⁻³⁴ J·s exact by SI definition, ℏ = h/2π, c exact, ν in Hz, λ in m, E in J (Level A; [D44-B55], [D44-B89]). The angular-frequency form ℏω is the natural one in quantum mechanics; the wavelength form hc/λ is the natural one in spectroscopy. The conversion factor hc = 1.986 445 86 × 10⁻²⁵ J·m is among the most-used constants in the discipline.

Atomic transitions are governed by selection rules that are consequences of angular-momentum and parity conservation in the electric-dipole approximation. For an E1 transition between fine-structure levels J → J′ the allowed changes are ΔJ = 0, ±1 (but J = 0 ↛ J′ = 0), Δm_J = 0, ±1, and parity must change; for hyperfine levels the same rules apply with F and m_F in place of J and m_J (Level A; [D44-B55], [D44-B68]). The polarization of the emitted or absorbed photon is fixed by Δm: Δm = 0 gives π-polarized (q = 0) light, Δm = ±1 gives σ± circularly polarized light — the selection rule that makes optical pumping and laser cooling work ([D44-B9], [D44-B54]).

The rates are set by the Einstein coefficients, related by detailed balance:

A₂₁ = (8πhν³/c³) B₂₁,    g₁B₁₂ = g₂B₂₁,

where B₂₁ is defined per unit energy density per unit frequency, g_i are level degeneracies, and stimulated emission adds the factor (1 + n̄) to absorption, giving the Planck radiation law when combined with the Boltzmann population ratio (Level A; [D44-B55], [D44-B57]). In terms of the dipole matrix element d = ⟨2|er|1⟩ (summed over polarizations and m-sublevels, averaged appropriately),

A₂₁ = ω³|d|²/(3πε₀ℏc³),    f₁₂ = (2m_eω/3ℏe²g₁)|⟨1|er|2⟩|²,

with f the absorption oscillator strength — dimensionless, of order unity for strong allowed transitions, and the quantity tabulated in the NIST ASD database (Level A; [D44-B55], [D44-B68]). The oscillator-strength sum rule Σ f = 1 per electron constrains the total absorption strength available to a bound electron.

The natural linewidth follows from the lifetime τ of the excited state:

Γ = 1/τ = Σ_k A_{2k}    (s⁻¹; angular-frequency decay rate Γ_ang = 2π·Γ in Hz units when written as FWHM),

and the two-level saturation intensity — the intensity at which the stimulated rate equals the spontaneous decay rate — is

I_sat = πhcΓ/(3λ³) ≈ 1.6 mW·cm⁻²    for an ideal two-level atom near 780 nm.

For real alkali atoms the effective I_sat differs because the cycling transition is embedded in a Zeeman manifold: for the ⁸⁷Rb D₂ F = 2 → F′ = 3 cycling transition I_sat ≈ 3.6 mW·cm⁻² is the conventionally quoted experimental value — **Level B** as carried from §4.6 pending check against primary references ([D44-B54]); the ideal two-level value underestimates because Clebsch–Gordan weights and the degeneracy of the ground manifold redistribute the coupling. This distinction propagates into every saturation parameter s = I/I_sat used in §§5.2–5.5 and must be stated whenever a formula is applied.

## 5.2 Two-level atom and optical Bloch equations

The minimal model of light–matter interaction is the two-level atom: ground |g⟩, excited |e⟩ separated by ω₀, driven by a field of frequency ω with Rabi frequency

Ω = d·E₀/ℏ = √(s/2)·Γ    (on resonance, low-saturation definition),

where d is the dipole matrix element, E₀ the field amplitude, and s = I/I_sat the saturation parameter (Level A; [D44-B54], [D44-B56]). In the rotating frame and under the rotating-wave approximation (valid when Ω, |Δ| ≪ ω₀ — always true in AMO experiments), the optical Bloch equations for the density matrix are

ρ̇_ee = −Γρ_ee + (iΩ/2)(ρ_ge − ρ_eg),
ρ̇_ge = −(Γ/2 + iΔ)ρ_ge + i(Ω/2)(ρ_ee − ρ_gg),
ρ_gg = 1 − ρ_ee,

with Δ = ω − ω₀ the detuning (Level A; [D44-B56], [D44-B54]). The steady-state excited-state fraction — the quantity every fluorescence detection scheme calibrates against — is

ρ_ee^ss = (s/2) / [1 + s + (2Δ/Γ)²].

This is a Lorentzian in Δ of half-width Γ/2 (in angular-frequency units), power-broadened from Γ to Γ√(1+s) and saturated at ρ_ee → 1/2 for s ≫ 1 on resonance (Level A; [D44-B54], [D44-B56]).

On resonance with no decay during the pulse, the populations undergo Rabi flopping:

P_e(t) = sin²(Ωt/2)   (Δ = 0),    P_e(t) = (Ω²/(Ω² + Δ²))·sin²(½√(Ω²+Δ²)t)   (general).

A π-pulse (Ωt = π) inverts the population; the pulse-area theorem P_e = sin²(θ/2), θ = ∫Ω dt, underlies every coherent-control sequence including STIRAP (§4.15) (Level A; [D44-B56]).

When a second field couples |e⟩ to a third state, or when the drive is strong enough that Ω ≳ Γ, the absorption spectrum splits: the dressed states of the driven atom are separated by the generalized Rabi frequency √(Ω² + Δ²), producing **Autler–Townes splitting** — two absorption peaks separated by Ω on resonance — which is the spectroscopic signature distinguishing strong-field dressing from simple power broadening (Level A; [D44-B54], [D44-B56]). Far off resonance (|Δ| ≫ Ω, Γ), the field shifts the atomic levels without appreciable population transfer: the AC Stark (light) shift is

δ_AC = Ω²/(4Δ)    (two-level, far-detuned limit),

the working formula behind optical dipole traps (§4.6), dipole-force atom traps, and lattice potentials (§4.7). The shift is positive for blue detuning, negative for red, and scales as I/Δ — intensity over detuning — which is why far-detuned traps work: large Δ suppresses both the shift per unit intensity and, more importantly, the scattering rate §5.3 computes (Level B for multi-level generalizations; [D44-B79], [D44-B55]).

**Figure D44-5.1 — Optical Bloch steady state and Autler–Townes splitting (schematic).** Panel (a): excited-state fraction ρ_ee versus detuning Δ/Γ for saturation parameters s = 0.1, 1 and 10 — the Lorentzian power-broadens as Γ√(1+s) and its peak falls as s/(2(1+s)), illustrating why fluorescence signals saturate. Panel (b): absorption spectrum of a weak probe scanned across a transition while a strong coupling field dresses the excited state; at Ω_c ≫ Γ two peaks appear separated by Ω_c (Autler–Townes), versus the single power-broadened peak of an undressed atom. Panel (c): Rabi flopping P_e(t) on resonance for a square pulse — oscillation at Ω with envelope set by decoherence Γ. (To be rendered in Part 13 archive; description fixed here.)

## 5.3 Scattering force and Doppler cooling

**This subsection contains the rigorous derivation that resolves the carried §4.3 flag.** In Part 4 (§4.3, Installment 3) the Doppler-cooling force was stated as F = −αv with a schematic α = −4ℏk²(Δ/Γ)s₀/[1+(2Δ/Γ)²]², the coefficient left unverified. The ambiguity is a *convention factor of two in the saturation parameter*: different references define s₀ = I/I_sat with different I_sat conventions, and the force coefficient differs accordingly. The derivation below fixes the convention explicitly.

Consider two counter-propagating beams of equal intensity I₀, wavevector magnitude k = 2π/λ, detuning Δ = ω_L − ω₀ < 0. An atom moving with velocity v along the +x axis sees the +x-propagating beam Doppler-shifted: its detuning is Δ₊ = Δ − kv, and the −x beam's is Δ₋ = Δ + kv (absorption of a photon with momentum +ℏk from a +v atom loses energy ℏkv). Each beam scatters photons at the rate of §5.2:

R_sc(Δ_i) = (Γ/2)·s₀ / [1 + s₀ + (2Δ_i/Γ)²],    s₀ = 2Ω²/Γ² = I₀/I_sat,

with the **convention fixed here**: I_sat = πhcΓ/(3λ³) is the two-level saturation intensity of §5.1 and s₀ = 2Ω²/Γ² follows from the optical Bloch steady state. The radiation-pressure force is the momentum-transfer rate,

F = ℏk[R_sc(Δ₊) − R_sc(Δ₋)].

For |kv| ≪ Γ (the Doppler-cooling capture range), expand R_sc to first order in v:

dR_sc/dΔ = −4s₀Δ / [Γ(1 + s₀ + (2Δ/Γ)²)²],

F ≈ ℏk·(−2kv)·dR_sc/dΔ = [8ℏk²s₀Δ / (Γ(1+s₀+(2Δ/Γ)²)²)]·v.

Writing F = −αv, the **rigorous damping coefficient** is

α = −8ℏk²(Δ/Γ)·s₀ / [1 + s₀ + (2Δ/Γ)²]²     [kg·s⁻¹],

valid for |kv| ≪ Γ, two-level atom, low-to-moderate saturation (the s₀ inside the denominator keeps the formula exact within the two-level rate model; the linear-in-v expansion is the only approximation). For s₀ ≪ 1 this reduces to α = −8ℏk²(Δ/Γ)s₀/[1+(2Δ/Γ)²]². The §4.3 expression with coefficient 4 is recovered if s₀ is redefined with a doubled I_sat (s₀^Metcalf = s₀/2), which is precisely the convention difference that made §4.3 schematic — **the discrepancy is now documented, not merely flagged** (Level B for the two-level idealization; the coefficient is Level A given the stated convention; [D44-B54], [D44-B55], [D44-B56]). For real multi-level atoms the effective damping is reduced by Clebsch–Gordan branching — atoms optically pumped into weakly coupled m_F states scatter less — which is why real molasses experiments operate several times below the two-level prediction until polarization-gradient cooling (§5.4) takes over (Level B; [D44-B54]).

The friction is maximal at Δ = −Γ/2 (i.e., (2Δ/Γ)² = 1), giving α_max = 2ℏk²s₀/Γ·|2Δ/Γ|... evaluated: at Δ = −Γ/2, D = 1+s₀+1 = 2+s₀, α_max = 8ℏk²s₀(Γ/2)/(Γ(2+s₀)²) = 4ℏk²s₀/(2+s₀)² ≈ ℏk²s₀ for s₀ ≪ 1. The Doppler temperature follows from balancing friction against momentum diffusion D_p (each scattering event adds variance ~(ℏk)², twice per cycle for absorption+emission): T_D = D_p/(αk_B) evaluates, in the low-s two-level limit, to the celebrated result

T_D = ℏΓ/(2k_B),

independent of detuning, intensity and mass — the *Doppler limit* (Level A as a two-level result; Level B for real atoms, where sub-Doppler mechanisms (§5.4) reach well below it). For ⁸⁷Rb D₂, Γ/2π = 6.066 MHz gives T_D ≈ 145 µK; for Na D₂ (Γ/2π = 9.8 MHz) ≈ 240 µK (Level B; values consistent with [D44-B54], [D44-B19], [D44-B20]).

**Worked Example D44-5.3 — Doppler force and capture velocity for ⁸⁷Rb.** λ = 780.2 nm → k = 8.053 × 10⁶ m⁻¹; I₀ = 10 mW·cm⁻² = 100 W·m⁻² per beam; take I_sat = 3.6 mW·cm⁻² (Level B, §5.1) → s₀ = 2.78. Detuning Δ = −Γ/2 = −π·6.066 MHz = −1.906 × 10⁷ s⁻¹. Then D = 1+s₀+(2Δ/Γ)² = 1+2.78+1 = 4.78, D² = 22.8.

α = −8ℏk²(Δ/Γ)s₀/D² = −8(1.0546e-34)(6.485e13)(−1.906e7/3.811e7)(2.78)/22.8
  = 8·1.0546e-34·6.485e13·0.5·2.78/22.8 ≈ 3.3 × 10⁻²¹ kg·s⁻¹.

Unit check: ℏk² has units J·s·m⁻² = kg·s⁻¹; ×(Δ/Γ) dimensionless ×s₀ dimensionless /D² dimensionless → kg·s⁻¹ ✓. This is the friction coefficient: F = −αv, so an atom at v = 1 m·s⁻¹ feels F ≈ 3.3 pN opposing its motion. Capture velocity: the force falls to zero when |kv| ~ Γ, i.e., v_cap ~ Γ/k = 3.811e7/8.053e6 ≈ 4.7 m·s⁻¹ — consistent with Zeeman-slower outputs of tens of m·s⁻¹ being too fast for direct MOT capture, the reason Zeeman slowing (§4-stage work in Part 8) precedes trapping (Level B; [D44-B16], [D44-B54]). Equilibrium temperature: T_D = ℏΓ/(2k_B) = (1.0546e-34·3.811e7)/(2·1.381e-23) ≈ 1.45 × 10⁻⁴ K = 145 µK ✓.

## 5.4 Sub-Doppler cooling mechanisms

Polarization-gradient and coherent-population-trapping mechanisms cool below T_D by making the diffusion and friction depend on internal-state dynamics rather than the two-level scattering formula. The catalog:

- **Sisyphus cooling:** in a polarization gradient, atoms are pumped between light-shifted dressed states; preferential decay from the upper to lower light-shift potential converts kinetic energy into potential energy, which is radiated away as fluorescence — atoms literally "climb down" energy hills. Cooling limit of order the light shift (~tens of µK for alkalis), limited by photon reabsorption heating in dense samples (Level A for mechanism; Level B for temperature figures; [D44-B17], [D44-B54]).
- **Polarization-gradient cooling (lin⊥lin):** counter-propagating beams with orthogonal linear polarizations create a polarization that rotates in space with period λ/2; atoms moving through it experience a position-dependent dressed-state splitting, and optical pumping at the nodes/antinodes produces friction without the Δ < 0 restriction of Doppler cooling. Reaches ~10–40 µK in Rb molasses (Level B; [D44-B17], [D44-B54]).
- **VSCPT — velocity-selective coherent population trapping:** two counter-propagating σ+ and σ− beams couple the atom to a dark superposition |D(p)⟩ that is momentum-selective: only atoms with a narrow range of velocities around p ≈ 0 are dark. Pumping accumulates population in the dark state at v ≈ 0, giving temperatures of order ℏΩ_eff/k_B or lower — the mechanism behind the lowest temperatures in optical molasses (~1–10 µK; Level B; [D44-B54], [D44-B55]).
- **EIT cooling:** in a three-level Λ system, the two-photon resonance is tuned so that the red motional sideband of the trapped atom is resonantly enhanced while the carrier is suppressed — a Fano-like interference (electromagnetically induced transparency, [D44-B81]) that cools to the ground state of the trap. Reaches n̄ < 1 and is the workhorse of ion-trap and optical-tweezer ground-state cooling (Level A; [D44-B81], [D44-B37], [D44-B35]).

The common thread is that all four replace the velocity-independent diffusion of §5.3 with state-dependent potentials or coherences; the friction coefficient α is no longer the two-level expression but an effective value computed from the full multilevel optical Bloch equations including the motion — analytic results exist only in limiting cases, so the catalog entry is mechanistic rather than a single formula (Level B; [D44-B54], [D44-B56]).

## 5.5 Trapping potentials

Trapping potentials are the spatial part of the light–matter interaction. The catalog:

- **Magneto-optical trap (MOT):** six beams (three counter-propagating pairs) with circular polarizations σ+σ− and a quadrupole magnetic field B = b′·ρ. The Zeeman shift makes the local detuning Δ ± μ′b′x/ℏ position-dependent, converting the friction of §5.3 into a restoring force F_MOT ≈ −αv − κ_MOT·x with spring constant κ_MOT = α·(μ′b′/ℏ)·(2/Γ)·(angular factors) — restoring force and damping in one device. Atoms are captured from a slowed beam, compressed, and loaded into the next cooling stage (Level A; [D44-B18], [D44-B54]).
- **Optical dipole trap:** U_dip(r,z) = −(3πc²/2ω₀³)(Γ/Δ)I(r,z) (ref §4.6); conservative, state-insensitive in the far-detuned limit, with trap frequencies from the Gaussian curvature (§4.6 worked example) and heating limited by R_sc (§4.6). Level A/B; [D44-B79], [D44-B54].
- **Magnetic trap:** for an atom in a weak-field-seeking state |F, m_F⟩, the Zeeman energy U = g_F m_F μ_B B(r) is the potential; maximum trap depth U_max ≈ g_F m_F μ_B B_max. Earnshaw's theorem forbids a static field maximum in free space, so magnetic traps use a minimum (Ioffe–Pritchard, QUIC, or time-averaged orbiting potentials) and require spin-polarized (ultracold, collisionally stable) samples — the reason magnetic traps precede optical dipole traps in BEC production (Level A; [D44-B19], [D44-B20], [D44-B77]).
- **Ion-trap pseudopotential:** a Paul trap's RF field creates, after averaging over the RF period, an effective potential

Ψ_pp(r) = e²V_RF²/(4mΩ_RF²)·|∇Φ|²-form     →     Ψ_pp(r) ≈ (e²V_RF²/4mΩ_RF²r₀⁴)·r²   (harmonic, per axis),

where V_RF is the RF amplitude, Ω_RF the drive frequency, r₀ the trap scale and m the ion mass (Level B for geometric factors; [D44-B37], [D44-B25]). Traps are conservative and state-independent (any charge is trapped), which is why ions — charged, laser-cooled species — are the platform of choice for quantum information (§8.10). The Mathieu stability theory behind this is cataloged in §5.10.

The hierarchy of traps maps to the hierarchy of experiments: MOT for capture (∼10⁹ atoms, ∼100 µK), dipole trap for evaporation (∼10⁵–10⁷ atoms, ∼µK), lattice for Hubbard physics, ion trap for single-particle control — each stage trading atom number for phase-space density and control (Level A; [D44-B54], [D44-B77]).

## 5.6 Laser rate equations and cavity quantities

The laser as an oscillator is described by coupled rate equations for the inversion N = N₂ − N₁ and the photon number Φ in the cavity mode:

∂N/∂t = R_p − N/τ₂ − σcΦN/V_mode·(stimulated terms),    ∂Φ/∂t = (cσN/V_mode − cα_i − losses)·Φ + spontaneous,

whose steady-state threshold condition is that round-trip gain equals round-trip loss:

exp(g_th·2L)·R₁R₂·exp(−2α_iL) = 1   →   g_th = α_i + (1/2L)·ln(1/(R₁R₂)),

for a linear cavity of length L, mirror intensity reflectivities R₁, R₂ and distributed loss α_i (Level A; [D44-B59], [D44-B60], [D44-B61]). Above threshold the inversion clamps at N_th and every additional pump quantum becomes an additional output photon — the origin of slope efficiency η_slope = (hν_out/hν_pump)·(coupling fraction)·(quantum defect) (Level B; [D44-B59], [D44-B61]).

The cavity's spectral response is set by its geometry: free spectral range FSR = c/(2L) (linear) or c/L_op (ring); photon lifetime τ_p = 1/(2πΔν_cav) with mode linewidth (FWHM)

Δν_cav = FSR/ℱ,    ℱ = π(R₁R₂)^{1/4}/(1 − √(R₁R₂))    (identical-mirror limit ℱ = π√R/(1−R)),

and cavity Q = ν/Δν_cav = ℱ·ν/FSR (Level A; ref §4.12). The Schawlow–Townes linewidth — the fundamental quantum limit of laser phase noise — is

Δν_ST = (2πhν/ P_out)·(Δν_cav)²·N_sp ≈ πhν(Δν_cav)²/P_out   (order-of-magnitude; convention-dependent prefactors),

where N_sp = N₂/(N₂ − N₁) is the spontaneous-emission factor and P_out the output power (Level B; the formula's prefactor varies by factor ~2 across references — [D44-B59], [D44-B61]). Real lasers exceed Δν_ST by orders of magnitude through technical noise (pump fluctuations, mirror vibrations, index noise), which is why §8.3 stabilization is the central experimental craft (Level A; [D44-B69]).

**Worked Example D44-5.6 — Cavity parameters of a 0.5 m He–Ne-style resonator.** L = 0.5 m → FSR = c/2L = 3.00e8/1.0 = 3.00 × 10⁸ Hz = 300 MHz. Identical mirrors R = 0.99 → ℱ = π·√0.99/(1−0.99) = π·0.995/0.01 ≈ 312.5. Mode linewidth Δν_cav = FSR/ℱ = 3.00e8/312.5 = 9.6 × 10⁵ Hz ≈ 0.96 MHz. Cavity Q at ν = c/λ = 5.64 × 10¹⁴ Hz (He–Ne 632.8 nm): Q = ν/Δν_cav = 5.64e14/9.6e5 ≈ 5.9 × 10⁸. Unit check: FSR [Hz] = c[m/s]/L[m] ✓; Δν_cav = Hz/ℱ dimensionless ✓; Q dimensionless ✓. The photon lifetime τ_p = 1/(2π·9.6e5) ≈ 0.17 µs — a cavity photon makes ~53,000 round trips before decaying, the figure that sets the cavity's frequency-discrimination power in PDH locking (§4.12) and the Schawlow–Townes floor (Level A; [D44-B59], [D44-B69]).

## 5.7 Frequency-comb equations

The comb is fully specified by two radio frequencies and an integer (ref §4.8):

ν_n = n·f_rep + f_ceo,    n ∈ ℤ,

with self-referencing condition for the f–2f beat: the second harmonic of tooth n, at 2ν_n = 2n f_rep + 2f_ceo, overlaps tooth 2n at 2n f_rep + f_ceo, producing a beat at exactly f_ceo — the offset survives once because doubling adds one extra f_ceo (Level A; [D44-B30], [D44-B71]). Absolute frequency reconstruction inverts the comb equation:

ν_opt = n·f_rep + f_ceo + f_beat,

with n fixed by a coarse wavemeter to ±f_rep/2 and the sign of f_beat set by which sideband the beat is measured on; a self-consistency check ν_opt/f_rep ≈ n + (f_ceo + f_beat)/f_rep catches off-by-one errors in n (Level A; worked example §4.5). CEO stabilization feeds the f–2f beat back to an actuator (pump power, AOM, or EOM) with loop bandwidth set by the CEO noise spectrum — typically tens of kHz to MHz — while f_rep is locked either to a cavity or directly to an RF reference counted against a clock (Level A; [D44-B71], [D44-B72]). The equations cataloged here are the *measurement* relations; the comb's noise model — residual phase noise on f_rep and f_ceo, Dick effect in clock comparisons — is treated in §5.8 and Part 6 (§6.9).

## 5.8 Metrology equations

Frequency metrology reduces every comparison to fractional frequency y(t) = [ν(t) − ν₀]/ν₀ and its statistics:

- **Allan deviation:** σ_y²(τ) = ½⟨(ȳ_{k+1} − ȳ_k)²⟩ (ref §4.9); slopes τ^{−1/2} (white FM), τ⁰ (flicker floor), τ^{+1/2} (random walk/drift) diagnose the dominant noise process. Level A; [D44-B72], [D44-B74].
- **Uncertainty budget:** for a measurand x = f(u₁,…,u_N), the combined standard uncertainty is

u_c²(x) = Σ_i (∂f/∂u_i)² u²(u_i) + 2Σ_{i<j} (∂f/∂u_i)(∂f/∂u_j) cov(u_i,u_j),

which reduces to u_c² = Σu_i² when inputs are uncorrelated — the quadrature sum cataloged in every clock systematic budget (Level A; [D44-B88], [D44-B72]).
- **Clock ratio:** the fundamental observable of optical-clock networks is the fractional ratio instability of r_AB = ν_A/ν_B; u_r/r = √[(u_A/ν_A)² + (u_B/ν_B)²] for uncorrelated standards, which is why clock comparisons are reported as ratios — they cancel RF references and expose only differential systematics (Level A; [D44-B39], [D44-B74], [D44-B90]).
- **SI second:** since 20 May 2019 the second is defined by fixing the unperturbed ground-state hyperfine transition of ¹³³Cs: Δν_Cs = 9 192 631 770 Hz exactly — the definition fixes the unit, and all optical frequencies are *measured* against it via combs (Level A; [D44-B88]). **Secondary representations** of the second (¹⁷¹Yb, ⁸⁷Sr, ¹⁹⁹Hg optical lattice transitions, etc.) provide recommended frequency values with stated uncertainties for dissemination before full redefinition (Level A; [D44-B90]).
- **Dead time / Dick effect:** sampling a local oscillator only during interrogation aliases its noise into the measurement; the Dick effect quantifies this degradation and motivates continuous-interrogation and zero-dead-time clock designs (Level B; [D44-B72], [D44-B74]).

The metrological hierarchy — Cs fountain defines the SI second; optical clocks provide secondary representations and fundamental-physics tests (§5.15); combs transfer optical stability to RF and count both against each other — is the experimental backbone of modern timekeeping (Level A; [D44-B72], [D44-B90]).

## 5.9 Atom-interferometer equations

The light-pulse atom interferometer's phase is (ref §4.10):

φ = **k**_eff·**a**·T²,    k_eff = k₁ − k₂ ≈ 2k,

for counter-propagating Raman/Bragg beams, interrogation time T between the three pulses, and acceleration a of the atoms relative to the laser phase fronts. The measured signal is the population fringe P = (1 + C cos φ)/2 with contrast C, so the scale factor is SF = k_eff·T² and the phase uncertainty δφ = 1/(C√N) for N uncorrelated atoms propagates to δa = 1/(C√N·k_eff·T²) (Level A; [D44-B34], [D44-B75], [D44-B66]; worked example §4.6). Extension terms: Coriolis rotation φ_Cor = 2**k**_eff·(**Ω**×**v**)T², Sagnac area phase φ_Sagnac = 4π**Ω**·**A**/(λ_dB c), gravity gradient corrections, and wavefront-aberration and two-photon light-shift systematics that enter the uncertainty budget (Level B; [D44-B75], [D44-B42]). Vibration noise enters as the three-pulse second difference of mirror displacement, δφ_vib = k_eff[δx(t₁) − 2δx(t₂) + δx(t₃)], which is why state-of-the-art instruments combine active isolation, common-mode gradiometry and classical-accelerometer correlation (§4.10; Level A; [D44-B75], [D44-B42]).

## 5.10 Ion-trap equations

A charged particle in a Paul trap obeys, per transverse axis, the Mathieu equation

d²u/dξ² + [a − 2q cos(2ξ)]·u = 0,    ξ = Ω_RF t/2,

with stability parameters a, q set by the DC and RF voltages, ion mass and trap geometry — stable confinement exists only inside the first stability region of the (a, q) diagram (Level A; [D44-B37], [D44-B25]). For q ≪ 1 the motion separates into slow secular oscillation at

ω_sec ≈ (q/2√2)·Ω_RF    (per axis; geometry-dependent factors O(1) absorbed into q),

plus fast micromotion at Ω_RF — the residual RF-driven oscillation that must be nulled ("compensated") for precision spectroscopy and quantum logic (Level A; [D44-B37]). The pseudopotential picture (§5.5) treats the RF field as an effective static potential Ψ_pp ∝ V_RF²/(mΩ_RF²r₀⁴)·r², valid when Ω_RF ≫ ω_sec — always true in practice (Level B; [D44-B37]).

The Lamb–Dicke parameter — the ratio of photon recoil to trap zero-point spread — is

η = k·x₀ = k√(ℏ/(2mω_sec)),    x₀ = √(ℏ/(2mω_sec)),

and the resolved-sideband condition for ground-state cooling is η²(2n̄+1) ≪ 1, i.e., the motional sidebands ω_sec are spectrally resolved from the carrier: ω_sec ≫ Γ (Level A; [D44-B37], [D44-B35]). Heating from fluctuating patch potentials and anomalous heating scaling ~1/d⁴ with electrode distance is the dominant decoherence mechanism in surface traps — an active research topic cataloged in §8.10 and Part 10 (Level B; [D44-B35], [D44-B36]).

**Worked Example D44-5.10 — Secular frequency and Lamb–Dicke parameter for Ca⁺.** ⁴⁰Ca⁺, m = 6.64 × 10⁻²⁶ kg, in a linear Paul trap with Ω_RF/2π = 20 MHz, RF amplitude V_RF = 200 V, r₀ = 500 µm. Estimate q ≈ 2eV_RF/(mΩ_RF²r₀²)·(geometry factor ~1): numerator 2(1.602e-19)(200) = 6.41e-17; denominator (6.64e-26)(1.257e8)²(5e-4)² = (6.64e-26)(1.579e16)(2.5e-7) = 2.62e-16 → q ≈ 0.24. Secular frequency ω_sec ≈ qΩ_RF/(2√2) = 0.24(1.257e8)/2.828 ≈ 1.07 × 10⁷ rad·s⁻¹ → ν_sec ≈ 1.7 MHz (Level B; geometry factors and the a-term shift this by O(10%)). Lamb–Dicke: k = 2π/397 nm = 1.58 × 10⁷ m⁻¹ (Ca⁺ S₁/₂→P₁/₂); x₀ = √(1.0546e-34/(2·6.64e-26·1.07e7)) = √(7.43e-17) ≈ 8.6 × 10⁻⁹ m; η = kx₀ ≈ 0.14. η²(2n̄+1) ≈ 0.02 ≪ 1 for n̄ ~ 10 — comfortably resolved-sideband; Doppler cooling reaches n̄ ~ Γ/(4ω_sec) ≈ 4.6 MHz/(6.8 MHz) ~ O(1), and resolved-sideband cooling (§5.4 EIT/Raman) reaches n̄ < 0.1 — the operating point of trapped-ion quantum logic ([D44-B25], [D44-B35], [D44-B36]; Level B for the specific numbers).

## 5.11 Molecular-beam equations

The effusive source flux through aperture area A at pressure p, temperature T:

Φ = pA/√(2πmk_BT)   [molecules·s⁻¹],

with flux-weighted speed distribution f(v) ∝ v³exp(−mv²/2k_BT) peaked at v_p = √(3k_BT/m) — faster than the mean thermal speed because fast molecules hit the aperture preferentially (Level A; ref §4.14; worked example D44-4.8 gives Φ ≈ 1.9 × 10¹⁹ s⁻¹ for 1 bar Ar through a 100 µm orifice). For a supersonic expansion the terminal speed and longitudinal temperature are

v_∞ = √(2γk_BT_seed/m),    S = v_∞/Δv    (speed ratio),

with γ the carrier's heat-capacity ratio; seeding a heavy species in He or H₂ gives the heavy molecule the carrier's terminal speed — the route to slow molecular beams for Stark deceleration and cold-molecule experiments (Level A; [D44-B64], [D44-B65], [D44-B84]). Beam brightness (flux per unit solid angle per unit velocity interval) and the skimmer transmission factor ~ (d_skimmer/d_source)²·(Mach-disk geometry) set the usable flux at the interaction region — quantities tabulated per apparatus in Part 8 (§8.6).

## 5.12 Ultrafast equations

Pulse duration and spectrum are Fourier conjugates (ref §4.13):

Δν·Δt ≥ K,    K = 0.441 (Gaussian), 0.315 (sech²),

with spectral phase Φ(ω) = Φ₁(ω−ω₀) + ½Φ₂(ω−ω₀)² + (1/6)Φ₃(ω−ω₀)³ + ⋯, where Φ₂ = GDD in s² and the transform limit corresponds to flat phase (Level A; [D44-B62]). Chirped-pulse amplification stretches the pulse by a factor C ~ 10³–10⁵ (to ~100 ps–1 ns) before amplification and recompresses to the transform limit; the peak power after compression is P_peak ≈ E_pulse/Δt, so a 1 J, 30 fs pulse reaches ~33 TW (worked example below). HHG cutoff (three-step model):

E_cut = I_p + 3.17·U_p,    U_p = e²E₀²/(4m_eω²) = 9.33 × 10⁻¹⁴·I[W·cm⁻²]·λ²[µm]  eV,

worked example §4.7 (Ar at 800 nm, 2 × 10¹⁴ W·cm⁻² → cutoff ~34th harmonic); CEP φ_CE = φ_carrier − φ_envelope controls few-cycle waveforms (Level A; [D44-B82], [D44-B62]).

**Worked Example D44-5.12 — CPA peak power.** Ti:sapphire CPA: pulse energy after amplification E = 1.0 J, compressed duration Δt = 30 fs (transform-limited sech², K = 0.315; spectral width Δν = K/Δt = 0.315/30e-15 ≈ 1.05 × 10¹³ Hz ≈ 10.5 THz — consistent with Ti:sapphire's ~100 nm bandwidth at 800 nm: Δν = c·Δλ/λ² = 3e8·1e-7/(6.4e-13) ≈ 4.7e13? Recompute: Δλ = 100 nm = 1e-7 m; Δν = cΔλ/λ² = (3e8·1e-7)/(800e-9)² = 30/6.4e-13 = 4.7e13 Hz. So 30 fs needs ~10 THz — a narrower spectrum (~21 nm equivalent), typical for amplified 30 fs systems that sacrifice bandwidth for energy; flag Level B as a consistency note). Peak power P = E/Δt ≈ 1.0/30e-15 = 3.3 × 10¹³ W = 33 TW. Unit check: J/s = W; fs → 10⁻¹⁵ s ✓. Before CPA, the same energy stretched to τ = 300 ps gives P_stretch = 3.3 GW — the 10⁴ stretch ratio that keeps amplifier fluence below damage threshold (Level A; [D44-B31], [D44-B62]).

## 5.12a (catalog note) — nonlinear conversion is §5.13

## 5.13 Nonlinear-conversion equations

Second-harmonic generation efficiency for a plane wave in a crystal of length L, effective nonlinear coefficient d_eff, phase mismatch Δk = 2k_ω − k_2ω − k_Q (k_Q the quasi-phase-matching grating vector, zero for birefringent phase matching):

η_SHG = P_2ω/P_ω = (2ω²d_eff²L²/(n_ω²n_2ωε₀c³))·(P_ω/A_eff)·sinc²(ΔkL/2),

with sinc(x) = sin(x)/x; the sinc² factor is unity at Δk = 0 and first vanishes at |Δk|L = 2π, defining the coherence length L_c = 2π/|Δk| — beyond which the generated fields walk out of phase and efficiency oscillates rather than grows (Level A; [D44-B63]). Phase matching is achieved by angle or temperature tuning (Δk = 0 exactly at the phase-matched angle θ_pm) or by quasi-phase matching with periodic poling (k_Q compensates the residual mismatch, at the cost of duty-cycle efficiency ~(2/π)² ≈ 0.41 for 50% duty cycle) (Level A; [D44-B63]). The same structure governs optical parametric oscillation — threshold when round-trip parametric gain equals cavity loss, giving the OPO threshold P_th ∝ (T₁+T₂+L)²/(4ω_sω_i d_eff² L²)·(1/sinc²) — and four-wave mixing with its own phase-matching condition 2k_p = k_s + k_i + k_Q (Level B; [D44-B63], [D44-B49]).

**Worked Example D44-5.13 — Coherence length of BBO at 1064 nm.** β-BaB₂O₄ at 1064 nm: ordinary index n_o(1064) ≈ 1.655, n_o(532) ≈ 1.691 (Level B; Sellmeier values, [D44-B63]). Collinear type-I (o+o→o, no birefringent compensation): Δk = (4π/λ_ω)(n_ω − n_2ω) = (4π/1.064e-6)(1.655 − 1.691) = (1.183e7)(−0.036) ≈ −4.26 × 10⁵ m⁻¹. Coherence length L_c = 2π/|Δk| = 6.283/4.26e5 ≈ 1.47 × 10⁻⁵ m ≈ 15 µm. Unit check: k = 2π/λ has units m⁻¹; Δk m⁻¹; L_c m ✓. A 10 mm BBO crystal cut at θ_pm ≈ 22–23° (type-I o→e) achieves Δk ≈ 0 and converts efficiently; the untilted crystal's 15 µm coherence length shows why angle/temperature tuning or PPKTP quasi-phase matching is mandatory for useful conversion (Level A for the formula, Level B for the indices; [D44-B63]).

## 5.14 Detection equations

Photodetection noise budgets catalog as follows. For a photodiode with responsivity ℜ [A/W], dark current I_d, load resistance R_L at temperature T:

NEP = √(2eI_d + 4k_BT/R_L) / ℜ    [W·Hz^{−1/2}],

combining shot noise of the dark current 2eI_d and Johnson noise of the load 4k_BT/R_L in the noise-equivalent-power figure (Level A; [D44-B80]). For an optical signal with N detected photons per measurement, the shot-noise-limited signal-to-noise ratio is

SNR_shot = √N    (or 20·log₁₀√N dB in logarithmic convention),

and the phase uncertainty of an interferometric fringe is δφ = 1/(C√N) (§4.11) — detection statistics are the final noise floor of every measurement in this treatise (Level A; [D44-B76], [D44-B57]). Homodyne detection measures a weak signal against a strong local oscillator; the noise-equivalent clearance (shot-noise power above electronic noise) determines whether the measurement is quantum-limited, and balanced detection cancels classical LO noise to first order (Level A; [D44-B57], [D44-B80]). Photon-number-resolving detectors distinguish Fock-state statistics from Poissonian: for a coherent state Var(n) = ⟨n⟩ (Poisson), while squeezed states give Var(n) < ⟨n⟩ — sub-Poissonian statistics are the experimental signature of nonclassical light (Level A; [D44-B49], [D44-B80]).

**Worked Example D44-5.14 — NEP of a room-temperature photodiode.** Si photodiode at 800 nm: ℜ = 0.5 A/W, I_d = 10 nA, R_L = 50 Ω, T = 300 K. Noise current: √(2eI_d) = √(2·1.602e-19·1e-8) = √(3.20e-27) = 5.7e-14 A/√Hz; √(4k_BT/R_L) = √(4·1.381e-23·300/50) = √(3.31e-22) = 1.82e-11 A/√Hz. Johnson noise dominates by ~300×. NEP = 1.82e-11/0.5 ≈ 3.6 × 10⁻¹¹ W/√Hz. Unit check: A/√Hz ÷ A/W = W/√Hz ✓. Implication: at 1 mW signal (2 × 10¹⁵ photons/s), the electrical SNR in 1 Hz bandwidth is enormous, but the *dark-noise floor* corresponds to ~72 pW/√Hz-equivalent input — cryogenic or resonant detection is needed for single-photon-level work, which is why SNSPDs and EMCCDs exist (§8.13; Level A; [D44-B80]).

## 5.15 Precision-measurement equations

- **Eötvös parameter:** η = 2(a₁ − a₂)/(a₁ + a₂), the fractional difference in gravitational acceleration of two test bodies; MICROSCOPE reached |η| ≲ 10⁻¹⁵ (Level A; [D44-B43]).
- **Yukawa fifth-force parametrization:** a modification of Newtonian gravity at range λ is written V(r) = −Gm₁m₂(1 + αe^{−r/λ})/r, giving an additional force F_Y = −Gm₁m₂αe^{−r/λ}(1 + r/λ)/r²; torsion-balance and atom-interferometer experiments constrain |α| over λ ~ 10 µm–1 m (Level B; [D44-B43], [D44-B74]).
- **Casimir force (ideal parallel plates):** F_C/A = −π²ℏc/(240d⁴); at d = 1 µm this gives ≈ 1.3 × 10⁻³ N·m⁻² — attractive, steeply d-dependent, and modified in practice by finite conductivity, surface roughness and temperature (Level B for real-surface corrections; [D44-B44]).
- **Lorentz violation:** the Standard-Model Extension parametrizes possible violations through coefficients c_μν etc.; clock-comparison experiments constrain the photon-sector coefficients to ~10⁻²¹ fractional level (Level B; [D44-B74]).
- **Photon mass limit:** a Proca mass would modify Coulomb's law and Ampère's law at long range; combined laboratory and solar-wind constraints give m_γ ≲ 10⁻¹⁸ eV/c² (Level B; experimental bounds summarized in [D44-B74]).
- **Fundamental-constant variation:** ratios of optical clock frequencies test α̇/α and μ̇/μ; Yb⁺/Cs comparisons constrain |α̇/α| ≲ 10⁻¹⁷ yr⁻¹ (Level B; [D44-B40], [D44-B39]).

These equations define the *observables*; their experimental realization (torsion balances, atom interferometers, clock networks, Casimir apparatus) is Part 8 §8.15.

## 5.16 Equation catalog table

The catalog below consolidates Part 5 for quick reference. Columns: § = section; expression uses standard symbols defined inline above; "validity" is the domain of applicability; level per S2.

| § | Equation | Key symbols/units | Validity domain | Level |
|---|----------|-------------------|-----------------|-------|
| 5.1 | E = hν = ℏω = hc/λ | E [J], ν [Hz], λ [m] | Exact | A |
| 5.1 | g₁B₁₂ = g₂B₂₁; A₂₁ = (8πhν³/c³)B₂₁ | B per energy density/Hz | Detailed balance | A |
| 5.1 | I_sat = πhcΓ/(3λ³) | W·m⁻²; two-level ideal | Two-level; real atoms differ (³⁸⁷Rb D₂ ≈ 3.6 mW/cm², Level B) | A/B |
| 5.2 | ρ_ee = (s/2)/(1+s+(2Δ/Γ)²) | s = I/I_sat, Δ [rad·s⁻¹] | Steady state, RWA, two-level | A |
| 5.2 | P_e = sin²(Ωt/2) | Ω = dE₀/ℏ [rad·s⁻¹] | Resonant, no decoherence | A |
| 5.2 | δ_AC = Ω²/(4Δ) | AC Stark/light shift [rad·s⁻¹] | Far-detuned, weak drive | B |
| 5.3 | α = −8ℏk²(Δ/Γ)s₀/[1+s₀+(2Δ/Γ)²]² | α [kg·s⁻¹]; F = −αv | \|kv\| ≪ Γ; two-level; fixes §4.3 factor-2 convention | A(conv)/B(atom) |
| 5.3 | T_D = ℏΓ/(2k_B) | K; Doppler limit | Two-level low-s; sub-Doppler goes lower | A/B |
| 5.4 | sub-Doppler limits (Sisyphus/pol-grad/VSCPT/EIT) | T ~ ℏΩ_eff/k_B or lower | Multilevel; no closed form generally | B |
| 5.5 | U_dip = −(3πc²/2ω₀³)(Γ/Δ)I | J; far-detuned trap | \|Δ\| ≫ Γ, Ω | B |
| 5.5 | U_mag = g_Fm_Fμ_BB | J; magnetic trap | Weak-field-seeking, spin-polarized | A |
| 5.5 | Ψ_pp ∝ V_RF²r²/(mΩ_RF²r₀⁴) | J; Paul trap | Ω_RF ≫ ω_sec | B |
| 5.6 | g_th = α_i + (1/2L)ln(1/R₁R₂) | m⁻¹ gain threshold | Linear cavity | A |
| 5.6 | FSR = c/2L; Δν_cav = FSR/ℱ; Q = ν/Δν_cav | Hz; ℱ = π(R₁R₂)^{1/4}/(1−√(R₁R₂)) | Passive cavity | A |
| 5.6 | Δν_ST = 2πhν(Δν_cav)²N_sp/P_out | Hz; order-of-magnitude | Quantum limit; technical noise dominates | B |
| 5.7 | ν_n = nf_rep + f_ceo; ν_opt = nf_rep + f_ceo + f_beat | Hz; comb equation | Mode-locked comb, self-referenced | A |
| 5.8 | σ_y²(τ) = ½⟨(ȳ_{k+1}−ȳ_k)²⟩ | Allan variance | Stationary noise processes | A |
| 5.8 | u_c² = Σ(∂f/∂u_i)²u_i² (+cov) | Uncertainty propagation | GUM framework | A |
| 5.9 | φ = k_eff·a·T²; δa = 1/(C√N·k_effT²) | rad; a [m·s⁻²] | Light-pulse AI, T interrogation | A/B |
| 5.10 | Mathieu: u″+[a−2q cos2ξ]u = 0; ω_sec ≈ qΩ_RF/(2√2) | Stability region (a,q) | Paul trap, q ≪ 1 | A/B |
| 5.10 | η = k√(ℏ/2mω_sec); resolved sideband η²(2n̄+1) ≪ 1 | Lamb–Dicke | Trapped ion/atom | A |
| 5.11 | Φ = pA/√(2πmk_BT); v_∞ = √(2γk_BT/m) | s⁻¹; m·s⁻¹ | Effusive/supersonic beam | A |
| 5.12 | ΔνΔt ≥ K; E_cut = I_p + 3.17U_p | s·Hz ≥ K; eV | Transform limit; HHG three-step | A/B |
| 5.12 | U_p = 9.33e-14·I[W/cm²]·λ²[µm] eV | Ponderomotive energy | Strong-field, λ in µm | A |
| 5.13 | η_SHG ∝ L²sinc²(ΔkL/2); L_c = 2π/\|Δk\| | Dimensionless; m | Plane-wave, undepleted pump | A |
| 5.14 | NEP = √(2eI_d + 4k_BT/R_L)/ℜ | W·Hz^{−1/2} | Photodiode noise budget | A |
| 5.14 | SNR_shot = √N; δφ = 1/(C√N) | Photon counting | Poissonian detection | A |
| 5.15 | η_Eötvös = 2(a₁−a₂)/(a₁+a₂) | Dimensionless | Equivalence-principle tests | A |
| 5.15 | F_C/A = −π²ℏc/(240d⁴) | N·m⁻²; ideal plates | Parallel plates, T→0 limit | B |
| 5.15 | V_Yukawa = −Gm₁m₂(1+αe^{−r/λ})/r | J; fifth-force search | λ range per experiment | B |

*Part 5 is now complete. The §4.3 schematic damping coefficient has been resolved in §5.3: the rigorous two-level expression is α = −8ℏk²(Δ/Γ)s₀/[1+s₀+(2Δ/Γ)²]² with the saturation convention fixed explicitly; the earlier coefficient-4 form corresponds to a doubled-I_sat convention. Remaining flags: I_sat(⁸⁷Rb D₂) ≈ 3.6 mW/cm² Level B; Schawlow–Townes prefactor convention-dependent Level B; 2024–2025 Nobel Prizes unverified.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        44 — Atomic, Molecular and Optical Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D44
CURRENT PART:          5 COMPLETE; Parts 1–5 done
CURRENT CHAPTER:       Part 5 §§5.1–5.16 complete (all subsections; Part 5 finished)
COMPLETED SECTIONS:    Part 5 §§5.1–5.16 — photon/transition equations (E=hν, selection
                       rules, Einstein A/B, oscillator strength, I_sat two-level vs
                       ⁸⁷Rb cycling); two-level OBE (ρ_ee steady state, Rabi flopping,
                       Autler–Townes, δ_AC = Ω²/4Δ); scattering force with RIGOROUS
                       α derivation fixing §4.3 (α = −8ℏk²(Δ/Γ)s₀/D², D =
                       1+s₀+(2Δ/Γ)²; coefficient-4 form = doubled-I_sat convention);
                       Doppler limit T_D = ℏΓ/2k_B; sub-Doppler mechanisms (Sisyphus,
                       pol-gradient, VSCPT, EIT); trapping potentials (MOT, dipole,
                       magnetic μ·B, ion pseudopotential); laser rate equations,
                       threshold g_th, FSR/finesse/Q, Schawlow–Townes; comb equations;
                       metrology (Allan, uncertainty budget, SI second 9192631770 Hz,
                       secondary representations, Dick effect); AI phase/catalog;
                       ion-trap Mathieu/secular/Lamb–Dicke; molecular-beam flux/
                       supersonic; ultrafast transform limit/GDD/CPA/HHG; nonlinear
                       conversion (sinc², Δk, L_c = 2π/|Δk|, OPO/FWM); detection
                       (NEP, SNR_shot, homodyne, PNRD); precision measurement
                       (Eötvös, Yukawa, Casimir, SME, photon mass, constant drift);
                       §5.16 catalog table (~30 rows)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 §§6.1–6.13 (theoretical frameworks, ~6,750 w);
                       Part 7 §§7.1–7.10 (phenomena, ~6,750 w); Parts 8–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,167 this installment (true wc -w count);
                       cumulative = 30,123 (prior installments, wc -w) + 7,167 = 37,290
SOURCES CONSULTED:     [D44-B9, B16–B20, B25, B30–B37, B39–B44, B49–B66, B68–B74,
                       B76, B79–B82, B84, B88–B90, B93] — primary papers, textbooks,
                       reviews, metrology standards; no sources outside BIBLIOGRAPHY.md
EQUATIONS DOCUMENTED:  E = hν = ℏω = hc/λ; g₁B₁₂ = g₂B₂₁; A₂₁ = (8πhν³/c³)B₂₁;
                       f oscillator strength; I_sat = πhcΓ/3λ³;
                       ρ_ee = (s/2)/(1+s+(2Δ/Γ)²); P_e = sin²(Ωt/2); δ_AC = Ω²/4Δ;
                       α = −8ℏk²(Δ/Γ)s₀/[1+s₀+(2Δ/Γ)²]² (RIGOROUS, §5.3);
                       T_D = ℏΓ/2k_B; MOT/U_dip/U_mag/Ψ_pp potentials;
                       g_th = α_i + (1/2L)ln(1/R₁R₂); FSR, ℱ, Q, Δν_ST;
                       ν_n = nf_rep+f_ceo; ν_opt = nf_rep+f_ceo+f_beat;
                       σ_y²(τ); u_c² quadrature; φ = k_eff·a·T²;
                       Mathieu eq; ω_sec ≈ qΩ/2√2; η = kx₀;
                       Φ = pA/√(2πmkT); v_∞ = √(2γkT/m);
                       ΔνΔt ≥ K; E_cut = I_p+3.17U_p; U_p = 9.33e-14Iλ²;
                       η_SHG ∝ L²sinc²(ΔkL/2); L_c = 2π/|Δk|;
                       NEP; SNR = √N; Eötvös η; Yukawa; Casimir π²ℏc/240d⁴
WORKED EXAMPLES:       D44-5.3 (⁸⁷Rb Doppler force: α ≈ 3.3e-21 kg·s⁻¹ at
                       s₀=2.78, Δ=−Γ/2, I=10 mW/cm²; v_cap ≈ 4.7 m/s; T_D = 145 µK);
                       D44-5.6 (0.5 m cavity R=0.99: FSR=300 MHz, ℱ≈312.5,
                       Δν_cav≈0.96 MHz, Q≈5.9e8, τ_p≈0.17 µs);
                       D44-5.10 (Ca⁺ Paul trap: q≈0.24, ν_sec≈1.7 MHz,
                       η≈0.14 → resolved-sideband regime);
                       D44-5.12 (CPA: 1 J / 30 fs → 33 TW peak; 300 ps stretch
                       → 3.3 GW pre-amplification);
                       D44-5.13 (BBO 1064→532 untilted: Δk≈−4.3e5 m⁻¹,
                       L_c≈15 µm → phase matching mandatory);
                       D44-5.14 (Si photodiode NEP ≈ 3.6e-11 W/√Hz,
                       Johnson-noise dominated ~300× over dark shot noise)
FIGURES:               D44-5.1 optical Bloch steady state & Autler–Townes
                       splitting (schematic, description fixed)
IMPORTANT CONCEPTS ESTABLISHED: Einstein A/B relations, oscillator strength,
                       I_sat convention (two-level vs cycling transition), OBE
                       steady state & power broadening, Rabi flopping, Autler–Townes,
                       AC Stark shift, rigorous Doppler friction α with fixed
                       saturation convention (§4.3 flag RESOLVED), Doppler limit,
                       sub-Doppler mechanisms, trap hierarchy (MOT→dipole→lattice→ion),
                       laser threshold/Schawlow–Townes, comb metrology chain,
                       Allan/uncertainty/SI-second framework, AI scale factor,
                       Mathieu stability & Lamb–Dicke, beam kinetics, transform
                       limit/HHG/CPA, phase matching & coherence length, NEP/shot
                       noise/PNRD, Eötvös/Yukawa/Casimir/SME/photon-mass/constant-
                       variation observables
CROSS-REFERENCES CREATED: D15 (two-level/OBE theory), D20 (density matrix,
                       master equation), D24 (squeezed/PNRD metrology), D35
                       (atom-interferometer inertial sensors), D37/D38 (biophysics
                       detection), D39 (medical magnetometry), D41 (generic
                       measurement method), D42 (numerical OBE simulation),
                       D45 (accelerator beam kinetics analog), D04 (SI/metrology)
UNRESOLVED RESEARCH QUESTIONS: 2024–2025 Nobel Prizes still not tabulated (B91
                       covers 1922–2023; pending archive verification before
                       Part 13 timeline); I_sat ≈ 3.6 mW/cm² for ⁸⁷Rb D₂ remains
                       Level B pending primary-source check; Schawlow–Townes
                       linewidth prefactor convention-dependent (Level B);
                       anomalous ion heating in surface traps unresolved
                       (Level B, §5.10); photon-mass and short-range-gravity
                       bounds to be restated with current values at Part 15
KNOWN ERRORS REQUIRING REVIEW: none new; §4.3 flag CLOSED in §5.3
                       (coefficient-4 vs coefficient-8 traced to I_sat
                       convention; documented inline)
EXACT NEXT GENERATION TASK: Write PHYS-D44-Inst-06.md covering Part 6
                       Theoretical Frameworks §§6.1–6.13 (~6,750 w — laser
                       rate-equation models, cavity-QED working level,
                       cooling models, evaporative/sympathetic/buffer-gas,
                       Hubbard models, Gross–Pitaevskii, BCS–BEC crossover,
                       Efimov model, comb noise model, clock systematic-shift
                       models, AI models, quantum-optics measurement models,
                       model-hierarchy table). If length requires, split at the
                       §6.6/§6.7 boundary and record the actual split here.
```

*(End of Installment 5. Part 5 complete; Parts 6–15 pending.)*
