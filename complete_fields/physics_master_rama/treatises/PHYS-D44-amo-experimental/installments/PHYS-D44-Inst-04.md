---
title: "PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-Inst-04.md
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
actual_word_count: "7,071 (this installment; cumulative count maintained in 00_metadata.json — wc -w)"
completion_status: "IN PROGRESS — Installment 4 of 12 planned"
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
ACTUAL WORD COUNT:      7,071 (this installment; cumulative count maintained in 00_metadata.json — wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 12 planned
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Upper-division quantum mechanics, electromagnetism, optics, atomic physics,
                        Fourier optics, statistical mechanics at the working-formula level
PRIMARY SUBJECTS:       Evaporative and dipole-trap cooling math, optical lattices and Hubbard parameters,
                        frequency-comb metrology, Allan deviation, atom-interferometer phase, detection
                        statistics, Gaussian beams and cavities, ultrafast pulse math, molecular-beam
                        kinetics, STIRAP, few-body parameterization, numerical methods (§§4.5–4.17;
                        Part 4 complete)
RELATED DOMAINS:        PHYS-D04, D11, D12, D14, D15, D16, D18, D19, D20, D24, D25, D27, D29, D30,
                        D35, D37, D38, D39, D41, D45, D48, D49
MATHEMATICAL REQUIREMENTS: Gaussian beam optics, cavity electrodynamics, Mathieu-type tight-binding
                        estimates, Fourier-conjugate pulse variables, statistics of measurement,
                        ODE/PDE solvers at working level
EXPERIMENTAL REQUIREMENTS: None assumed; the treatise's core subject is experimental apparatus
PRIMARY SOURCES:        [D44-B14–B15, B22–B24, B30–B35, B38, B42, B49–B51, B53, B55–B62, B64–B66,
                        B69–B79, B82–B84, B88–B93]
SECONDARY SOURCES:      [D44-B56–B58, D44-B63, D44-B67–B68, D44-B80, D44-B85, D44-B94–B95]
KNOWN LIMITATIONS:      Installments 5–12 pending; Parts 5–15 incomplete. Carried flag: §4.3 damping
                        coefficient α remains schematic pending the rigorous catalog in §5.3
                        (Installment 5); I_sat ≈ 3.6 mW/cm² for ⁸⁷Rb D₂ remains Level B;
                        2024–2025 Nobel Prizes still unverified in [D44-B91]
NEXT INSTALLMENT:       PHYS-D44-Inst-05.md (Part 5 Fundamental Laws, Principles & Equations,
                        §§5.1–5.16 — may split if needed)
```

**Installment:** 04 · **Parts covered:** Part 4 §§4.5–4.17 (§4.5–4.17 complete; **Part 4 complete**) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2, with source class `[D44-Bnn]` referencing `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

*(§§4.1–4.4 in Installment 3. §§4.5–4.17 here complete Part 4.)*

The remaining subsections cover the macroscopic cooling and trapping equations (§§4.5–4.7), the metrology mathematics of combs, clocks and interferometers (§§4.8–4.11), the optics of Gaussian beams, cavities and ultrafast pulses (§§4.12–4.13), molecular-beam kinetics and coherent control (§§4.14–4.15), the few-body parameterization (§4.16), and the numerical toolkit (§4.17). As before, the emphasis is computational fluency: every formula is stated with its assumptions and its domain of validity, and derived only where the derivation is short enough to be instructive.

## 4.5 Evaporative cooling

Evaporative cooling converts a trapped thermal gas into a quantum-degenerate sample by *selectively removing the most energetic atoms*. The working parameter is the truncation parameter

η_evap = U / (k_B T),

where U is the trap depth and T the temperature of the remaining gas (Level A; [D44-B54], [D44-B77]). Because the Boltzmann tail falls as exp(−E/k_BT), the evaporation rate scales roughly as Γ_evap ∝ exp(−η_evap): raising η_evap by one unit suppresses evaporation by a factor e ≈ 2.7. In practice experiments operate at η_evap ~ 4–10, trading evaporation speed against efficiency (Level B; typical values from BEC production recipes, [D44-B19], [D44-B20], [D44-B77]).

The thermodynamics is what makes evaporation powerful. Each atom that escapes carries away, on average, energy ≈ (η_evap + κ)k_BT with κ ≈ 2–3 depending on trap geometry — the atom must first climb the potential barrier U and then leave with residual kinetic energy of order k_BT. Removing energy without removing entropy-producing collisions therefore *lowers T faster than N falls*, and the phase-space density

ρ_ps = n λ_dB³,   λ_dB = h/√(2π m k_B T),

grows exponentially during efficient evaporation — this is the mechanism behind every BEC (Level A; [D44-B77]).

The scaling laws follow from trap geometry. For atoms in a harmonic trap, the density n ∝ N T^{−3/2} and the mean relative speed v̄ ∝ √T, so the elastic collision rate per atom is

γ_el = n σ v̄ ∝ N σ T^{−1},

with σ = 8πa² the identical-boson s-wave cross section (a the scattering length). Since efficient evaporation maintains T ∝ N (each lost atom removes a fixed multiple of k_BT), γ_el ∝ σ = const in the ideal scaling — the collision rate is preserved while temperature and phase-space density improve by orders of magnitude. In a magnetic trap σ is fixed by the atomic species; in an optical dipole trap σ can be tuned with a Feshbach resonance (Level A for the scaling, Level B for the numerical coefficients; [D44-B54], [D44-B77], [D44-B93]).

The runaway vs. non-runaway distinction is the practical control problem. If U is held fixed while T falls, η_evap rises, evaporation slows faster than collisions thermalize, and the gas "runs out of steam" — non-runaway. If U is lowered in proportion to T, η_evap stays constant and evaporation proceeds at a steady, fast rate — the controlled regime used in BEC experiments. True runaway (evaporation accelerating catastrophically) occurs when trap loss from background gas or light scattering depletes the rethermalizing reservoir; modern experiments avoid it by ramping U(T) on measured timescales rather than fixed schedules (Level B; [D44-B77], [D44-B93]).

The efficiency of evaporation is conventionally measured by the exponent κ such that each atom lost reduces ln ρ_ps by a fixed amount: d ln ρ_ps = −κ d ln N_eff where N_eff counts atoms removed including those lost to background collisions. For a harmonic trap κ ≈ η_evap + κ′ with κ′ ≈ 1–2, so the *phase-space density gain per atom sacrificed* grows with η_evap — but so does the time per evaporation event. The practical optimum η_evap ~ 6–10 balances speed against efficiency; experiments typically start evaporation at η_evap ≈ 3–4 (fast but lossy) and ramp to η_evap ≈ 8–12 as the gas approaches degeneracy, where every remaining collision matters (Level B; the κ bookkeeping is standard in the evaporative-cooling literature, e.g., [D44-B54], [D44-B77], [D44-B93]).

## 4.6 Optical dipole trap

A far-detuned focused laser beam confines atoms through the AC Stark shift: the oscillating field dresses the atomic levels, and the time-averaged energy shift of the ground state is

U_dip(r, z) = − (3πc² / 2ω₀³) · (Γ/Δ) · I(r, z),

where ω₀ is the atomic resonance frequency, Γ the decay rate, Δ = ω_L − ω₀ the laser detuning, and I the local intensity. For Δ < 0 (red detuning) the shift is negative — an attractive potential; blue detuning gives a repulsive wall. The formula is the two-level, far-detuned limit |Δ| ≫ Γ, Ω; for real atoms it generalizes to a sum over transitions with oscillator strengths, and the sign and magnitude of U_dip must be computed from the full dynamic polarizability α(ω_L) rather than the two-level expression (Level B for the generalization; two-level formula Level A; [D44-B54], [D44-B55], [D44-B79]).

For a Gaussian beam of power P and waist w₀, the intensity profile is

I(r, z) = [2P / (π w(z)²)] · exp(−2r²/w(z)²),    w(z) = w₀ √(1 + z²/z_R²),    z_R = πw₀²/λ,

with Rayleigh range z_R. Near the focus the potential is harmonic: expanding I to second order gives a radial trap frequency

ω_r = 2 √(U₀ / (m w₀²))    and    ω_z = √(2U₀ / (m z_R²)),

where U₀ = |U_dip(0,0)| is the trap depth (Level A; derivation in [D44-B79], [D44-B54]). The trap is strongly anisotropic — ω_r/ω_z ~ z_R/w₀ ~ 100 for typical parameters — which matters for evaporation (collision rate depends on the tightest confinement) and for interpreting time-of-flight images (Level B).

The price of confinement is photon scattering: the same detuning that creates the trap also lets the atom absorb and re-emit trap photons at the rate R_sc of §4.2. Each scattering event deposits, on average, of order one recoil energy E_r = ℏ²k²/2m into the atomic motion (absorption kick along the beam plus spontaneous-emission recoil in a random direction), so the kinetic temperature grows at approximately

dT/dt ≈ (4 E_r / 3 k_B) · R_sc,

the factor 4/3 being the 3D equipartition of a ~2E_r heating per event in the far-detuned limit — an order-of-magnitude estimate, not an exact coefficient, since the absorption and emission patterns are geometry-dependent (Level B; [D44-B79]). This heating is what sets the useful lifetime of a dipole trap: for alkali atoms at 1064 nm the detuning is ~10¹⁴ Hz, making R_sc small enough that traps live for seconds to minutes.

**Worked Example D44-4.3 — A 1064 nm dipole trap for ⁸⁷Rb.** Take P = 10 W focused to w₀ = 30 µm at λ_L = 1064.5 nm, atoms of ⁸⁷Rb (m = 1.443 × 10⁻²⁵ kg) near the D₂ resonance λ₀ = 780.2 nm, Γ/2π = 6.066 MHz.

Intensity at focus: I₀ = 2P/(πw₀²) = 20/(π × (30 × 10⁻⁶)²) = 20/(2.827 × 10⁻⁹) ≈ 7.07 × 10⁹ W·m⁻² = 7.07 × 10⁵ W·cm⁻². Unit check: W/m² = J·s⁻¹·m⁻²; W/cm² conversion ×10⁻⁴. ✓

Detuning: Δ = 2πc(1/λ_L − 1/λ₀) = 2π(3.00 × 10⁸)(9.395 × 10⁵ − 1.2816 × 10⁶) m⁻¹ ≈ −7.30 × 10¹⁴ s⁻¹ (|Δ|/2π ≈ 116 THz, |Δ|/Γ ≈ 1.9 × 10⁷ — deeply far-detuned, two-level formula marginally adequate; a full polarizability calculation would shift U₀ by tens of percent — Level B caveat).

Trap depth: U₀ = (3πc²/2ω₀³)(Γ/|Δ|)I₀ with ω₀ = 2πc/λ₀ = 2.416 × 10¹⁵ s⁻¹. Numerically U₀ ≈ 1.26 × 10⁻²⁵ J → U₀/k_B ≈ 9.1 × 10⁻⁴ K ≈ 0.91 mK. Unit check: c²/ω₀³ has units m²·s⁻¹·s³ = m²·s²; ×(Γ/Δ) dimensionless ×I₀ [J·s⁻¹·m⁻²] = J·s·m⁰? More cleanly: (3πc²/2ω₀³)·I has units of (m²/s²)·(s³)·(W/m²) = W·s = J; the Γ/Δ factor is dimensionless. ✓ ~0.9 mK is a typical single-beam dipole-trap depth for a watt-class fiber laser.

Trap frequencies: ω_r = 2√(U₀/(mw₀²)) = 2√(1.26 × 10⁻²⁵/(1.443 × 10⁻²⁵ × 9 × 10⁻¹⁰)) = 2√(9.7 × 10⁷ s⁻²) ≈ 2.0 × 10⁴ s⁻¹ → ν_r = ω_r/2π ≈ 3.1 kHz. Axial: z_R = πw₀²/λ = π(9 × 10⁻¹⁰)/(1.0645 × 10⁻⁶) ≈ 2.66 × 10⁻³ m; ω_z = √(2U₀/(mz_R²)) ≈ √(2 × 1.26 × 10⁻²⁵/(1.443 × 10⁻²⁵ × 7.07 × 10⁻⁶)) ≈ 157 s⁻¹ → ν_z ≈ 25 Hz. Aspect ratio ~124:1, typical of single-beam traps.

Scattering and heating: s = I₀/I_sat ≈ 7.07 × 10⁵/3.6 × 10⁻³ ≈ 2 × 10⁸ (I_sat for the cycling transition, Level B as flagged). In the far-detuned limit |2Δ/Γ|² ≫ 1+s is false here (1+s ~ 2×10⁸ vs (2Δ/Γ)² ~ 3.6×10¹⁴, so the detuning term dominates) and R_sc ≈ (Γ/2)·s·Γ²/(4Δ²) ≈ 3 s⁻¹. Then dT/dt ≈ (4E_r/3k_B)R_sc with E_r = ℏ²k_L²/2m ≈ 2.5 × 10⁻³⁰ J (recoil at 780 nm): dT/dt ≈ (4 × 2.5 × 10⁻³⁰ × 3)/(3 × 1.38 × 10⁻²³) ≈ 7 × 10⁻⁷ K·s⁻¹ ≈ 0.7 µK·s⁻¹. An atom at 10 µK gains ~7% of its temperature per second from trap-light scattering — a comfortable margin, and the reason far-detuned dipole traps coexist with evaporative cooling (Level B; the coefficient of the heating law is approximate).

## 4.7 Optical lattice

Two counter-propagating beams of the same frequency form a standing wave with intensity I(x) = I₀ sin²(kx), k = 2π/λ. Through the AC Stark shift this becomes a periodic potential for the atoms,

V(x) = V₀ sin²(kx),    V₀ measured in units of the recoil energy E_r = ℏ²k²/2m,

with lattice period a = λ/2 (Level A; [D44-B77], [D44-B22]). Near each minimum the potential is harmonic: expanding sin²(kx) ≈ k²x² gives V ≈ V₀k²x² = ½mω_lat²x², hence ω_lat = k√(2V₀/m) (Level A; working formula).

The single-particle physics is that of a particle in a periodic potential: Bloch bands ε_n(q) indexed by quasimomentum q ∈ [−π/a, π/a]. In the deep-lattice limit (V₀ ≫ E_r) the lowest band is described by tight-binding hopping between Wannier states localized at each site,

J = (4/√π) E_r (V₀/E_r)^{3/4} exp(−2√(V₀/E_r)),

displaying the exponential suppression of tunneling with √(V₀/E_r) — the lattice "turns off" hopping by deepening (Level B; standard WKB-type estimate, e.g., [D44-B77], [D44-B78]). The lowest band then has dispersion ε(q) = −2J cos(qa) and bandwidth 4J. Atoms in an accelerated lattice undergo Bloch oscillations at frequency ν_B = Fa/h, where F is the applied force per atom and h the Planck constant — a direct measure of the lattice period and a textbook demonstration of band theory (Level A; [D44-B77]).

Interactions enter through s-wave scattering between atoms in the same Wannier orbital. The onsite Hubbard parameter is

U = (4πℏ²a_s/m) ∫|w(x)|⁴ dx ≈ √(8/π) k a_s E_r (V₀/E_r)^{3/4},

with a_s the s-wave scattering length (tunable via Feshbach resonance) and w(x) the Wannier function (Level B; standard result, e.g., [D44-B77]). The ratio U/J is the control knob of the Bose–Hubbard model: for a 3D cubic lattice the superfluid–Mott-insulator transition at unit filling occurs at U/J ≈ 29–30 by quantum Monte Carlo (mean-field estimate ≈ 5.8z with z = 6 is a cruder guide) (Level B; [D44-B77], [D44-B78], [D44-B22]). Atoms in optical lattices thus realize condensed-matter Hamiltonians with parameters computed from first principles — the basis of quantum simulation (Level A; [D44-B22]).

**Worked Example D44-4.4 — Hubbard parameters for ⁸⁷Rb in a 1064 nm lattice.** Retroreflected lattice λ_L = 1064.5 nm → k = 5.905 × 10⁶ m⁻¹, a = λ/2 = 532 nm. For ⁸⁷Rb at a_s = 100.4 a₀ = 5.31 × 10⁻⁹ m: E_r/k_B = h²/(2mλ²k_B) ≈ 97 nK (Level B; consistent with the ~2.0 kHz recoil frequency, E_r/h ≈ 2.02 kHz). Take V₀ = 10 E_r:

√(V₀/E_r) = √10 = 3.162; (V₀/E_r)^{3/4} = 10^{0.75} = 5.62.

J = (4/√π)·E_r·5.62·exp(−6.325) = 2.257·5.62·(1.79 × 10⁻³)·E_r ≈ 0.0227 E_r → J/k_B ≈ 2.2 nK, J/h ≈ 46 Hz. Unit check: E_r is energy; J inherits energy units; Hz via /h. ✓

U = √(8/π)·k a_s·(V₀/E_r)^{3/4}·E_r = 1.596·(5.905 × 10⁶·5.31 × 10⁻⁹)·5.62·E_r = 1.596·0.0314·5.62·E_r ≈ 0.282 E_r → U/k_B ≈ 27 nK, U/h ≈ 570 Hz.

U/J ≈ 12.4 — below the 3D cubic critical ratio (~29), so the system is a superfluid at unit filling; deepening to V₀ ≈ 15–20 E_r or reducing a_s via a Feshbach resonance (⁸⁷Rb has a broad resonance near 1007 G; Level A, [D44-B23]-type Feshbach physics) drives it into the Mott regime. This is precisely the parameter regime of the Greiner et al. 2002 Mott-insulator experiment ([D44-B22]; Level A).

## 4.8 Frequency-comb mathematics

A mode-locked laser emits a comb of equally spaced longitudinal modes. With repetition frequency f_rep and carrier-envelope offset frequency f_ceo, the frequency of comb tooth n is

ν_n = n f_rep + f_ceo,    n ∈ ℤ,

where n ≈ 10⁶ for optical frequencies and f_rep ~ 10⁸–10⁹ Hz, f_ceo ∈ [0, f_rep) (Level A; [D44-B30], [D44-B71]). The comb is fully specified by two radio frequencies plus an integer — this is why it transfers optical stability to the RF domain and why absolute optical frequencies can be measured with RF accuracy.

Self-referencing is what makes f_ceo measurable. In an f–2f interferometer the second harmonic of a low-frequency comb tooth at ν_n is frequency-doubled to 2ν_n = 2n f_rep + 2f_ceo, which overlaps comb tooth 2n at frequency (2n) f_rep + f_ceo. The beat note between them is at f_ceo — the offset appears once because doubling adds one extra f_ceo (Level A; [D44-B30], [D44-B71]). An octave-spanning spectrum (ratio > 2 between shortest and longest wavelength) is required so that a tooth and its second harmonic both exist within the comb.

The absolute-frequency reconstruction inverts the comb equation. If a beat note f_b is measured between comb tooth n and a reference laser of (approximately) known frequency ν_ref, then

ν_ref = n f_rep + f_ceo + f_b    (sign of f_b by convention),

with n determined from a wavemeter or prior knowledge to within ±f_rep/2 — the integer ambiguity is resolved by coarse measurement, not by the comb itself (Level A; [D44-B30], [D44-B70]). Once n, f_rep and f_ceo are known, *every* tooth's absolute frequency is known to the accuracy of the RF references — typically a GPS-disciplined oscillator or cavity-stabilized laser at the 10⁻¹³–10⁻¹⁵ level, which then transfers to the optical domain without degradation (Level A; [D44-B71], [D44-B72]).

Two stabilization loops close the system: f_rep is locked to a stable cavity or directly to an RF reference (the cavity sets the mode spacing; its drift is common to all teeth and therefore cancels in the comb equation only if it is measured — in practice f_rep is counted directly), and f_ceo is locked by feeding back to the oscillator pump power or an intra-cavity AOM/EOM. The residual noise on f_rep and f_ceo — and the cavity noise if f_rep is cavity-referenced — sets the comb's contribution to optical-clock instability, which is why combs referenced to cryogenic silicon cavities or to the clock laser itself reach the 10⁻¹⁸ regime (Level A; [D44-B71], [D44-B72]).

**Worked Example D44-4.5 — Absolute optical frequency from a comb.** A Ti:sapphire comb has f_rep = 250 MHz locked to a cavity, f_ceo = 20 MHz stabilized via f–2f feedback. A beat note f_b = +37.654 MHz is measured between tooth n = 1,716,912 and a reference laser near 429 THz. Then

ν_opt = n f_rep + f_ceo + f_b = 1,716,912 × 250,000,000 Hz + 20,000,000 Hz + 37,654,000 Hz
     = 429,228,000,000,000 Hz + 57,654,000 Hz
     = 429,228,057,654,000 Hz = 429.228057654 THz.

Unit check: n dimensionless × Hz = Hz; all terms Hz. ✓ The integer n is verified by the coarse frequency: ν_opt/f_rep ≈ 1,716,912.23, so n = 1,716,912 with remainder 57.654 MHz = f_ceo + f_b ✓ — a consistency check that catches off-by-one errors in n. The absolute accuracy of the result equals the accuracy of f_rep and f_ceo (both RF quantities lockable to ~10⁻¹⁵ fractional), which is why comb-referenced clocks reach 10⁻¹⁸ (Level A; [D44-B30], [D44-B72]).

## 4.9 Allan deviation

Frequency standards are compared by their *fractional frequency instability* y(t) = [ν(t) − ν₀]/ν₀. Because the mean frequency over a finite time τ is itself noisy, the standard metric is the Allan (or two-sample) variance:

σ_y²(τ) = ½ ⟨(ȳ_{k+1} − ȳ_k)²⟩,

where ȳ_k is the average fractional frequency in the k-th contiguous interval of duration τ, and the brackets denote ensemble averaging over many pairs (Level A; [D44-B72], [D44-B88]). The Allan deviation σ_y(τ) = √σ_y²(τ) is plotted versus τ on log–log axes; its slope diagnoses the dominant noise process.

For power-law noise the Allan deviation scales as σ_y(τ) ∝ τ^μ with characteristic exponents: white frequency modulation μ = −1/2 (averaging beats down as 1/√τ); flicker (1/f) frequency modulation μ = 0 (the "flicker floor" — long-term stability saturates); random-walk frequency modulation μ = +1/2 (instability grows with τ). White *phase* modulation gives μ = −3/2 and flicker phase μ = −1 at short τ. Real clocks show a τ^{−1/2} slope at short times, flattening to a flicker floor set by systematic drifts, then possibly rising as τ^{+1/2} when drift dominates (Level A; standard metrology, [D44-B72], [D44-B90]).

Two subtleties matter experimentally. First, dead time between measurements degrades stability — quantified by the Dick effect, in which local-oscillator noise aliases into the sampled average; fountain clocks mitigate it by interrogating continuously (Level B; [D44-B72], [D44-B74]). Second, Allan deviation measures *stability*, not *accuracy*: a clock can have σ_y(τ) ~ 10⁻¹⁸ while carrying a systematic offset of 10⁻¹⁵. Accuracy budgets (the quadrature sum of systematic shifts) are reported separately and combined only at the end — the distinction cataloged in §3.11.2 (Level A).

For clock *comparisons* — the actual measurement in modern optical-clock networks — the quantity of interest is the Allan deviation of the frequency *ratio* y_AB(t) = ν_A(t)/ν_B(t) − 1, computed identically but now sensitive to the differential systematic shifts of the two standards. Ratios are the metrologically clean observable: they cancel the RF reference entirely when both clocks are counted against the same comb, and ratios of optical-to-microwave clocks provide the data for TAI and for searches for α and μ variation (§3.10) (Level A; [D44-B72], [D44-B74], [D44-B90]).

## 4.10 Interferometry phase math

A light-pulse atom interferometer uses stimulated two-photon (Raman or Bragg) transitions as beam splitters and mirrors. In the Mach–Zehnder geometry, three pulses separated by time T split, redirect and recombine the atomic wavepacket. The phase accumulated along the two arms is

φ_AI = **k**_eff · **a** · T²,

where **k**_eff = **k**₁ − **k**₂ is the effective two-photon wavevector (≈ 2**k** for counter-propagating beams), **a** is the acceleration of the atom relative to the laser phase fronts, and T the interrogation time (Level A; [D44-B34], [D44-B75], [D44-B66]). For a gravimeter a = g; for a gyroscope the Coriolis acceleration contributes φ_Cor = 2 **k**_eff · (**Ω** × **v**) T², and in the Sagnac geometry the enclosed spacetime area gives φ_Sagnac = 4π **Ω**·**A**/(λ_dB c) with λ_dB = h/(mv) the atomic de Broglie wavelength — equivalent forms of the same rotation sensitivity (Level B; sign and area conventions vary across references, [D44-B75]). The phase is read out as a population fringe P = (1 + C cos φ)/2 with contrast C, and the scale factor k_eff·T² converts phase to acceleration.

The practical noise problem is vibration: mirror vibrations imprint phase noise δφ = **k**_eff·δ**x**(t₁) − 2**k**_eff·δ**x**(t₂) + **k**_eff·δ**x**(t₃) for pulse times t₁, t₂, t₃ — the three-pulse combination is a second-difference filter that rejects slow drift but passes noise near 1/(2T) (Level A; [D44-B75]). State-of-the-art instruments use active vibration isolation, common-mode rejection between two interferometers (gradiometry), or correlation with a classical accelerometer to reach sensitivities below the single-shot quantum limit.

The same phase formula organizes the interferometer zoo. A *gravimeter* or *accelerometer* uses the Mach–Zehnder geometry with vertical **k**_eff and measures φ = k_eff·g·T². A *gyroscope* uses the same geometry but reads the Coriolis term φ_Cor = 2**k**_eff·(**Ω** × **v**)T², where **v** is the mean atomic velocity during interrogation — the rotation sensitivity scales with the enclosed area A ≈ v·T²·(geometry factor), which is why large-area fountain and guided-waveguide geometries are pursued. A *clock* interferometer uses two-photon transitions between internal states and measures the laser frequency directly through the Ramsey–Bordé phase φ = (**k**₁ − **k**₂)·**v**T + Δω·T — the Doppler-sensitive configuration that underlies atomic fountain clocks (Level B; [D44-B75], [D44-B66]). Bragg diffraction uses single-photon (not two-photon) momentum transfer and gives k_eff = 2k·n for n-th order Bragg — larger momentum transfer per photon but requiring the atoms to be in the Lamb–Dicke regime of the optical lattice formed by the beams (Level B; [D44-B75]).

**Worked Example D44-4.6 — Phase and sensitivity of an atom gravimeter.** Counter-propagating Raman beams at λ = 780 nm give k_eff = 2k = 4π/λ = 1.611 × 10⁷ m⁻¹. Interrogation time T = 50 ms, local gravity g = 9.80665 m·s⁻²:

φ = k_eff g T² = (1.611 × 10⁷)(9.80665)(0.05)² = (1.611 × 10⁷)(9.80665)(2.5 × 10⁻³) ≈ 3.95 × 10⁵ rad.

The phase is measured modulo 2π through the fringe P = (1 + C cos φ)/2; the large absolute value is irrelevant because only the fractional fringe position is observed — the scale factor converts a *change* in φ to a change in g. Sensitivity: with N = 10⁶ atoms and contrast C = 0.3, mid-fringe phase noise δφ ≈ 1/(C√N) = 1/(0.3 × 10³) ≈ 3.3 × 10⁻³ rad (per §4.11), giving δg = δφ/(k_eff T²) = 3.3 × 10⁻³/(1.611 × 10⁷ × 2.5 × 10⁻³) ≈ 8.3 × 10⁻⁸ m·s⁻² ≈ 8 µGal per shot. Unit check: k_eff [m⁻¹]·g [m·s⁻²]·T² [s²] = dimensionless rad ✓; δg = rad/(m⁻¹·s²) = m·s⁻² ✓. A 100-shot average reaches ~1 µGal — competitive with classical absolute gravimeters, and fountain geometries with T ~ 0.5 s improve this by two orders of magnitude (Level B; [D44-B42], [D44-B75]).

## 4.11 Detection statistics

Nearly every AMO measurement reduces to counting events — photons on a detector, atoms in a state, ions in a bin — and the noise floor is set by the statistics of those counts. For a Poisson process with mean N̄, Var(N) = N̄ and the fractional uncertainty is 1/√N̄ — the origin of the "shot-noise limit" (Level A; [D44-B57], [D44-B76]).

For phase estimation from a fringe P(φ) = (N/2)(1 + C cos φ), the Fisher information per atom at mid-fringe is I(φ) ≈ C², and the Cramér–Rao bound gives

δφ ≥ 1/(C √N)

— the standard quantum limit for uncorrelated atoms or photons. Entangled or squeezed probes can beat this scaling: NOON-type states give quantum Fisher information ∝ N² and Heisenberg scaling δφ ~ 1/N, though practical states approach the bound only asymptotically (Level B; [D44-B76], [D44-B56]). For photon counting, the same structure appears: a coherent state has Poissonian number statistics (shot noise), while squeezed or Fock states redistribute the noise between quadratures or number and phase. For *continuous* detection the relevant noise is the shot noise of the photocurrent, δI = √(2eIΔf) for photocurrent I and bandwidth Δf — equivalent to the photon picture via the responsivity, and the starting point for homodyne/heterodyne noise budgets where the local oscillator sets the shot-noise floor (Level A; [D44-B57], [D44-B80]).

The experimentalist's version of this section is a noise budget: photon shot noise vs. detector dark counts vs. technical noise vs. quantum projection noise, each converted to an equivalent phase or frequency uncertainty and added in quadrature. The transition from "classical" to "quantum-limited" operation is the point at which the last term dominates — the regime of optical clocks, squeezed-light interferometers and quantum sensors (Level A; [D44-B76], [D44-B80]).

## 4.12 Gaussian beams and optical resonators

A paraxial Gaussian beam is fully described by its complex q-parameter,

1/q(z) = 1/R(z) − iλ/(π w(z)²),    q(z) = q₀ + z,

where R(z) is the wavefront radius of curvature and w(z) the 1/e² intensity radius. Propagation is q-parameter addition; the beam waist w₀ and Rayleigh range z_R = πw₀²/λ set the diffraction angle θ = λ/(πw₀) = w₀/z_R; the on-axis phase acquires the Gouy phase ψ(z) = arctan(z/z_R), a π shift across the focus that matters in interferometry and cavity mode matching (Level A; [D44-B59], [D44-B63]).

An optical resonator supports Hermite–Gaussian modes with free spectral range FSR = c/2L (linear cavity) or c/L (ring), mode linewidth (FWHM) Δν_cav = FSR/ℱ, and finesse

ℱ = π√R/(1 − R)    (identical mirrors, high-finesse limit),

with exact form ℱ = π(R₁R₂)^{1/4}/(1 − √(R₁R₂)) for unequal mirrors. The cavity Q = ν/Δν_cav = ℱ·ν/FSR. Light couples efficiently only if the input mode matches the cavity eigenmode — mode-matching efficiency η_mm is the squared overlap integral of the two field profiles; impedance matching (input-coupler transmission equal to total round-trip loss) maximizes on-resonance absorption (Level A; [D44-B59]).

For laser frequency stabilization, the Pound–Drever–Hall (PDH) method phase-modulates the laser at frequency Ω ≫ cavity linewidth, producing reflected sidebands that serve as a phase reference; the demodulated error signal is dispersive near resonance with a linear capture range of order the cavity linewidth and a slope (discriminator) set by the modulation depth and input power ([D44-B69]; Level A for the technique, Level B for engineering details). The coupling efficiency of an external beam into a cavity mode is quantified by the overlap integral η_mm = |∫E_in*E_cav dA|²/(∫|E_in|²dA·∫|E_cav|²dA), which equals 1 only for a perfectly matched Gaussian (same waist and wavefront curvature); for two Gaussians with waists w₁, w₂ and curvature mismatch the overlap is analytic and falls rapidly with mismatch, which is why mode-matching telescopes are standard cavity-injection optics (Level B; [D44-B59]). Impedance matching — choosing the input-mirror transmission equal to the sum of all other round-trip losses — maximizes the on-resonance intracavity power and the PDH error-signal slope (Level A; [D44-B69]). The self-heterodyne linewidth measurement sends the laser through an unbalanced Mach–Zehnder with delay τ_d; when the delay exceeds the coherence length L_coh ≈ c/(n_g πΔν) the two arms are mutually incoherent, the beat spectrum becomes the self-convolution of the laser spectrum, and for a Lorentzian line the measured HWHM recovers the laser FWHM Δν_L — with the caveat that 1/f technical noise broadens the apparent linewidth, so the method is reliable mainly for the white-FM floor (Level B; [D44-B62], [D44-B59]).

## 4.13 Ultrafast pulse math

A pulse is the Fourier pair of a spectrum and a spectral phase. Writing the field as E(t) = A(t) exp[i(ω₀t + φ(t))], the spectral amplitude is Ẽ(ω) = |Ẽ(ω)| exp[iΦ(ω)] with Φ(ω) = arg Ẽ(ω). The intensity FWHM Δt and spectral FWHM Δν obey the transform limit Δt·Δν ≥ K, with K ≈ 0.441 for a Gaussian pulse and K ≈ 0.315 for a sech² pulse — the minimum for a given spectrum; excess duration implies excess spectral phase (Level A; [D44-B62]).

The spectral phase is expanded about carrier frequency ω₀:

Φ(ω) = Φ₀ + Φ₁(ω − ω₀) + ½Φ₂(ω − ω₀)² + (1/6)Φ₃(ω − ω₀)³ + ⋯

Φ₁ is the group delay, Φ₂ = GDD the group-delay dispersion in s² (or fs²), Φ₃ the third-order dispersion. A linear spectral phase Φ₁ corresponds to a time shift; quadratic Φ₂ stretches the pulse (chirp) with instantaneous frequency sweeping linearly in time; higher orders distort the pulse asymmetrically. Pulse compressors (grating pairs, chirped mirrors) impose negative Φ₂ to cancel material dispersion; CPA stretches by ~10⁴–10⁵ before amplification and recompresses to the transform limit ([D44-B31], [D44-B62]; Level A).

The HHG cutoff follows from the three-step model: an electron tunnel-ionized at field maximum is accelerated by the laser field and returns with kinetic energy up to 3.17U_p, where the ponderomotive energy is

U_p = e²E₀²/(4m_eω²) = 9.33 × 10⁻¹⁴ · I[W·cm⁻²] · λ²[µm]  (in eV),

so the maximum photon energy is E_cut = I_p + 3.17U_p (I_p the ionization potential) (Level A; [D44-B82]).

**Worked Example D44-4.7 — HHG cutoff in argon at 800 nm.** For Ar (I_p = 15.76 eV) driven at λ = 800 nm (ℏω = 1.55 eV) with peak intensity I = 2 × 10¹⁴ W·cm⁻²:

U_p = 9.33 × 10⁻¹⁴ × (2 × 10¹⁴) × (0.8)² = 9.33 × 10⁻¹⁴ × 2 × 10¹⁴ × 0.64 ≈ 11.9 eV.

E_cut = 15.76 + 3.17 × 11.9 ≈ 53.5 eV → harmonic order ≈ 53.5/1.55 ≈ 34.5, i.e., the plateau extends to roughly the 34th–35th harmonic (~22 nm). Unit check: I in W/cm² × λ² in µm² × 10⁻¹⁴ gives eV by construction of the constant; E_cut in eV; harmonic order dimensionless. ✓ Above I ≈ 3 × 10¹⁴ W/cm² the argon medium ionizes too strongly (phase matching degrades) — the practical cutoff is set by both the single-atom law and macroscopic phase matching (Level B; [D44-B82]).

Two further quantities recur in ultrafast metrology. The carrier-envelope phase φ_CE = φ_carrier − φ_envelope is the offset between the pulse envelope peak and the nearest carrier maximum; for few-cycle pulses it controls the electric-field waveform and is stabilized by f–2f self-referencing using a frequency comb (Level A; [D44-B62], [D44-B82]). The group delay τ_g(ω) = dΦ/dω and its derivative GDD = d²Φ/dω² govern how a pulse stretches in a dispersive medium: a material of length L adds GDD_material ≈ (λ³/2πc²)·(d²n/dλ²)·L, which is why femtosecond systems require dispersion-managed optics (Level B; [D44-B62]).

## 4.14 Molecular-beam kinetics

The kinetic theory of molecular beams supplies the numbers that §3.7 cataloged qualitatively. For an effusive source at pressure p and temperature T issuing through aperture area A, the total flux is

Φ = pA / √(2π m k_B T)   [molecules·s⁻¹],

and the flux-weighted speed distribution is f(v) ∝ v³ exp(−mv²/2k_BT), peaked at v_p = √(3k_BT/m) — faster than the mean thermal speed because fast molecules strike the aperture more often (Level A; [D44-B64], [D44-B65]).

For a supersonic expansion the terminal speed is v_∞ = √(2γk_BT_seed/m) with γ the seed gas's heat-capacity ratio, and the speed ratio S = v_∞/Δv characterizes the longitudinal collimation — S ~ 10–40 for a good expansion versus S ~ 0.7 effusive. Seeding a heavy species in a light carrier gas (He, H₂) makes the heavy molecule adopt the carrier's terminal speed, which can be *lower* than its own thermal speed at T_seed — the standard route to slow molecular beams (Level A; worked example in §3.7, formulas here; [D44-B64], [D44-B65], [D44-B84]).

**Worked Example D44-4.8 — Effusion flux through a 100 µm orifice.** Argon at p = 1.0 bar = 10⁵ Pa, T = 300 K, m = 6.634 × 10⁻²⁶ kg, aperture diameter d = 100 µm → A = π(d/2)² = 7.85 × 10⁻⁹ m²:

Φ = (10⁵ × 7.85 × 10⁻⁹)/√(2π × 6.634 × 10⁻²⁶ × 1.381 × 10⁻²³ × 300)
  = 7.85 × 10⁻⁴ / √(1.727 × 10⁻⁴⁵)
  ≈ 7.85 × 10⁻⁴ / 4.156 × 10⁻²³
  ≈ 1.9 × 10¹⁹ molecules·s⁻¹.

Unit check: numerator Pa·m² = (J·m⁻³)·m² = J·m⁻¹ = kg·s⁻²; denominator √(kg·J·K⁻¹·K) = √(kg²·m²·s⁻²) = kg·m·s⁻¹; ratio = s⁻¹·(kg·s⁻²)/(kg·m·s⁻¹)?? More directly: pA has units of force (N = kg·m·s⁻²); √(mkT) has units √(kg·J) = kg·m·s⁻¹; N/(kg·m·s⁻¹) = s⁻¹. ✓ ~2 × 10¹⁹ atoms/s is a bright effusive source — the reason even effusive beams saturate detectors and require differential pumping (Level A).

## 4.15 STIRAP and coherent control

Stimulated Raman adiabatic passage transfers population between two ground states |1⟩ and |3⟩ of a Λ system (both coupled to an excited state |e⟩) without populating |e⟩. In the rotating frame at two-photon resonance the Hamiltonian in the {|1⟩, |3⟩} subspace has eigenstates

|D⟩ = (Ω₂|1⟩ − Ω₁|3⟩)/√(Ω₁² + Ω₂²)   (dark state, no excited component),
|B⟩ = (Ω₁|1⟩ + Ω₂|3⟩)/√(Ω₁² + Ω₂²)   (bright state).

If the Rabi frequencies Ω₁(t), Ω₂(t) are varied *slowly* compared with the bright–dark splitting Ω_eff = √(Ω₁² + Ω₂²) and in the counterintuitive order (Stokes pulse Ω₂ first, pump Ω₁ second), the system follows |D⟩ adiabatically: it begins as |1⟩ when Ω₂ ≫ Ω₁, rotates through the dark-state superposition as the pulses overlap, and ends as |3⟩ when Ω₁ ≫ Ω₂ — complete population transfer robust against pulse-area and timing errors (Level A; [D44-B55], [D44-B56], demonstrated for ultracold molecules in [D44-B24]). The adiabatic condition is |θ̇| ≪ Ω_eff with mixing angle θ = arctan(Ω₁/Ω₂); for Gaussian pulses of duration τ the maximum |θ̇| ~ π/τ, so Ω_eff τ ≫ 1 is the practical criterion (Level B; [D44-B37]). Real STIRAP adds two imperfections: single-photon detuning Δ_e from the excited state leaks a small bright-state/excited admixture of order (Ω_eff/Δ_e)², which decays by spontaneous emission — the efficiency ceiling is set by this loss, favoring large Δ_e but weaker Ω_eff for fixed laser power; and unequal Rabi frequencies leave a residual dark-state rotation error. The net transfer efficiency in state-of-the-art implementations exceeds 99% for molecules ([D44-B24]; Level A/B).

The two-level counterpart is the pulse-area theorem: on resonance, excitation probability after a pulse is P_e = sin²(θ/2) with area θ = ∫Ω(t)dt — a π pulse inverts, a 2π pulse returns, and errors in area translate directly into transfer errors. STIRAP trades this sensitivity for adiabatic robustness; the two techniques are complementary tools of coherent control (Level A; [D44-B55], [D44-B56]).

**Figure D44-4.1 — STIRAP pulse sequence and dark-state rotation (schematic).** Top panel: counterintuitive pulse ordering — the Stokes pulse Ω₂(t) (coupling |3⟩↔|e⟩) arrives first, the pump pulse Ω₁(t) (coupling |1⟩↔|e⟩) second, with partial overlap. Middle panel: the dark state |D⟩ = (Ω₂|1⟩ − Ω₁|3⟩)/√(Ω₁²+Ω₂²) rotates in the {|1⟩,|3⟩} plane from |1⟩ at early times to |3⟩ at late times; the system, prepared in |1⟩ and evolving adiabatically, remains in |D⟩ throughout. Bottom panel: excited-state population stays near zero — the signature of adiabatic passage versus the Rabi oscillations of a single resonant pulse. (To be rendered in Part 13 archive; description fixed here.)

## 4.16 Few-body physics parameterization

Low-energy collisions between neutral atoms are universal: at energies small compared with the interaction range, all details of the potential collapse into a single number, the s-wave scattering length a, defined through the effective-range expansion

k cot δ₀(k) = −1/a + ½ r_e k² + O(k⁴),

with δ₀ the s-wave phase shift, k the relative wave number and r_e the effective range (Level A; [D44-B77], [D44-B93]). The scattering cross section σ = 4πa²/(1 + k²a²) saturates at the unitarity bound σ_unit = 4π/k² when |a| → ∞ — the "unitary limit" in which the gas becomes scale-invariant and its properties depend only on density and temperature (Level A; [D44-B77]).

A magnetic Feshbach resonance tunes a through the relation a(B) = a_bg(1 − ΔB/(B − B₀)), diverging at B = B₀ where a bound state crosses the scattering threshold; sweeping B through the resonance connects the BCS and BEC regimes of a Fermi gas (the BCS–BEC crossover) and turns interactions on and off in bosonic gases (Level A; [D44-B23], [D44-B77]).

Three-body physics adds a second universal constant: when |a| exceeds the range of the two-body potential, Efimov trimers appear with a geometric spectrum — consecutive trimer binding energies and sizes differ by a universal factor e^{π/s₀}, where s₀ ≈ 1.006 for identical bosons, giving e^{π/s₀} ≈ 22.7 (Level A; [D44-B77], [D44-B93]). Three-body recombination into deeply bound dimers scales as a⁴ in the small-a regime (the "a⁴ law" of Efimov physics) and saturates near unitarity at a rate set only by the three-body parameter — the recombination minima and maxima as a function of a encode Efimov physics and are among the cleanest few-body observables in AMO (Level B; [D44-B77]). The same parameterization underlies the Tan relations for the unitary Fermi gas, which express the system's energy, pressure and momentum distribution through a single contact parameter C ∝ n^{4/3} — the few-body input to many-body thermodynamics (Level B; theory treated in D20/D26 territory, [D44-B77], [D44-B93]).

## 4.17 Numerical methods for AMO experiments

The equations of AMO physics are rarely solved analytically beyond the working formulas above; the bridge is numerical simulation, treated formally in D42. The hierarchy used in practice: (i) rate-equation and optical-Bloch-equation simulations of laser–atom dynamics (millions of atoms as an ensemble, jumps as rate processes); (ii) wavefunction methods — split-operator Fourier propagation for single-particle dynamics, matrix-product states for 1D lattice gases; (iii) master-equation integration of the Lindblad equation ρ̇ = −(i/ℏ)[H, ρ] + Σ_k (L_k ρ L_k† − ½{L_k†L_k, ρ}) for open quantum systems, feasible only for small Hilbert spaces; (iv) Monte Carlo wavefunction (quantum trajectory) methods, which unravel the master equation into stochastic pure-state evolutions with quantum jumps — each trajectory reproduces an individual experimental run, and averaging recovers the density matrix (Level A for the methods' existence and use; [D44-B56], [D44-B37]). Classical trajectory methods (Boltzmann/ DSMC) handle the thermal-beam and plasma regimes where quantum statistics are unimportant (Level B; [D44-B42] pointer). The choice of method is dictated by entanglement growth and system size, not by the physics alone — a point deferred to D42's formal treatment.

*Part 4 is now complete. The carried flag from §4.3 — the schematic Doppler damping coefficient α — is scheduled for rigorous treatment in §5.3 of Part 5, where the full optical-Bloch-equation derivation of the scattering force is cataloged with its validity domain.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        44 — Atomic, Molecular and Optical Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D44
CURRENT PART:          4 COMPLETE; Parts 1–4 done
CURRENT CHAPTER:       Part 4 §§4.5–4.17 complete (§4.5–4.17 subsections;
                       Part 4 now finished)
COMPLETED SECTIONS:    Part 4 §§4.5–4.17 (evaporative cooling scaling laws;
                       optical dipole trap U_dip/Gaussian beam/trap frequencies/
                       scattering heating; optical lattice V₀ sin²(kx)/J,U tight-binding;
                       frequency comb ν_n = n f_rep + f_ceo/self-referencing/inversion;
                       Allan deviation σ_y²(τ)/noise slopes; interferometer phase
                       k_eff·a·T²/Sagnac/Coriolis/vibration; detection statistics
                       Poisson/Cramér–Rao/QFI; Gaussian q-parameter/finesse/PDH/
                       self-heterodyne; ultrafast transform limit/GDD/CPA/HHG cutoff;
                       molecular-beam effusion/flux-weighted speeds/supersonic/seeding;
                       STIRAP dark state/pulse-area theorem; few-body a,r_e,Efimov;
                       numerical methods pointer to D42)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.1–5.16 (equation catalog, ~8,250 w — likely needs
                       splitting into two installments: §§5.1–5.8 and §§5.9–5.16);
                       Parts 6–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,071 this installment (true wc -w count);
                       cumulative = 23,052 (prior installments, wc -w) + 7,071 = 30,123
SOURCES CONSULTED:     [D44-B14–B15, B19–B24, B30–B35, B38, B42, B49–B51, B53,
                       B55–B62, B64–B66, B69–B79, B80, B82–B84, B88–B93] — primary
                       papers, textbooks, reviews, metrology standards
EQUATIONS DOCUMENTED:  η_evap = U/k_BT; ρ_ps = nλ_dB³; γ_el = nσv̄ ∝ NT⁻¹;
                       U_dip = −(3πc²/2ω₀³)(Γ/Δ)I; Gaussian I(r,z); ω_r, ω_z trap
                       frequencies; dT/dt ≈ (4E_r/3k_B)R_sc;
                       V(x) = V₀ sin²(kx); J tight-binding; U Hubbard; ε(q) = −2Jcos(qa);
                       ν_n = n f_rep + f_ceo; ν_opt = n f_rep + f_ceo + f_b;
                       σ_y²(τ) = ½⟨(ȳ_{k+1}−ȳ_k)²⟩; φ_AI = k_eff·a·T²;
                       φ_Cor = 2k_eff·(Ω×v)T²; φ_Sagnac = 4πΩ·A/(λ_dB c);
                       δφ ≥ 1/(C√N); 1/q = 1/R − iλ/(πw²); FSR = c/2L;
                       ℱ = π√R/(1−R); Δν_cav = FSR/ℱ; PDH error signal;
                       L_coh ≈ c/(n_g πΔν); Δt·Δν ≥ K; Φ(ω) Taylor/GDD;
                       U_p = 9.33e-14 I λ² eV; E_cut = I_p + 3.17U_p;
                       Φ = pA/√(2πmk_BT); f(v) ∝ v³e^{−mv²/2kT};
                       dark state |D⟩; pulse-area P_e = sin²(θ/2);
                       k cot δ₀ = −1/a + ½r_e k²; a(B) Feshbach;
                       Efimov e^{π/s₀} ≈ 22.7
WORKED EXAMPLES:       D44-4.3 (¹⁰⁶⁴ nm dipole trap, ⁸⁷Rb, P=10 W, w₀=30 µm:
                       U₀≈0.91 mK·k_B, ν_r≈3.1 kHz, ν_z≈25 Hz, R_sc≈3 s⁻¹,
                       heating≈0.7 µK/s); D44-4.4 (¹⁰⁶⁴ nm lattice V₀=10E_r:
                       J/h≈46 Hz, U/h≈570 Hz, U/J≈12.4 → superfluid);
                       D44-4.5 (comb inversion: 429.228057654 THz from
                       n=1,716,912, f_rep=250 MHz, f_ceo=20 MHz, f_b=+37.654 MHz);
                       D44-4.6 (atom gravimeter: φ≈3.95e5 rad at T=50 ms,
                       δg≈8 µGal/shot at N=10⁶, C=0.3); D44-4.7 (HHG cutoff in Ar
                       at 800 nm, I=2e14 W/cm²: U_p≈11.9 eV, E_cut≈53.5 eV,
                       ~34th harmonic); D44-4.8 (effusion flux: ~1.9e19 s⁻¹
                       through 100 µm orifice at 1 bar Ar, 300 K)
FIGURES:               D44-4.1 STIRAP pulse sequence & dark-state rotation
                       (schematic, description fixed)
IMPORTANT CONCEPTS ESTABLISHED: evaporation truncation η_evap, runaway vs
                       non-runaway, PSD growth ρ_ps ∝ NT⁻³; dipole-trap AC Stark
                       shift, Gaussian beam optics, trap frequencies, scattering
                       heating; optical lattice Bloch bands, tight-binding J,
                       Hubbard U, Mott criterion U/J≈29–30; comb self-referencing
                       (f–2f), absolute frequency inversion; Allan deviation
                       slopes & dead time/Dick effect; Mach–Zehnder AI phase,
                       Coriolis/Sagnac, vibration filter; Poisson statistics,
                       Cramér–Rao, QFI/Heisenberg; q-parameter, Gouy phase,
                       finesse/Q, PDH, self-heterodyne; transform limit, GDD,
                       CPA, HHG cutoff; effusion flux, flux-weighted speeds,
                       seeding; STIRAP dark state, adiabatic condition, pulse-area
                       theorem; scattering length, effective range, unitarity,
                       Feshbach tuning, Efimov scaling
CROSS-REFERENCES CREATED: D15 (quantum-optics theory), D20 (master equation,
                       few-body), D24 (entanglement metrology), D26/D29 (Hubbard,
                       BCS–BEC), D30 (Feshbach few-body), D35 (Sagnac/gyroscopy),
                       D41 (generic method), D42 (numerical methods), D04
                       (metrology standards)
UNRESOLVED RESEARCH QUESTIONS: 2024–2025 Nobel Prizes still not tabulated (B91
                       covers 1922–2023; pending archive verification before
                       Part 13 timeline); I_sat ≈ 3.6 mW/cm² for ⁸⁷Rb D₂ remains
                       Level B pending check against [D44-B54]; §4.3 damping
                       coefficient α still schematic — MUST be made rigorous in
                       §5.3 (Part 5) where the full Doppler-cooling derivation is
                       cataloged; modern bounds on photon mass / short-range
                       gravity / α̇/α flagged Level B — restate at Part 15;
                       quantum-illumination advantage claims remain debated
KNOWN ERRORS REQUIRING REVIEW: none new; §4.3 flag carried forward
EXACT NEXT GENERATION TASK: Write PHYS-D44-Inst-05.md covering Part 5
                       Fundamental Laws, Principles & Equations §§5.1–5.16
                       (~8,250 w; split into §§5.1–5.8 and §§5.9–5.16 if needed —
                       record actual split in next continuity record). §5.3 must
                       contain the rigorous Doppler-force derivation fixing the
                       §4.3 schematic α. Part 5 includes the equation catalog
                       table (§5.16) with symbols, units, validity domains.
```

*(End of Installment 4. Part 4 complete; Parts 5–15 pending.)*
