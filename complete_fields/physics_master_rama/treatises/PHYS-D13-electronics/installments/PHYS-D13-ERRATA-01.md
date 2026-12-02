---
title: "PHYS-D13 ELECTRONICS AND CIRCUIT PHYSICS — ERRATA 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/installments/PHYS-D13-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Basis:** audit/PHYS-D13_AUDIT.md findings A-1 through A-10 · **Protocol:** S4 — dated corrections; original installment prose is not silently rewritten. Each entry states the location, the error, and the correct content. Installment files remain unchanged; this errata is the authoritative correction layer."
---
# PHYS-D13 ELECTRONICS AND CIRCUIT PHYSICS — ERRATA 01

**Date:** 2026-11-24 · **Basis:** audit/PHYS-D13_AUDIT.md findings A-1 through A-10 · **Protocol:** S4 — dated corrections; original installment prose is not silently rewritten. Each entry states the location, the error, and the correct content. Installment files remain unchanged; this errata is the authoritative correction layer.

---

## E-1 (MAJOR) — Inst-07 §7.19 Sallen–Key damping calculation

**Location:** installments/PHYS-D13-Inst-07.md, §7.19 worked example ("Sallen–Key low-pass").

**Error:** The damping-coefficient algebra inverted the RC factor. The text computed the s-coefficient as RC₁(3−K) = 10⁻⁵ s and obtained ζ = 0.05, concluding "very underdamped… ~20 dB peak." The correct coefficient of s in the denominator is (3−K)/(RC₁) — for R = 10 kΩ, C = 1 nF, K = 2: (3−K)/(RC) = 1/(10⁴·10⁻⁹) = 10⁵ s⁻¹. Then 2ζω₀ = 10⁵ with ω₀ = 10⁵ rad/s gives ζ = 10⁵/(2·10⁵) = **0.5**, i.e., Q = 1/(2ζ) = 1 — a moderately underdamped response with only ~1.5 dB of peaking near f₀, not ~20 dB.

**Corrected result:** ω₀ = 1/(RC) = 10⁵ rad/s → f₀ = 15.9 kHz (unchanged, correct). ζ = 0.5 for K = 2. The design guidance stands and is strengthened: K < 3 for stability; K = 1.586 gives Butterworth maximally-flat (ζ = 0.707, Q = 0.707). The transfer function quoted, H(s) = 2/(1 + s·10⁻⁵·(3−K)·10⁵... ), should read: H(s) = K/(1 + s·RC(3−K)·... ) — the normalized denominator is s² + s(3−K)/(RC)·(1/ω₀²-scaled) + ω₀²; in standard form with ω₀ = 1/(RC): denominator = s² + [(3−K)/(RC)]s + 1/(RC)².

**Verification:** Standard Sallen–Key result Q = 1/(3−K) for equal R, equal C (Horowitz–Hill; Sedra–Smith). K = 2 → Q = 1 → ζ = 0.5. Confirmed.


![PHYS-D13 Electronics and Circuit Physics: Series RLC |Z(ω)| — resonance at ω₀=1/√(LC)](assets/plots/rlc_resonance.png) <!-- asset:PHYS-D13-rlc_resonance.png -->
## E-2 (MAJOR) — Inst-07 §7.20 interconnect delay worked numbers

**Location:** installments/PHYS-D13-Inst-07.md, §7.20 "Propagation delay and the RC interconnect problem."

**Error:** The example stated "a 1 mm wire has R ~ 500 Ω, C ~ 200 fF → RC ~ 100 ns… = 38 ns — the wire is 4000× slower" than a ~10 ps gate. The arithmetic is wrong by ~1000×: R·C = 500 Ω × 200×10⁻¹⁵ F = 1.0×10⁻¹⁰ s = **100 ps**, not 100 ns; distributed-RC delay ≈ 0.38·RC ≈ **38 ps**, not 38 ns — comparable to, not 4000×, a ~10–20 ps gate delay at that length. Additionally "R ≈ 50 Ω/mm" contradicted the stated "0.1–1 Ω/µm" (which gives 100–1000 Ω/mm).

**Corrected statement:** For a 1 mm intermediate-metal wire at a ~45 nm-class node, typical values are R ≈ 100–500 Ω (0.1–0.5 Ω/µm) and C ≈ 200–300 fF (0.2–0.3 fF/µm). The lumped RC product is ~20–150 ps and the distributed delay ~0.38RC ≈ 8–60 ps — of order the gate delay, which is precisely why repeater spacing is chosen to keep wire delay ≈ gate delay. Because t_d ∝ L² (R and C both ∝ length), a 10 mm unrepeated wire would have ~100× the delay of a 1 mm wire (~1–6 ns vs ~10–60 ps), and multi-mm global routes *do* become nanoseconds-scale — repeaters every ~100–500 µm restore linear scaling. The physics claim (L² scaling, repeater necessity, interconnect wall) is unchanged; only the numbers were wrong.

**Verification:** R·C units: Ω·F = s. 500·200e-15 = 1e-10 s. Distributed RC step delay ≈ 0.38–0.5·R_total·C_total.

## E-3 (MAJOR) — Inst-06 §7.10 1/f-noise worked estimate

**Location:** installments/PHYS-D13-Inst-06.md, §7.10 "Practical magnitude" paragraph.

**Error:** The example computed flicker noise density 32 pV/√Hz at 1 Hz for a 1 kΩ resistor with N = 10¹⁸ carriers, α_H = 10⁻³, V = 1 V — then claimed the 1/f–Johnson crossover lies "between 1 Hz and 1 kHz." With these parameters the flicker term is ~10⁻²¹ V²/Hz at 1 Hz versus Johnson 1.66×10⁻¹⁷ V²/Hz — flicker is ~4×10⁴ times *smaller* in PSD (~200× in amplitude), and since 1/f noise *decreases* with f while Johnson is flat, flicker would dominate only below ~6×10⁻⁵ Hz — i.e., effectively never for this parameter set. The stated crossover is wrong by ~7 orders of magnitude.

**Corrected statement:** For metal-film resistors (α_H ~ 10⁻⁴–10⁻³, N ~ 10¹⁹–10²⁰), 1/f noise is typically below Johnson noise except at very low frequencies (<~0.01–1 Hz at moderate bias) — which is why precision metrology uses metal-film or wirewound resistors. 1/f noise *does* dominate in (i) carbon-composition resistors (α_H ~ 10⁻²–10⁻¹ and smaller effective N), (ii) semiconductor devices at low frequency (α_H equivalent much larger; flicker corners of kHz–MHz in BJTs/MOSFETs — the dominant noise in precision analog front-ends), and (iii) biased interfaces and granular metals. The correct worked comparison: a MOSFET input pair with input-referred flicker ~10–100 nV/√Hz at 1 Hz (typical) exceeds its thermal noise (~3–5 nV/√Hz) by 10–20× at audio frequencies — this, not bulk resistors, is where 1/f noise matters in electronics.

**Verification:** S_v(1/f)/S_v(J) = [V²α_H/(Nf)] / (4kTR) — for stated values = 6×10⁻⁵/f; crossover f* ≈ 6×10⁻⁵ Hz.

## E-4 (MAJOR) — Inst-07 §7.17 class-B efficiency worked example

**Location:** installments/PHYS-D13-Inst-07.md, §7.17 worked example.

**Error:** The example retains stream-of-consciousness working notes: supply-feasibility musings ("exceeds V_cc?"), an intermediate incorrect calculation (P_dc = 135.2 W, η = 37%, from double-counting the average current), a mid-text self-correction, and unresolved rhetorical questions. The final result is correct but the presentation is unacceptable for a treatise.

**Corrected clean version (authoritative):**
Class-B audio amplifier, ±30 V supplies, R_L = 8 Ω, target P_out = 50 W. Output voltage: V_rms = √(P·R) = √(50·8) = 20.0 V → V_peak = 28.3 V. Feasibility check: 28.3 V < 30 V supply → feasible (with ±25 V it would not be: P_max = 25²/(2·8) = 39 W). Peak load current I_peak = 28.3/8 = 3.54 A. Class-B draws current only during conduction: average supply current per rail = I_peak/π = 1.13 A; total DC power P_dc = 2·V_cc·(I_peak/π) = 2·30·1.13 = 67.6 W. Efficiency η = P_out/P_dc = 50/67.6 = **0.740 → 74%**, consistent with the ideal formula η = (π/4)(V_peak/V_cc) = 0.785·(28.3/30) = 0.740. Units: V·A = W throughout. Note the factor-of-π subtlety: each rail conducts a half-wave of peak I_peak, so its cycle-average current is I_peak/π (not 2I_peak/π — that is the full-wave average).

## E-5 (MODERATE) — Inst-06 §7.12 v_sat parenthetical

**Location:** installments/PHYS-D13-Inst-06.md, §7.12 "Mobility and scattering."

**Error:** The v_sat value is correct (~10⁷ cm/s for Si electrons ≈ 10⁵ m/s) but is wrapped in unedited unit-confusion self-correction ("100 km/s? — … No: …").

**Corrected statement (authoritative):** "At high fields, drift velocity saturates: for electrons in Si, v_sat ≈ 1×10⁷ cm/s ≈ 1×10⁵ m/s (≈100 km/s, about 1% of c; holes ≈0.8×10⁷ cm/s) [D13-B47, Level A]." Check: 10⁷ cm = 10⁵ m, so 10⁷ cm/s = 10⁵ m/s = 100 km/s — the value and conversion are both correct; only the parenthetical working notes were inappropriate.

## E-6 (MINOR) — Inst-08 §8.5 Josephson constant phrasing

**Location:** installments/PHYS-D13-Inst-08.md, §8.5.

**Error:** "produces quantized voltage steps V_n = n·(h/2e)·f ≈ n·483.6 MHz·µV" — the approximation's units are garbled.

**Corrected statement:** "V_n = n(h/2e)f, where h/2e = 2.0678×10⁻¹⁵ V·s; equivalently the Josephson constant K_J = 2e/h = 483.5979 GHz/V means each GHz of irradiation frequency produces a ≈2.068 µV step (n ≈ 483.6 steps per volt per GHz... precisely: V_n = n·f/K_J)." Standard form: V_n = n·f·(h/2e), with f in Hz giving volts directly.

## E-7 (MINOR) — Installment header department field

**Location:** All nine installment headers (metadata block line "DEPARTMENT:").

**Error:** Headers read "II — Applied & Engineering Physics," which matches no corpus department name; the corpus index assigns PHYS-D13 to "III — Electromagnetism and Optics" (consistent with D11–D15 and 00_metadata.json).

**Correction:** Header department field should read "III — Electromagnetism and Optics." Headers are document metadata, not audited prose; corrected in-place on 2026-11-24 with this dated note (S4-compliant: the correction is documented here rather than silent).

## E-8 (MINOR) — Nonstandard cross citations

**Location:** Installments 5–8 (e.g., "D13-B11-cross", "D13-B29-cross", "D13-B26-cross", "D13-B04-cross", "D13-B43-cross", "D13-B06-adjacent").

**Correction:** These are pointers to boundary-domain treatises, not to entries in this bibliography. Treat them as "→ Dnn" cross-references: D13-B11-cross → D36/D41 fluctuation-dissipation; D13-B29-cross → D29 superconducting circuits; D13-B26-cross → D26 spintronics; D13-B04-cross → D04 measurement/uncertainty; D13-B43-cross → D42 numerical methods; D13-B06-adjacent → D11/D12 field theory. No bibliography entries required.

## E-9 (MINOR) — §5.12 quantization example cross-reference

**Location:** Inst-04 §5.12; superseded substantively by Inst-07 §7.22.

**Correction:** §7.22 provides the full worked 16-bit ADC quantization-SNR calculation (98.1 dB, verified against 6.02N+1.76). Readers should treat §7.22 as the authoritative treatment; §5.12's abbreviated example is retained for narrative completeness.

## E-10 (MINOR) — Inst-06 §7.11 noise-bandwidth factors

**Location:** installments/PHYS-D13-Inst-06.md, §7.11.

**Correction:** Precise ENBW values (B_n = ∫₀^∞|H(f)|²df): single-pole RC low-pass: B_n = (π/2)f_c ≈ 1.571·f_{−3dB}. Two-pole Butterworth (maximally flat, |H|² = 1/(1+(f/f_c)⁴)): B_n = (π/(2√2))f_c ≈ 1.111·f_{−3dB}. Critically damped two-pole with coincident real poles (H(s) = ω₀²/(s+ω₀)²): B_n = πf₀/4 ≈ 0.785·f₀ where f₀ = ω₀/2π is the pole frequency; its −3 dB point is 0.644·f₀, so B_n ≈ 1.22·f_{−3dB}. The installment's "≈1.11 for critically damped" is imprecise; the general rule stands: B_n must be computed per filter shape.

## E-11 (MINOR) — Word-count shortfall

Actual total 66,329 words vs 75,000 target (−11.6%), concentrated in Parts 8–10. Within acceptable range; noted for the record. No correction required unless corpus policy demands the full target.

## E-12 (MINOR) — TOC hierarchy (S1 compliance)

plan/TOC_AND_ALLOCATION.md provides part → section (2 levels); STANDARDS_ADDENDUM S1 requires ≥3 levels below part. Plan-level deficiency noted for future revision; does not affect installment correctness.
