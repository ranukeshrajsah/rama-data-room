---
title: "PHYS-D36 PLASMA PHYSICS — FINAL RE-AUDIT OF ERRATA-02"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/audit/PHYS-D36_REAUDIT2.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Re-auditor:** independent pass per `standards/AUDIT_PROMPT.md` (post-errata verification, second round)"
scope: "`installments/PHYS-D36-ERRATA-02.md` (E-02-1, E-02-2) dispositioned against `audit/PHYS-D36_REAUDIT.md`'s residual MAJOR finding; independent re-derivation of the Appleton–Hartree quartic and its limiting cases; numerical verification against the full Stix cold-plasma ε-tensor at θ ∈ {0, π/4, π/2}; spot re-verification of ERRATA-01 items E-1, E-2, E-4; confirmation of the E-5j location correction."
method: "independent numerical re-derivation; full 3×3 cold-plasma dielectric tensor det[x(I − n̂n̂) − ε] = 0 (Stix ε-tensor, propagation angle θ) used as ground truth."
---
# PHYS-D36 PLASMA PHYSICS — FINAL RE-AUDIT OF ERRATA-02

**Re-audit date:** 2026-11-24 · **Re-auditor:** independent pass per `standards/AUDIT_PROMPT.md` (post-errata verification, second round)
**Scope:** `installments/PHYS-D36-ERRATA-02.md` (E-02-1, E-02-2) dispositioned against `audit/PHYS-D36_REAUDIT.md`'s residual MAJOR finding; independent re-derivation of the Appleton–Hartree quartic and its limiting cases; numerical verification against the full Stix cold-plasma ε-tensor at θ ∈ {0, π/4, π/2}; spot re-verification of ERRATA-01 items E-1, E-2, E-4; confirmation of the E-5j location correction.
**Method:** independent numerical re-derivation; full 3×3 cold-plasma dielectric tensor det[x(I − n̂n̂) − ε] = 0 (Stix ε-tensor, propagation angle θ) used as ground truth.

---

## A. ERRATA-02-1 — Appleton–Hartree quartic — RESOLVED

The ERRATA-02 governing equation

```
(S sin²θ + P cos²θ) N⁴ − [RL sin²θ + PS(1 + cos²θ)] N² + PRL = 0
```

was verified **exactly** against the full ε-tensor dispersion. Test parameters: f = 20 GHz, n = 10¹⁷ m⁻³, B₀ = 0.5 T (propagating regime: R = 0.9329, L = 0.9881, P = 0.9798, S = 0.9605, D = −0.0276):

| θ | ε-tensor N² roots | ERRATA-02 quartic roots |
|---|---|---|
| 0 | 0.93285, 0.98813 | 0.93285, 0.98813 |
| π/4 | 0.94472, 0.98544 | 0.94472, 0.98544 |
| π/2 | 0.95970, 0.97983 | 0.95970, 0.97983 |

**Limit checks (analytic, confirmed numerically):**

- **θ = 0:** sinθ = 0, cosθ = 1 → P·N⁴ − 2PS·N² + PRL = 0 → N⁴ − 2S·N² + RL = 0 → N² = S ± √(S²−RL) = S ± D = **R, L** (R = S+D = 0.9329, L = S−D = 0.9881 ✓). Right-/left-hand circular polarizations. The ERRATA-01 claim "θ = 0: N² = RL/S" is confirmed wrong and correctly superseded.
- **θ = π/2:** S·N⁴ − (RL+PS)·N² + PRL = 0 = (N²−P)(SN²−RL) (factorization verified symbolically) → N² = **P** (ordinary) and N² = **RL/S** (extraordinary; computed RL/S = 0.95970 matches the tensor root exactly; upper-hybrid resonance at S = 0 ✓).
- **tan²θ form:** tan²θ = −P(N²−R)(N²−L)/[(SN²−RL)(N²−P)] — consistent standard Stix/Appleton–Hartree form; at θ = π/2 the denominator must vanish → (SN²−RL)(N²−P) = 0 recovering the perpendicular roots.

The retained Stix parameter definitions (R, L, S, D, P, K_⊥ = S, K_∧ = −iD, K_∥ = P) are correct and untouched. ERRATA-02-1 is **correctly dispositioned**.

## B. ERRATA-02-2 — E-5j location correction — RESOLVED

Confirmed directly in `installments/PHYS-D36-Inst-02.md`:

- **Line 68** (§2.4.9): "follow-on shots in 2023–24 reaching yields of several megajoules" citing [D36-B21].
- **Line 94** (§2.5.3): "yields approaching the ~5 MJ scale" citing [D36-B21], [D36-B22], [D36-B63].
- `Inst-04` §5.5.4 (line 263) contains **no** upper-yield claim — it states target gain ~1.5–1.9 and plant gain ≪ 1 (grep for "MJ"/"megajoule" in Inst-04 returns only unrelated hits).

The corrected location (Inst-02 lines 68/94, not Inst-04 §5.5.4) is accurate; the E-5j disposition (cite specific shots or hedge to "several megajoules") is unchanged. **ERRATA-02-2 correctly dispositioned.**

## C. Prior-errata spot re-verification (ERRATA-01 E-1, E-2, E-4; E-5j anchor)

Independent re-computation from stated parameters:

| Item | Errata value | Re-derived | Verdict |
|---|---|---|---|
| E-1 v_A = B₀/√(μ₀nm_i), B₀=30 nT, n=5×10⁵ | 9.3×10⁵ m/s | 9.254×10⁵ m/s | ✓ |
| E-1 S = μ₀v_A L/η, L=1.3×10⁸, η=4.9×10⁻⁸ | 3.1×10¹⁵ | 3.085×10¹⁵ | ✓ |
| E-1 SP rate S^−1/2 | 1.8×10⁻⁸ | 1.800×10⁻⁸ | ✓ |
| E-1 τ_SP = L√S/v_A | ~250 yr | 7.80×10⁹ s ≈ 247 yr | ✓ |
| E-1 τ_Hall = L/(0.1 v_A) | ~23 min | 1.405×10³ s ≈ 23.4 min | ✓ |
| E-2 β_N = β_t·a·B_T/I_p | 2.05 | 2.049 | ✓ |
| E-4 v_A coefficient (B[G], n[cm⁻³]) | 2.18×10¹¹ cm/s | 2.18×10¹¹ cm/s (= 2.18×10⁹ m/s at B=1 G, n=1 cm⁻³) | ✓ |

E-5a–E-5k were fully verified in `audit/PHYS-D36_REAUDIT.md` §B (all ✓ except the E-5j location ⚠, now corrected by ERRATA-02-2); no re-check indicates regression — ERRATA-01 file is intact and installment prose remains unedited per the S4 protocol.

## D. Findings summary

- **E-02-1 (was residual MAJOR on E-3):** RESOLVED — quartic verified exact against full ε-tensor at three angles; both limiting cases and the tan²θ form correct; Stix definitions retained.
- **E-02-2 (E-5j location):** RESOLVED — Inst-02 lines 68/94 confirmed; Inst-04 §5.5.4 confirmed free of yield claims.
- **E-1, E-2, E-4, E-5a–k:** remain correctly dispositioned (spot re-verified above).
- No new defects found. No CRITICAL or MAJOR issues remain open.
- `00_metadata.json` status advanced `audited_with_flags` → **`complete_audited`**.

## E. Final readiness assessment

**Verdict: PROMOTED to `complete_audited`.** All Stage-4 findings (A-1–A-14 → E-1…E-5k → E-02-1/E-02-2) are resolved or documented limitations; every corrected governing equation has been independently verified numerically. The treatise (74,742 words, 10 installments, 15 parts) meets `AUDIT_PROMPT.md` completion criteria.
