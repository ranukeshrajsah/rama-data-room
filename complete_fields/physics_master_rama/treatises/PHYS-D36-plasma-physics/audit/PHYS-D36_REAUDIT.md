---
title: "PHYS-D36 PLASMA PHYSICS — STAGE-4 RE-AUDIT OF ERRATA-01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/audit/PHYS-D36_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Re-auditor:** independent pass per `standards/AUDIT_PROMPT.md` (post-errata verification)"
scope: "`installments/PHYS-D36-ERRATA-01.md` (E-1…E-5k) dispositioned against `audit/PHYS-D36_AUDIT.md` findings A-1–A-14; spot-checks of the affected installment sections (`Inst-01` §2.2.3, `Inst-02`, `Inst-03` §4.5.6, `Inst-04` §§5.3.3/5.3.4/5.5.4, `Inst-05` §§6.2.3/6.4.4/6.5.4/6.6, `Inst-06` §7.5, `Inst-08` worked example, `Inst-09` conclusion, `Inst-10` §§12.1/13.4/13.6/15.5), `plan/BIBLIOGRAPHY.md` B81–B98, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`."
method: "independent numerical re-derivation of every corrected quantity; for ERRATA-3, numerical solution of the full 3×3 cold-plasma dielectric-tensor dispersion (Stix ε-tensor, propagation angle θ ∈ {0, π/4, π/2}) used as ground truth against which both the original and errata dispersion relations were tested."
---
# PHYS-D36 PLASMA PHYSICS — STAGE-4 RE-AUDIT OF ERRATA-01

**Re-audit date:** 2026-11-24 · **Re-auditor:** independent pass per `standards/AUDIT_PROMPT.md` (post-errata verification)
**Scope:** `installments/PHYS-D36-ERRATA-01.md` (E-1…E-5k) dispositioned against `audit/PHYS-D36_AUDIT.md` findings A-1–A-14; spot-checks of the affected installment sections (`Inst-01` §2.2.3, `Inst-02`, `Inst-03` §4.5.6, `Inst-04` §§5.3.3/5.3.4/5.5.4, `Inst-05` §§6.2.3/6.4.4/6.5.4/6.6, `Inst-06` §7.5, `Inst-08` worked example, `Inst-09` conclusion, `Inst-10` §§12.1/13.4/13.6/15.5), `plan/BIBLIOGRAPHY.md` B81–B98, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`.
**Method:** independent numerical re-derivation of every corrected quantity; for ERRATA-3, numerical solution of the full 3×3 cold-plasma dielectric-tensor dispersion (Stix ε-tensor, propagation angle θ ∈ {0, π/4, π/2}) used as ground truth against which both the original and errata dispersion relations were tested.

---

## A. Verification of the four MAJOR errata

### E-1 (Inst-05 §6.6 Sweet–Parker/Hall reconnection) — RESOLVED, errata values confirmed

Independent re-derivation from the stated parameters (B₀ = 30 nT, n = 5×10⁵ m⁻³, m_i = 1.67×10⁻²⁷ kg, L = 1.3×10⁸ m, η_∥ = 4.9×10⁻⁸ Ω·m):

| Quantity | Errata value | Re-derived | Verdict |
|---|---|---|---|
| v_A = B₀/√(μ₀nm_i) | 9.3×10⁵ m/s | 9.26×10⁵ m/s (μ₀nm_i = 1.049×10⁻²⁷, √ = 3.24×10⁻¹⁴) | ✓ |
| Plasma-sheet check (10 nT, 1 cm⁻³) | ~218 km/s | ~218 km/s | ✓ |
| d_i = c/ω_pi (ω_pi ≈ 9.3×10² rad/s) | 3.2×10⁵ m | 3.22×10⁵ m | ✓ |
| S = μ₀v_A L/η | 3.1×10¹⁵ | 3.09×10¹⁵ | ✓ |
| SP rate S^−1/2 | 1.8×10⁻⁸ | 1.80×10⁻⁸ | ✓ |
| τ_SP = L√S/v_A | ~250 yr | 7.8×10⁹ s ≈ 247 yr | ✓ |
| τ_Hall = L/(0.1 v_A) | ~23 min | 1.40×10³ s ≈ 23.4 min | ✓ |

**Adjudication of the flagged audit–errata discrepancy:** the audit's §F ERRATUM-1 intermediates ("SP rate ~6×10⁻⁸", "SP time ~4×10⁵ yr") are **not self-consistent and are erroneous**. From S = 3.1×10¹⁵ the only consistent rate is 1.8×10⁻⁸; a rate of 6×10⁻⁸ would imply S ≈ 2.8×10¹⁴, and τ ≈ 4×10⁵ yr would require a rate ~10⁻¹¹ — the audit quote mixes numbers from different (incorrect) branches of the calculation. The errata's self-consistent set is correct, and its cross-check via the NRL-formulary scaling (v_A = 2.18×10¹¹ B[G]/√n[cm⁻³] cm/s → 9.2×10¹⁰ cm/s) is verified. The original installment's 2.9×10⁵ m/s indeed corresponds to the plasma-sheet parenthetical (B ≈ 10 nT), confirming the errata's diagnosis. **E-1 correctly dispositioned.**

### E-2 (Inst-06 §7.5 Troyon β_N) — RESOLVED

β_N = β_t[%]·a·B_T/I_p = 2.9 × 2.0 × 5.3 / 15 = **2.05** ✓ (limit β_N ≲ 3.5, dimensionless, β in % — Troyon et al. 1984, B81). The original formula β_t·a/B_T ≈ 0.011 and the "m/T = dimensionless" unit check were both wrong as audited. Inst-10 §13.6 (lines 153, 204) already carries the correct form β_N = β_t/(I_p/aB_T), confirming Inst-06 was the outlier. The "β_N ~ 2–3%" phrasing conflation is correctly flagged. **E-2 correctly dispositioned.**

### E-3 (Inst-04 §5.3.3 dielectric tensor / Appleton–Hartree) — **RESIDUAL DEFECT — NOT FULLY RESOLVED**

What the errata got right: the restored Stix parameter definitions are correct — R = 1−Σω_ps²/[ω(ω+ε_sΩ_s)], L = 1−Σω_ps²/[ω(ω−ε_sΩ_s)], S = (R+L)/2, D = (R−L)/2, P = 1−Σω_ps²/ω², K_⊥ = S, K_∧ = −iD, K_∥ = P. The original block's `u = ω_ce/ω`, `P = S − u²`, `N² = P²/(S−u²)` was correctly condemned.

**What the errata got wrong:** the replacement dispersion relation

```
N⁴ − N²[S sin²θ + P(1 + cos²θ)] + PS = 0
```

is **not** the Appleton–Hartree equation. Verified by numerical solution of the full cold-plasma dispersion det[x(I − n̂n̂) − ε] = 0 (Stix ε-tensor) at θ = 0, π/4, π/2 for a representative magnetized plasma: the errata quartic's roots disagree with the tensor at **every** angle, including:

- θ = 0: errata gives N² = P ± √(P²−PS) (e.g., 0.862, 0.638); correct parallel modes are **N² = R and N² = L** (0.567, 0.033 in the test case). The errata's stated limit "θ = 0: N² = RL/S" is wrong — RL/S is the *perpendicular* extraordinary mode.
- θ = π/2: errata gives roots whose product/sum do not reproduce **N² = P** (ordinary) and **N² = RL/S** (extraordinary); numerically (0.300, 0.402) vs correct (0.062, 0.402).

The correct Appleton–Hartree quartic (verified to reproduce the tensor roots exactly at all tested angles) is the standard Stix form:

```
(S sin²θ + P cos²θ) N⁴ − [RL sin²θ + PS(1 + cos²θ)] N² + PRL = 0
```

equivalently tan²θ = −P(N²−R)(N²−L)/[(SN²−RL)(N²−P)], with limiting cases θ = 0 → N² = R, L (circular polarizations) and θ = 90° → N² = P (O-mode), RL/S (X-mode).

**Severity:** MAJOR — the erratum replaces one incorrect governing equation with another incorrect one, and its stated limiting cases are wrong. This is precisely the class of defect A-3 was raised to fix. **Required action:** issue ERRATA-02 correcting the ERRATA-3 dispersion block (the Stix parameter definitions stand; replace the quartic and the limiting-case sentence with the forms above).

### E-4 (Inst-10 §13.4 v_A coefficient) — RESOLVED

Corrected coefficient **2.18×10¹¹** verified: v_A[cm/s] = B[T]/√(μ₀ρ) with B = 10⁻⁴ B[G], ρ = n[cm⁻³]·10⁶·A·1.67×10⁻²⁷ kg/m³ gives v_A = 2.18×10¹¹·B[G]/√(n[cm⁻³]A) cm/s. B = 1 G, n = 1 cm⁻³ → 2.18×10¹¹ cm/s = 2.18×10⁹ m/s ✓; the original 2.18×10¹⁶ would give ~700× superluminal. Cross-consistent with E-1's NRL check (30 nT, 0.5 cm⁻³ → 9.25×10¹⁰ cm/s). Original table cell (line 183) confirmed unchanged in prose per S4 protocol. **E-4 correctly dispositioned.**

## B. Verification of the MODERATE/MINOR errata (E-5a–E-5k)

| Item | Check | Verdict |
|---|---|---|
| E-5a c_s γ_i convention | Locations confirmed (Inst-02 ~214/239, Inst-04 ~210, Inst-06 ~254, Inst-08 ~253); canonical c_s² = (k_BT_e + γ_i k_BT_i)/m_i with γ_i stated per use is the correct resolution; numeric impact (√2 at T_e≈T_i) correctly bounded | ✓ |
| E-5b substorm attributions | Inst-05 §6.5.4 line ~261 confirmed to carry "Nagy model (1971)", "Lui model (1996)", "Baker model (1996)"; B91 (Lui 1991, JGR 96:1849) and B92 (Baker et al. 1996, JGR 101:12975) verified present in `plan/BIBLIOGRAPHY.md` (lines 113–114); gap-audit ruling to drop unverified "Nagy 1971" correctly applied | ✓ |
| E-5c Bennett 8π/16π | Inst-01 §2.2.3 (μ₀I²/(8π²a²) ≈ 2nk_BT) and Inst-05 §6.4.4 (I² = 8πNk_BT/μ₀) confirmed; substituting N = πa²n yields the 16π form — factor-2 discrepancy real; errata's profile-factor/order-unity reconciliation is the correct disposition (Level B) | ✓ |
| E-5d v_g = 3.5×10⁷ | Re-derived: v_g = ∂ω/∂k = 3ω_pe kλ_D²/√(1+3k²λ_D²); at kλ_D = 1, ω_pe = 4×10¹¹, λ_D = 58 µm → 3.48×10⁷ m/s ✓ (original 1.7×10⁷ confirmed at Inst-03 line 279; printed formula does carry a spurious ω_pe factor) | ✓ |
| E-5e ρ_i conventions | 2.6 mm (√(k_BT/m_i)) vs 3.7 mm (√(2k_BT/m_i)) both correct under their conventions; footnote resolution appropriate; ordering conclusions convention-independent | ✓ |
| E-5f §15.5 count | Inst-10 line 59 (§12.1) confirmed to bracket-cite `[D36-B73], [D36-B96]`; lines 461–462 still print "93" and list B73 as uncited — prose preserved, errata governs; corrected count 94 and uncited set {B40,B49,B68,B75} verified | ✓ |
| E-5g probe I_es = 0.6 A | Inst-08 worked example confirmed (I_es ≈ 0.60 A, a = 0.5 mm, L = 5 mm); all arithmetic previously verified; 0.6 A is indeed experimentally unrealistic (mA-scale is standard) — errata correctly flags idealization/rescale option without altering correct math | ✓ |
| E-5h Inst-09 "~10⁷" | 0.072/2.4×10⁻⁸ = 3.0×10⁶ confirmed (Inst-09 line 228); corrected magnitude accurate | ✓ |
| E-5i "(§18, §43)" | Inst-05 line 137 confirmed; D18/D43 correction correct per corpus convention | ✓ |
| E-5j NIF yield hedge | **Minor errata-location imprecision:** the "~5 MJ scale" phrase is at **Inst-02 line 94** (with the related "several megajoules" claim at Inst-02 line 68 citing B21), not at Inst-04 §5.5.4 as the erratum states. Inst-04 §5.5.4 (line 263) actually reads "target gain ~1.5–1.9 … while plant gain remains ≪ 1" with no upper-yield claim. The underlying issue is real but mislocated; correction should target Inst-02. Does not affect disposition. | ⚠ location |
| E-5k Part 7b compression | Documented limitation; consistent with `00_metadata.json` known_limitations and TOC ACTUAL MAPPING; no action required | ✓ |

## C. Findings summary

- **E-1:** fully resolved; errata self-consistent values verified correct; the audit's quoted intermediates were themselves inconsistent — the erratum's discrepancy flag is justified and correct.
- **E-2, E-4:** fully resolved; formulas verified.
- **E-3:** **residual MAJOR** — Stix definitions fixed, but the erratum's Appleton–Hartree quartic and stated θ-limits are wrong (verified against the full dielectric tensor). Requires ERRATA-02.
- **E-5a–E-5k:** all correctly dispositioned; E-5j has a minor location error (issue is in Inst-02, not Inst-04 §5.5.4).
- No CRITICAL issues. Original installment prose untouched per S4 errata protocol throughout.

## D. Final readiness assessment

**Verdict: `audited_with_flags` retained — NOT promotable to `complete_audited`.**

One MAJOR defect remains open: ERRATA-3's dispersion relation. Per `AUDIT_PROMPT.md`, `complete_audited` requires all MAJOR issues resolved or explicitly waived. Recommended path: issue `PHYS-D36-ERRATA-02.md` correcting the ERRATA-3 equation block to

```
(S sin²θ + P cos²θ) N⁴ − [RL sin²θ + PS(1 + cos²θ)] N² + PRL = 0
```

with limits θ = 0 → N² = R, L and θ = 90° → N² = P (ordinary), RL/S (extraordinary), and optionally correct the E-5j location note (Inst-02 lines 68/94, not Inst-04 §5.5.4). After that erratum, the treatise is ready for `complete_audited` — all other findings are resolved or documented limitations.
