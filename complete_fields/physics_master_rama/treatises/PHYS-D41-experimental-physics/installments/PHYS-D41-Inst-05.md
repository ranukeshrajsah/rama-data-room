---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-05.md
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
actual_word_count: "5,160 (this installment; cumulative 36,419 in continuity record)"
completion_status: "IN PROGRESS — Installment 5 (of 11 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Probability/distributions/estimation (Part 4 §§4.1–4.6);"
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
ACTUAL WORD COUNT:      5,160 (this installment; cumulative 36,419 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 11 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Probability/distributions/estimation (Part 4 §§4.1–4.6);
                        noise theory and ENC (Part 4 §4.9, Part 5 §5.1);
                        interaction physics (Part 5 §5.3); semiconductor device
                        physics at introductory level (D13 boundary)
PRIMARY SUBJECTS:       Semiconductor detector equations (depletion, leakage,
                        collection, trapping); gas detector equations (drift,
                        diffusion, Townsend multiplication); scintillator equations
                        (light yield, decay, Birks quenching, resolution); photodetector
                        equations (PMT dynode chain, QE, SiPM, APD); tracking
                        equations (curvature, multiple scattering, extrapolation);
                        calorimeter equations (sampling fraction, resolution terms)
RELATED DOMAINS:        PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D18, PHYS-D20,
                        PHYS-D23, PHYS-D26, PHYS-D27, PHYS-D29, PHYS-D40, PHYS-D42,
                        PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Electrostatics (Poisson equation), semiconductor band
                        structure (qualitative), stochastic processes, least-squares
                        resolution scaling
EXPERIMENTAL REQUIREMENTS: This is the experimental-methods treatise; domain
                        experiments are cited, not re-performed
PRIMARY SOURCES:        Knoll Radiation Detection and Measurement; Green Physics
                        of Particle Detectors; Spieler Semiconductor Detector
                        Systems; Grupen & Shwartz Particle Detectors; Blum & Riegler
                        Drift Chambers; Nygren TPC (1974); Boyle & Smith CCD (1970);
                        Gol'tsman SNSPD (2001); Irwin TES (1995)
SECONDARY SOURCES:      Leo Techniques for Nuclear and Particle Physics; Bock
                        Particle Detector Briefs; Kolanoski & Wermes; Tavernier;
                        Fernow; Ferbel; Perkins HEP intro; PDG reviews; CODATA
KNOWN LIMITATIONS:      Installments 6–11 pending; Part 5 §§5.10–5.14 incomplete;
                        semiconductor-microstrip primary source pagination
                        unverified (B24 flagged — not cited); detector-specific
                        parameter values (W_pair, light yields, Birks constants,
                        μτ products) are typical-class Level B/C values, not
                        instrument-cited measurements; Part-5 equation catalog
                        (§5.14) not yet assembled
NEXT INSTALLMENT:       PHYS-D41-Inst-06.md (Part 5 §§5.10–5.14 if length permits:
                        beam equations, vacuum equations, cryogenics equations,
                        statistical equations, equation catalog table; else begin
                        Part 6 theoretical frameworks per continuity record)
```

**Installment:** 05 · **Parts covered:** Part 5 §§5.4–5.9 (semiconductor, gas, scintillator, photodetector, tracking, and calorimeter equations — detector-physics equation catalog continued) · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Fundamental equations (Poisson depletion, Schottky statistics, stochastic resolution, multiple-scattering formula) are Level A/B results; detector-material constants and performance values are typical-class Level B/C unless a primary source is cited. The silicon-microstrip primary source [D41-B24] remains deliberately uncited — pagination unverified.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (continued)

Installment 04 established the Part-5 protocol and treated the generic signal chain (§5.1), the quantization/sampling mathematics (§5.2), and the interaction physics that creates every signal (§5.3). This installment catalogs the *detector-side* response equations: how each major detector family converts deposited energy into a measurable charge, light, or track. Each subsection follows the §5 protocol — name, expression, symbols, units, meaning, assumptions, validity, and cross-references. Detector-level phenomenology (noise sources in detail, operational practice) defers to Part 7; device physics depth defers to D13/D27; these equations are stated at the level an experimentalist needs to design, predict, and debug a measurement.

## 5.4 Semiconductor detector equations: depletion, leakage, charge collection, trapping

Semiconductor detectors (silicon strips/pixels, HPGe coaxials and planar, CdZnTe, diamond) exploit a reverse-biased p–n junction: the depleted region has no free carriers, so an ionizing particle's electron–hole pairs drift in the applied field without recombination, and the induced charge is collected on electrodes. The governing equations are electrostatics plus semiconductor transport.

**Depletion width.** For a one-sided p⁺–n junction with uniform donor density N_D (cm⁻³), solving Poisson's equation across the space-charge region gives the depletion width

W = √[ 2 ε_s (V_bi + V_R) / (q N_D) ],

where ε_s is the semiconductor permittivity (Si: 11.7ε₀ = 1.04×10⁻¹² F/cm), V_bi the built-in potential (~0.7 V for Si at 300 K, ~0.3–1 V depending on doping — Level B), V_R the applied reverse bias, q = 1.602×10⁻¹⁹ C, and N_D in cm⁻³. W scales as √V_R/√N_D: doubling the bias widens depletion by √2; heavier doping requires proportionally more voltage. For a *fully depleted* detector of thickness d, the required bias follows by inverting:

V_fd ≈ q N_D d² / (2 ε_s)   (neglecting V_bi),

which is why HPGe detectors (low N ~ 10⁹–10¹⁰ cm⁻³ achievable by zone refining) need only ~3–5 kV for ~1 cm crystals while silicon detectors (N ~ 10¹¹–10¹³ cm⁻³) need ~100–600 V for ~300 μm — Level B typical-class values (Green [D41-B36], Spieler [D41-B34], Knoll [D41-B29]).

**Electric field profile.** Inside the depletion region the field is triangular, maximum at the junction: E_max = 2(V_bi + V_R)/W, falling linearly to zero at the depletion edge for an abrupt one-sided junction. The field — not just the width — sets drift velocity and charge-collection speed; the two trade against each other since raising V_R raises both W and E_max (Level B).

**Leakage current.** The residual current through a reverse-biased detector has bulk (generation in the depleted volume) and surface components. Bulk generation current scales roughly with depleted volume and temperature: I_leak ∝ W·A·n_i(T)·(generation factors), where n_i is the intrinsic carrier density — this is why HPGe and Si detectors are cooled: n_i falls ~exponentially with T, and leakage shot noise (∝ √I_leak, §4.9) and bulk-trapping effects both improve. Surface leakage is often dominant in practice and is controlled by passivation and guard rings rather than by physics of the bulk (Level B; Spieler [D41-B34]).

**Charge collection and the weighting field.** A particle creating N_eh = E_dep/W_pair electron–hole pairs (W_pair = mean energy per pair: 3.6 eV in Si at 300 K, 2.96 eV in Ge at 77 K, ~4.2 eV in CdZnTe — Level B typical values; the Fano factor F ~ 0.1–0.15 for Si/Ge modifies the pair-number variance, N_var = F·N_eh, Level A as defined in §5.6 context) induces charge on the readout electrode equal to the *Ramo* weighted charge: Q_coll = e·Σ_i ΔV_i where ΔV_i are the weighting-potential changes of each drifting carrier. For a fully depleted planar detector, the simple limit is Q_coll ≈ e·N_eh·η_coll with collection efficiency η_coll → 1 for uniform fields and full depletion. Incomplete charge collection occurs when carriers trap or when the field is nonuniform near the depletion edge — hence the *weighting field* formalism (Shockley–Ramo theorem, Level A) which replaces naive "all charge on the collecting electrode" reasoning; it matters enormously in segmented detectors where induced signals appear on electrodes the carriers never reach (Level B; Green [D41-B36]).

**Trapping.** Carriers have finite trapping times τ_n, τ_p set by crystal defects; the *μτ product* (mobility × trapping time, cm²/V) is the figure of merit — drift length before trapping is L_drift = μτ·E. Charge deficit after drift distance d is described by the Hecht equation,

Q(d)/Q₀ = (μτE/d)·[1 − exp(−d/(μτE))],

which tends to 1 for d ≪ μτE (full collection) and falls as μτE/d for long drift distances — the reason thick CdZnTe and large Si detectors show position-dependent charge deficits ("hole trapping" is the classic problem in compound semiconductors, Level B; Green [D41-B36], Knoll [D41-B29]). Mitigations: small-pixel/strip geometries (short drift), weighting-field design, cooling (τ rises as detrapping freezes out — actually trapping generally *worsens* at low T for some defects; the trade-off is detector-dependent, Level C), and digital pulse-shape correction (Level B practice).

**Worked Example 5.1 — depletion, full-depletion voltage, and collected charge for a silicon detector.** *Given:* an n-type silicon detector, N_D = 1.0×10¹² cm⁻³, thickness d = 300 μm = 0.030 cm, operated at V_R = 500 V reverse bias; a 5.5 MeV α particle deposits its full energy uniformly. Material constants: ε_s = 11.7ε₀ = 1.036×10⁻¹² F/cm; W_pair = 3.6 eV; assume V_bi = 0.7 V, η_coll ≈ 1.

*(a) Depletion width.* W = √[2·(1.036×10⁻¹² F/cm)·(500.7 V)/(1.602×10⁻¹⁹ C·1.0×10¹² cm⁻³)].
Numerator: 2×1.036×10⁻¹²×500.7 = 1.037×10⁻⁹ (units F·V/cm = C/cm).
Denominator: 1.602×10⁻⁷ C/cm³.
W = √(6.475×10⁻³ cm²) = 0.0805 cm ≈ 805 μm > d = 300 μm → fully depleted with margin. ✓

*(b) Full-depletion check.* V_fd = qN_Dd²/(2ε_s) = (1.602×10⁻⁷ C/cm³)(9.0×10⁻⁴ cm²)/(2.072×10⁻¹² F/cm) = 1.442×10⁻¹⁰/2.072×10⁻¹² ≈ 69.6 V. Operating at 500 V is ~7× V_fd — comfortably over-depleted; excess voltage widens the field but adds little width once W ≥ d (the extra bias drops across the undepleted boundary conditions; in a fully depleted detector further voltage increases E field, not W). ✓ (Level B parameter values; algebra Level A.)

*(c) Collected charge.* N_eh = E_dep/W_pair = 5.5×10⁶ eV / 3.6 eV = 1.53×10⁶ e–h pairs. Q = N_eh·e = 1.53×10⁶ × 1.602×10⁻¹⁹ C = 2.45×10⁻¹³ C ≈ 245 fC ≈ 1.53×10⁶ electrons.

Unit check: eV/eV dimensionless pair count; N_eh·e has units C. ✓ Noise context: with ENC ≈ 500 e⁻ rms (§4.9), the SNR ≈ 3000 — the charge signal is enormous compared to electronics noise; the *energy resolution* of a Si detector is instead limited by Fano statistics, σ_E/E ≈ √(F·W_pair/E_dep) = √(0.12×3.6/5.5×10⁶) ≈ 2.8×10⁻⁴ ≈ 0.028% — the celebrated sub-keV resolution of HPGe/Si spectroscopy, here demonstrated for Si. (Fano F ≈ 0.1–0.15 Level B; result Level A given inputs.)

**Figure 5.1 — Anatomy of charge collection in a depleted semiconductor detector.** A cross-sectional schematic (not to scale) showing: (left) the p⁺–n⁺ junction with applied reverse bias V_R; the triangular electric-field profile E(x) peaking at the junction and falling to zero at the depletion edge W; (center) a particle track depositing energy along its path, creating electron–hole pairs at rate dN_eh/dx = (dE/dx)/W_pair; (right) the two carrier populations drifting in opposite directions — electrons toward the n-side, holes toward the p-side — with drift lengths ℓ_n = μ_nτ_nE and ℓ_p = μ_pτ_pE marked against the device thickness d; a callout shows the weighting-field/potential diagram indicating that induced charge appears on *all* electrodes proportionally to weighting-potential change (Shockley–Ramo), not only on the collecting electrode. The figure encodes the §5.4 logic: W sets the active volume (§5.4 first equation), E sets drift speed and trapping survival (§5.4 trapping), and the weighting field determines what the electronics actually see (§5.4 collection). Cross-references: ENC noise budget in §4.9; drift/diffusion analogues in gas detectors §5.5; segmentation and clustering in Part 7 §7.3.

## 5.5 Gas detector equations: drift, diffusion, Townsend multiplication

Gas-filled detectors (ionization chambers, proportional counters, Geiger–Müller tubes, drift chambers) convert ionization into current or avalanche charge. Three transport processes govern them: drift in the field, diffusion broadening the cloud, and avalanche multiplication near the anode.

**Drift velocity.** Ions and electrons move with field-dependent drift velocities v_d = μE in the linear regime, saturating at high field when energy gain between collisions balances losses. Electrons reach v_d ~ 10⁵–10⁶ m/s (field-dependent, ~cm/μs scale); positive ions drift ~10³ times slower — the classic asymmetry that makes electron signals fast and ion signals slow (Level B; Blum & Riegler [D41-B37], Knoll [D41-B29]). In argon–methane mixtures the drift velocity peaks near a few cm/μs at moderate fields and is a strong function of gas composition — the reason drift-chamber gas recipes are specified to percent-level mixtures (Level B).

**Diffusion.** While drifting, carriers random-walk: after time t the transverse spread is σ_x = √(2D_T·t) and longitudinal σ_z = √(2D_L·t), with D_T, D_L the transverse/longitudude diffusion coefficients. The ratio D_T/D_L is near unity for thermal motion but modified by field heating of electrons; because drift time t = L/v_d, diffusion maps spatially onto *time* spread σ_t = σ_x/v_d — the fundamental limit on drift-chamber spatial resolution along the drift direction (Level A/B; the TPC of Nygren [D41-B23] exists precisely because minimizing diffusion — long drift, low field, heavy gas — maximizes 3D point precision; Blum & Riegler [D41-B37]).

**W-value and primary ionization.** The mean energy per ion pair in gases is nearly constant across particle types: W ≈ 26–30 eV for common counting gases (Ar ≈ 26 eV, CH₄ ≈ 27–28 eV — Level B typical values). A minimum-ionizing particle loses ~2 MeV·cm²/g (§5.3); in argon at STP (ρ = 1.78 mg/cm³) this yields ~30–40 primary pairs per cm of track — the reason primary ionization alone is a weak signal and avalanche gain is essential for single-particle detection (Level B).

**Townsend multiplication.** In the high field near a thin anode wire, electrons gain enough energy between collisions to ionize additional atoms. The first Townsend coefficient α(E) [cm⁻¹] is the mean number of ionizing collisions per unit path length; the gain over avalanche length d is, in the simplest single-parameter form,

M = exp(α·d),

(the first Townsend approximation; the full expression includes ion feedback and secondary emission, M = exp[(α−η)d]/[1−γ(e^{αd}−1)] with η the attachment coefficient and γ the cathode secondary-emission coefficient — Level A/B standard form, Knoll [D41-B29], Grupen & Shwartz [D41-B31]). Proportional counters operate at M ~ 10²–10⁴ where output charge ∝ primary ionization (energy measurement); Geiger–Müller operation at M ~ 10⁸–10⁹ produces a saturated discharge independent of primary count (counting only); the transition between them is the proportional limit. Gain stability requires careful gas choice — electronegative contaminants (O₂, H₂O at ppm levels) attach electrons and destroy gain, which is why sealed counters are baked and flow counters use purified gas (Level B practice).

## 5.6 Scintillator equations: light yield, decay, Birks quenching, resolution

Scintillation detectors convert deposited energy to *light*, then to charge via photodetectors (§5.7). The relevant equations connect dE/dx to photon yield and photon statistics to energy resolution.

**Light yield and decay.** The scintillation photon yield L [photons/MeV] is approximately proportional to deposited energy for electrons and minimum-ionizing particles, but with two complications: (a) the emission is *time-structured* — exponential decay components with time constants τ_i (NaI(Tl): ~230 ns dominant; CsI(Tl): ~1 μs; fast plastics: ~2–3 ns; LSO/LYSO: ~40 ns — Level B typical values, Knoll [D41-B29], Bock [D41-B32]) — and the decay-time differences enable pulse-shape discrimination between particle types (a real experimental technique, Level B); (b) the yield is *not perfectly proportional* — the light output per unit energy varies with dE/dx, which sets the practical energy-resolution floor below the photoelectron-statistics limit (Level B).

**Birks' law — quenching.** The empirical relation for light yield per unit path length is

dL/dx = S·(dE/dx) / [1 + k_B·(dE/dx)],

where S is the absolute scintillation efficiency and k_B the Birks constant [g/(MeV·cm²)] (Level B phenomenological law — it fits data but is not derived from first principles; k_B ~ 0.01–0.02 g/(MeV·cm²) for many inorganic scintillators, higher for organics — typical-class values, Level C for any specific material without a cited measurement). Consequences: heavily ionizing particles (protons, α's, slow ions) have dE/dx tens to hundreds of times the MIP value, so their light yield per unit energy is *quenched* — an α depositing 5 MeV produces far fewer photons than a 5 MeV electron. This is simultaneously a problem (nonlinearity, particle-ID confusion) and a feature (α/β discrimination, neutron-gamma discrimination via pulse shape and quenching differences — Level B practice).

**Stochastic energy resolution.** For a scintillation detector, the energy resolution is dominated by the finite number of photoelectrons N_pe at the readout:

σ_E/E ≈ 1/√N_pe = √[ W_eff / (E·N_ph) ]-type scaling — more precisely σ_E/E ≈ √(1/N_pe) with N_pe = E·Y·ε_coll·QE,

where Y is the photon yield (photons/MeV), ε_coll the optical collection efficiency, QE the photodetector quantum efficiency (§5.7). For NaI(Tl), Y ≈ 38 photons/keV = 3.8×10⁴/MeV; with ε_coll·QE ≈ 0.15–0.20 the photoelectron yield is ~6–8×10³/MeV, giving a photoelectron-limited σ_E/E ≈ 1.2% at 1 MeV — yet real NaI(Tl) resolution is ~6%/√E(MeV), dominated instead by nonproportionality, PMT-to-PMT gain variation, and intrinsic light-yield fluctuations (Level B; the canonical parametrization σ_E/E = a/√E ⊕ b ⊕ c/E is developed in §5.9). The practical point: photoelectron statistics set a *floor*, and reaching it requires photon transport optimization (reflectors, light guides, photodetector coverage) that is half the design problem (Level B).

**Worked check (inline) — NaI(Tl) at 1 MeV.** N_pe ≈ (3.8×10⁴ ph/MeV)(0.18 collection×QE product) ≈ 6.8×10³ photoelectrons → σ_stat = 1/√6800 ≈ 1.2%. Real ≈ 6% → non-photoelectron terms dominate by ~5×; a detector quoted at "statistical limit" would be misdesigned. (Level B typical-class values; the inequality is the physics lesson.)

## 5.7 Photodetector equations: PMT dynode chain, quantum efficiency, SiPM, APD

Scintillation and Čerenkov light must be converted to charge; the devices span vacuum tubes to superconducting nanowires, and each has a distinct gain equation.

**Photomultiplier tube (PMT) gain.** A photocathode emits photoelectrons with quantum efficiency QE [electrons/photon, typically 15–30% in the visible — Level B typical], which are multiplied by n dynode stages each with secondary-emission gain δ: total gain

G_PMT = δⁿ ≈ (10 stages × δ≈4) → G ~ 4×10⁶,

with typical operating gains 10⁵–10⁷. The output charge per photoelectron is Q = G·e ~ 1–10 pC — large enough that downstream electronics see a strong signal, at the cost of high voltage (~1–2 kV), magnetic-field sensitivity (requires mu-metal shielding near magnets — Level B practice), and dynode-chain excess noise. The *excess noise factor* of the dynode statistics adds ~10–20% to the photoelectron variance (Level C; detailed PMT statistics in Knoll [D41-B29], Grupen & Shwartz [D41-B31]).

**Quantum efficiency and the detection chain.** The full photon-to-electron efficiency is ε = QE·ε_coll·(1 − R_optics), with Fresnel losses, window transmission, and light-guide efficiency folded into ε_coll; a well-designed scintillator-PMT system achieves overall ε ~ 10–20% (Level B). The photon *statistics* remain Poissonian to the extent the photocathode emission is independent — PMTs preserve single-photoelectron resolution poorly (each dynode stage smears the single-electron pulse), which is why photon-counting PMTs need special low-gain or charge-integration operation (Level B).

**Avalanche photodiode (APD).** A reverse-biased p–n junction with gain M = exp(α·d) analogously to §5.5 but in solid state, with M typically 10–200 (lower than PMTs because the larger active area and capacitance limit operating field; higher-voltage "Geiger-mode" APDs exist but see below). APD excess noise is *worse* than a PMT's per unit gain because impact ionization has intrinsic randomness — McIntyre's theory gives an excess noise factor F(M) that grows with M (empirically F ~ M^x with x ~ 0.3–0.5 depending on ionization coefficient ratio — Level B/C; detailed device physics → D13/D27). APDs win where magnetic fields, compactness, or UV sensitivity matter (Level B).

**SiPM (silicon photomultiplier).** An array of ~10³–10⁴ independent microcells (apertures ~20–100 μm), each a Geiger-mode APD: a single photon triggers a self-sustaining avalanche of gain M_cell ~ 10⁵–10⁶ until quenching (passive quench resistor or active circuit) resets it. The array output is Q = N_fired·M_cell·e — the number of fired cells N_fired follows binomial/Poisson statistics with *cross-talk* (optical and electrical coupling can fire neighboring cells, effectively increasing gain variance — excess noise factor typically 1.1–1.3 — Level B; Gol'tsman [D41-B27], Natarajan review [D41-B28]). Advantages over PMTs: single-photon resolution (counting cells), insensitivity to magnetic fields, compactness, low voltage (~30–60 V); disadvantages: higher dark count rate (DCR ~ 10⁴–10⁶ Hz/mm² — Level B typical, strongly temperature-dependent), limited dynamic range (cell saturation at high photon flux — the onset of nonlinearity), and afterpulsing (§3.7). SiPMs have largely displaced PMTs in modern calorimetry and neutrino experiments (Level B; Part 7 §7.5).

## 5.8 Tracking equations: curvature, multiple scattering, extrapolation

Tracking detectors measure *momentum* via the curvature of a charged particle's path in a magnetic field — a purely geometric measurement whose resolution is limited by hit precision, multiple scattering, and field knowledge.

**Curvature and momentum.** A relativistic charged particle in a uniform field B moves on a helix; projected transverse to B, the radius is R = p_T/(0.3·B) with p_T in GeV/c, B in tesla, R in meters (Level A; the 0.3 = c/10⁹ in consistent units). Equivalently the sagitta of a chord of length L is s ≈ 0.3·B·L²/(8·p_T) — the deviation of the track midpoint from the straight chord. Momentum resolution from N equally-spaced precise hits scales as σ_p/p ≈ (8·p_T·σ_hit·√(12/N)·const)/(0.3·B·L²)-type expressions; the canonical scaling is

σ(1/p_T) ∝ σ_point/(0.3·B·L²),   so   σ_p/p ∝ p_T·σ_point/(B·L²),

i.e., resolution degrades *linearly* with momentum, inversely with field and with the square of lever arm — which is why collider trackers are large, in strong solenoidal fields, and why extrapolating to the interaction point (IP) costs resolution ∝ distance² (Level A scaling; Blum & Riegler [D41-B37], Green [D41-B36], Perkins [D41-B44]).

**Multiple scattering — the floor.** No amount of hit precision beats the random Coulomb scattering of the particle itself. The Highland/Rossi–Greisen formula gives the projected angular spread after traversing a thickness x:

θ₀ = (13.6 MeV/(β·p·c))·√(x/X₀)·[1 + 0.038·ln(x/X₀)],

with p in MeV/c, x/X₀ the thickness in radiation lengths (§5.3 defined X₀), β = v/c — Level A/B standard form (PDG [D41-B54]; the 13.6 MeV constant absorbs material-dependent logarithmic corrections). Key scalings: θ₀ ∝ 1/p — low-momentum tracks scatter *more*, not less; and θ₀ ∝ √(x/X₀) — minimizing material budget (thin sensors, light supports, gas rather than solid where possible) directly improves momentum resolution. For a 1 GeV pion traversing 1% X₀: θ₀ ≈ 13.6 MeV/(1000 MeV)·√0.01·(1+0.038·ln0.01) ≈ 0.0136·0.1·(1−0.175) ≈ 1.1 mrad — order-of-magnitude Level B consistent with typical tracker specifications. Multiple scattering dominates low-p resolution and sets the minimum usable momentum; it is also why vertex detectors must be thin and close to the IP (Level B design logic).

**Extrapolation and vertexing.** To find the production vertex, hits are extrapolated backward through the field to a common point; the extrapolation uncertainty grows roughly as σ_vertex ∝ σ_hit·(lever ratio) with material between the innermost layer and the IP adding scattering terms in quadrature. Impact-parameter resolution σ_d0 ≈ σ_point ⊕ (material term ∝ θ₀·distance) — the competing demands of *closeness to the IP* (small extrapolation lever) and *minimal material* (small scattering) define vertex-detector design (Level B; silicon vertex detectors → D27 boundary).

**Numerical illustration.** For p_T = 1 GeV/c, B = 2 T, lever arm L = 1 m, hit precision σ_point = 100 μm: R = 1/(0.3·2) = 1.67 m; sagitta over the full lever s ≈ 0.3·2·1²/(8·1) = 0.075 m... (the chord approximation s = L²/8R fails when L ≳ R — a 1 m chord in a 1.67 m radius circle subtends ~34°, where the exact sagitta s = R(1−cos(L/2R)) = 1.67(1−cos0.3) ≈ 0.0745 m — consistent). σ_p/p ≈ σ_s/s with σ_s ~ 2–3×σ_point/√N_eff ~ 300 μm gives ~0.4% — and multiple scattering over the track's material budget typically contributes comparably at 1 GeV. (Level B typical-class numbers; formula Level A.)

## 5.9 Calorimeter equations: sampling fraction, resolution terms

Calorimeters measure energy by *total absorption* — initiating an electromagnetic or hadronic shower and integrating the deposited signal — rather than by sampling a track. Their resolution law is the most-used empirical equation in collider physics:

σ_E/E = a/√E ⊕ b ⊕ c/E,

with E in GeV, a [√GeV] the *stochastic* term, b the *constant* term, and c/E the *noise* term (Level A as an empirical law — the functional form is justified below; coefficients are detector-specific Level B values measured in test beams).

**Term-by-term physics.** (i) The stochastic term a/√E arises because the shower's measurable fluctuations — sampling fluctuations (only a fraction f_samp of the shower energy lands in active medium), photoelectron/statistics, and intrinsic shower fluctuations — all scale as 1/√N where N ∝ E: sampling calorimeters have a ∝ 1/√f_samp, so increasing the sampling fraction improves resolution as √f_samp until the absorber becomes too thin to contain the shower. Typical a: EM calorimeters 3–15%/√E (crystal EMCal ~1–3%, sampling EMCal ~10–15%); hadronic calorimeters 30–100%/√E (Level B typical-class ranges). (ii) The constant term b (~1–3% in good EM calorimeters, larger in hadronic) encodes non-statistical effects: calibration inter-channel errors, nonuniformities, leakage (longitudinal — showers escaping the back — and lateral), and electronic gain drift. (iii) The noise term c/E dominates at low energy: electronics noise (ENC, §4.9) and uranium noise (radioactive background in some hadronic calorimeters) add a fixed absolute energy uncertainty σ_noise, giving σ_E/E = σ_noise/E = c/E with c in GeV. All three terms add in quadrature — the ⊕ notation — because independent sources. (Level B; canonical references Knoll [D41-B29], Grupen & Shwartz [D41-B31], Wigmans' calorimetry reviews via general literature.)

**Sampling fraction and shower containment.** The sampling fraction f_samp = E_active/E_total determines both the signal size (compensation requires equal response per GeV to e± and hadrons — the e/h ≠ 1 problem solved by weighting, compensating absorbers like uranium, or software weighting — Level B) and the stochastic coefficient. Containment requires the calorimeter depth exceed ~20–25 X₀ for EM showers (95%+ containment) and ~5–10 interaction lengths λ_I for hadronic; the Molière radius R_M ≈ X₀·E_s/E_c (E_s = 21.2 MeV, E_c the critical energy — Level B, PDG [D41-B54]) sets the transverse shower size: for lead X₀ = 0.56 cm and E_c ≈ 7.4 MeV, R_M ≈ 1.6 cm — showers are *narrow*, which is why high-Z, high-density absorbers pack into compact calorimeters (Level B typical values).

**Worked Example 5.2 — calorimeter resolution budget.** *Given:* a sampling electromagnetic calorimeter with measured coefficients a = 10%/√GeV, b = 0.5%, c = 0.15 GeV (typical test-beam-class values for a fine-sampling EMCal — Level B illustrative). *Find:* σ_E/E at E = 1 GeV, 10 GeV, 100 GeV.

E = 1 GeV: terms = 10%/1, 0.5%, 0.15/1 = 15% → σ_E/E = √(10² + 0.5² + 15²)% = √(100 + 0.25 + 225)% = √325.25% ≈ 18.0%. Noise term dominates — sub-GeV calorimetry is electronics-limited.
E = 10 GeV: 10/√10 = 3.16%, 0.5%, 0.15/10 = 1.5% → √(10.0 + 0.25 + 2.25)% = √12.5% ≈ 3.5%.
E = 100 GeV: 1.0%, 0.5%, 0.15% → √(1.0 + 0.25 + 0.0225)% ≈ 1.13%. Constant term floor emerges.
Unit check: a/√E has units %·(dimensionless since E measured in GeV and a quoted per √GeV) — consistent by convention; c/E in GeV/GeV dimensionless. ✓ The crossover where noise ≈ stochastic: a/√E = c/E → E* = (c/a)² = (0.15/10)² = 2.25×10⁻⁴ GeV²→ wait: c/a has units GeV·√GeV/GeV... solving a/√E = c/E gives √E = c/a → E = (c/a)² = (0.15/10)² GeV^(3/2...) — treat coefficients dimensionally: with a = 0.10√GeV and c = 0.15 GeV, E* = (0.15/0.10)² GeV = 2.25 GeV. Below ~2 GeV the noise term wins; above it stochastic wins until constant term dominates at high E. (Level B illustrative values; algebra Level A.)

**Calorimetry vs tracking — complementary systems.** The division of labor in collider detectors is now quantitative: trackers measure momentum with σ_p/p ∝ p (degrading at high p, §5.8), calorimeters measure energy with σ_E/E ∝ 1/√E (improving at high E). At the crossover energy (~tens of GeV for typical LHC-class detectors — Level B) neither alone suffices; combined fits (e.g., particle-flow algorithms that use tracker momentum for charged hadrons and calorimeter energy only for neutral components) exploit both. This complementarity is the reason modern detectors are layered: vertex → tracking → EMCal → HCal → muon system (Level B; Part 7 §7.6, Part 9 §9.3).

---

# SESSION CONTINUITY RECORD — Installment 05

```
DOCUMENT:    PHYS-D41 Experimental Physics — Installment 05
STATUS:      COMPLETE (this file)
CUMULATIVE PROSE WORDS: 36,419 (31,259 through Inst-04 + 5,160 this
                installment; count verified by wc -w on complete file)

SECTIONS COVERED THIS INSTALLMENT:
  Part 5 §5.4  Semiconductor detector equations (depletion width W,
              full-depletion voltage, leakage current, field profile,
              charge collection/weighting field, trapping/Hecht equation)
  Part 5 §5.5  Gas detector equations (drift velocity, diffusion σ=√(2Dt),
              W-value, Townsend α, gain M=exp(αd) + full form)
  Part 5 §5.6  Scintillator equations (light yield, decay constants,
              Birks' law, stochastic resolution 1/√N_pe)
  Part 5 §5.7  Photodetector equations (PMT δⁿ gain, QE, APD gain/McIntyre,
              SiPM Geiger-mode cells, DCR, cross-talk)
  Part 5 §5.8  Tracking equations (p=0.3BR, sagitta, σ_p/p scaling,
              Highland multiple scattering θ₀, vertex extrapolation)
  Part 5 §5.9  Calorimeter equations (σ_E/E = a/√E ⊕ b ⊕ c/E,
              sampling fraction, Molière radius, e/h compensation)

WORKED EXAMPLES ADDED: 5.1 Si-detector depletion/charge (N_D=1e12 cm⁻³,
  d=300 μm, V_R=500 V → W=805 μm fully depleted; V_fd≈69.6 V;
  5.5 MeV α → N_eh=1.53e6 → Q=245 fC ≈ 1.53e6 e⁻; Fano σ_E/E≈0.028%);
  5.2 calorimeter resolution budget (a=10%/√GeV, b=0.5%, c=0.15 GeV
  → 18.0% @1 GeV, 3.5% @10 GeV, 1.13% @100 GeV; noise/stochastic
  crossover E*≈2.25 GeV).

FIGURES: Figure 5.1 described — semiconductor charge-collection anatomy
  (junction, triangular E-field, W, e–h pair creation, drift lengths vs
  μτ, weighting-field callout). See §5.4.

IMPORTANT EQUATIONS ADDED (narrative; Part-5 catalog §5.14 pending):
  W = √(2ε_s(V_bi+V_R)/(qN_D)); V_fd = qN_Dd²/(2ε_s);
  N_eh = E_dep/W_pair; Q_coll = e·ΣΔV_i (Shockley–Ramo);
  Hecht Q(d)/Q₀ = (μτE/d)[1−exp(−d/(μτE))];
  σ_x = √(2Dt); M = exp(αd); M = e^{(α−η)d}/[1−γ(e^{αd}−1)];
  dL/dx = S(dE/dx)/(1+k_B·dE/dx); σ_E/E ≈ 1/√N_pe;
  G_PMT = δⁿ; SiPM Q = N_fired·M_cell·e;
  p_T = 0.3BR; s = 0.3BL²/(8p_T); θ₀ = (13.6 MeV/βpc)√(x/X₀)
  [1+0.038 ln(x/X₀)]; σ_p/p ∝ pσ_point/(BL²);
  σ_E/E = a/√E ⊕ b ⊕ c/E; R_M = X₀·E_s/E_c (E_s=21.2 MeV).

IMPORTANT CONCEPTS ESTABLISHED: depletion region as active volume;
  doping↔voltage trade-off; built-in potential; leakage current
  (bulk vs surface, temperature dependence via n_i); Shockley–Ramo
  weighting field vs naive collection; μτ product and Hecht equation;
  electron/ion drift asymmetry; longitudinal vs transverse diffusion;
  W-value constancy; Townsend α, proportional vs Geiger regimes,
  electronegative contamination; Birks quenching and α/β discrimination;
  light-yield nonproportionality as resolution floor; decay-time pulse
  shape discrimination; PMT dynode statistics vs SiPM cell counting;
  DCR and cell saturation; APD excess noise (McIntyre); sagitta method;
  multiple scattering as irreducible momentum floor; material budget;
  calorimeter stochastic/constant/noise term physics; sampling
  fraction vs containment trade-off; e/h compensation; tracker–
  calorimeter complementarity crossover.

CROSS-REFERENCES CREATED: D13/D27 (semiconductor device physics,
  band structure, junction theory); D14/D15 (scintillator and light
  detection, Čerenkov); D18/D19 (W-value atomic physics, Fano factor);
  D23/D40 (calorimetry in nuclear/medical physics); D26/D27/D29
  (Si/Ge detector materials); D36 (gas detector plasma boundary);
  D42 (detector simulation, response matrices); D44 (precision
  photodetection, SNSPD/TES boundary); D45 (tracker/DAQ at accelerators).

UNRESOLVED RESEARCH QUESTIONS: Lutz et al. 1988 pagination still
  unverified (B24 — NOT cited); Friis 1944, Kendall queueing, IEEE Std
  1241, SRIM remain named-but-uncited (no bibliography keys — Part 15
  citation-gap list grows); Birks constants and light yields given as
  typical-class ranges (Level C) pending primary-source pinning; the
  Highland θ₀ 13.6 MeV constant attributed to PDG convention but no
  dedicated key — acceptable since PDG [D41-B54] carries it; McIntyre
  excess-noise formula stated qualitatively only (no key — D13
  boundary); PMT dynode statistics and SiPM cross-talk values are
  Level B/C typical-class, no instrument citations.

KNOWN ERRORS REQUIRING REVIEW: none flagged; worked-example arithmetic
  double-checked (W=805 μm vs d=300 μm consistency; V_fd≈69.6 V;
  N_eh=1.53e6; Q=245 fC; NaI N_pe≈6.8e3→1.2% vs real ~6%; calorimeter
  18.0/3.5/1.13% sequence; crossover E*≈2.25 GeV; θ₀≈1.1 mrad for
  1 GeV pion in 1% X₀; sagitta exact-vs-approx agreement ~0.075 m).

EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-06.md covering Part 5
  §§5.10–5.14 (beam equations §5.10: normalized emittance ε_n=βγε,
  Twiss β-functions, acceptance, beam size σ=√(εβ), brightness;
  vacuum equations §5.11: mean free path λ=1/(nσ), molecular-flow
  conductance C=(1/4)⟨v⟩A, pumping-speed balance; cryogenics
  equations §5.12: cooling power, radiative load ∝T⁴, Kapitza
  resistance; statistical equations §5.13: χ² distribution, Poisson
  likelihood, Wilks' theorem, Bayes, Neyman–Pearson — NOTE §§4.x
  already derived these; §5.13 should present them as *catalog
  entries* referencing Part-4 derivations, not re-derive; and §5.14
  the equation catalog table with symbols/units/validity domains/
  cross-refs — consider assembling it incrementally across §§5.1–5.13
  now completed). Estimated ~4,000–5,000 words. After Inst-06, Part 5
  is COMPLETE; Inst-07 begins Part 6 Theoretical Frameworks (models of
  detectors, statistics frameworks) per TOC plan (~6,000 w).
  Update TOC_AND_ALLOCATION.md installment table if Part-5 split
  shifts subsequent installment contents. Keep B24 uncited.
```

---

*End of Installment 05. Cumulative treatise prose: 36,419 words (metadata updated in 00_metadata.json).*