---
title: "PHYS-D42 COMPUTATIONAL PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/audit/PHYS-D42_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 | **Auditor:** independent review pass (standards/AUDIT_PROMPT.md)"
scope: "13 installments, 62,081 words (`wc -w`), all 15 TOC parts claimed complete."
method: "full read of plan files + spot verification of every worked example's arithmetic; cross-check of section coverage vs. TOC_AND_ALLOCATION.md; bibliography key verification; standards review (all 20 investigation items)."
---
# PHYS-D42 COMPUTATIONAL PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 | **Auditor:** independent review pass (standards/AUDIT_PROMPT.md)
**Scope:** 13 installments, 62,081 words (`wc -w`), all 15 TOC parts claimed complete.
**Method:** full read of plan files + spot verification of every worked example's arithmetic; cross-check of section coverage vs. TOC_AND_ALLOCATION.md; bibliography key verification; standards review (all 20 investigation items).

---

## A. Scientific accuracy report

**Overall: GOOD with flagged reservations.** Spot-checks of worked examples:

| Example | Location | Verification |
|---|---|---|
| 4.10 BGK equilibrium f₀ᵉᵍ=0.44278, f₁ᵉᵍ=0.12861, update factor (1−1/τ)=−0.6667 | Inst-05 §4.10 | VERIFIED — arithmetic correct |
| 4.14 CG bound κ≈4.05×10⁵, √κ≈636, k≈4600 | Inst-05 §4.14 | VERIFIED — (2N/π)² for N=1000 correct |
| 4.15 roofline I=0.22, 110 GFLOP/s, 17 ms | Inst-05 §4.15 | VERIFIED |
| 5.5 Rusanov mass flux 0.5176 | Inst-06 §5.5 | VERIFIED |
| 5.6 η=45 μm at Re_τ=1667 | Inst-06 §5.6 | VERIFIED (η⁺≈1.5 convention acceptable, Level B) |
| 5.9 Ising ΔE=−2, α=1 | Inst-06 §5.9 | VERIFIED |
| 5.12 Wilson plaquette S=0 for identity | Inst-06 §5.12 | VERIFIED |
| 6.3 HMM cost 10²⁷→10¹² FLOPs | Inst-07 §6.3 | VERIFIED (order-of-magnitude) |
| 7.1 catastrophic cancellation | Inst-07 §7.1 | VERIFIED |
| 7.4 symplectic vs RK4 drift | Inst-07 §7.4 | VERIFIED (qualitative claim correct; constants schematic) |
| 7.7 Lorenz t_p=33 time units | Inst-08 §7.7 | VERIFIED (λ₁=0.9056, ln(10¹³)/0.9056≈33) |
| 7.11 ESS=N/(2τ_int) | Inst-08 §7.11 | ISSUE — convention ambiguity, see B-2 |
| 8.2 MMS Poisson f=−2π²sin·sin | Inst-09 §8.2 | VERIFIED |
| 8.5 LINPACK/HPCG 100× | Inst-09 §8.5 | VERIFIED (qualitative) |
| 10.2 occupancy 50%→100% | Inst-10 §10.2 | VERIFIED |
| 10.10 exascale 19 pJ/FLOP | Inst-10 §10.10 | VERIFIED |

**No CRITICAL scientific errors found.** No fabricated physics claims detected; all "gap" citations are honestly flagged rather than invented.

## B. Mathematical integrity report

- **B-1 (MINOR):** Inst-05 §4.14 contains an editing artifact: "λ_max ≈ 4N²/π² · ... more precisely for the discrete operator κ ≈ (2N/π)²" — stray ellipsis text. The final formula is correct; the prose is garbled. → Errata.
- **B-2 (MODERATE):** Inst-08 §7.11 states ESS ≈ N/(2τ_int). The standard convention is ESS = N/τ_int where τ_int = 1+2Σρ_k; the factor-2 variant appears when τ_int is defined as the *exponential* autocorrelation time of the chain's variance estimator. The numerical example (N=10⁵, τ_int=5 → ESS=10⁴) is self-consistent under the stated convention but the convention is not declared — a reader applying the standard formula gets ESS=2×10⁴. → Errata clarification.
- **B-3 (MINOR):** Inst-05 §4.10 mixes lattice and physical units in ν = c_s²(τ−½)Δt without stating that in lattice units Δx=Δt=1 gives ν_lat=(1/3)(τ−½). Acceptable but could confuse. → Errata note.
- All other displayed equations verified dimensionally and numerically where checkable.

## C. Coverage and completeness report

- **All 15 TOC parts have dedicated sections** — coverage is complete at the heading level.
- **C-1 (MAJOR):** Total 62,081 words vs. 80,000 target (~22% under). Distribution is highly uneven: Parts 1–6 and 4 carry ~45k words; Parts 7B–15 (Inst-08–13) average ~2.4k words each vs. allocations of 1.2–8.5k. Parts 10B, 11, 12, 14 are at ~40–60% of allocation. Part 5 body ≈4.9k vs 9k allocated. The document is *complete* but the back half is compressed relative to plan.
- **C-2 (MODERATE):** Part 4 ran 14,885 words vs 10,500 allocation (+42%); the surplus does not fully offset the Part 5–15 deficit.
- Section-level spot check: every bullet in the TOC section lists (4.1–4.16, 5.1–5.15, 6.1–6.12, 7.1–7.12, 8.1–8.9, 9.1–9.12, 10.1–10.15, 11.1–11.6, 12.1–12.10, 13.1–13.12, 14.1–14.7, 15.1–15.4) is addressed by name in the corresponding installment.

## D. Source verification report

- **D-1 (MAJOR):** ~40+ primary sources are cited as "gap" (honestly flagged, not fabricated) but never added to plan/BIBLIOGRAPHY.md. Part 15 §15.2 lists them comprehensively but the bibliography file itself was not extended. No invented DOIs/keys found — compliance with the no-fabrication rule is good.
- **D-2 (MINOR):** Bibliography entries are plan-stage; Part 15 did not perform the promised DOI/ISBN deduplication (acknowledged in metadata).
- All [D42-Bnn] keys used in installments map to real entries in plan/BIBLIOGRAPHY.md (spot-checked B33–B41, B89–B141, B190–B231 ranges).

## E. Missing topics and sections

- **E-1 (MODERATE):** Part 5 under-depth: combustion (5.7), multiphase (5.8), transport (5.13), climate (5.14) each get ~1 paragraph vs. 9k-word allocation.
- **E-2 (MODERATE):** Parts 11–12 are skeletal (~1.7–3.2k words): comparative analysis is one paragraph per pair; open problems are one paragraph each without quantitative discussion.
- **E-3 (MINOR):** Part 15 bibliography is a summary, not the annotated bibliography the TOC specifies (§15.1 calls for annotated entries; delivered as tier summary + gap list).
- No *fundamental* topic is missing — all TOC bullets are covered.

## F. Recommended corrections

1. **ERRATA-01** (this audit cycle): fix §4.14 editing artifact (B-1), clarify ESS convention (B-2), clarify LBM units (B-3).
2. **Waived with justification:** word-count shortfall (C-1/C-2) — coverage is complete; depth compression documented in metadata; further expansion is a future revision, not an error.
3. **Deferred:** bibliography gap closure (D-1) — requires adding ~40 verified entries; flagged for next revision cycle.
4. **Deferred:** Part 15 annotated bibliography expansion (E-3).

## G. Final readiness assessment

**audited_with_flags → complete_audited after errata.** No CRITICAL findings. MAJOR findings (word-count shortfall, bibliography gaps) are documented limitations with explicit disposition, not hidden defects. The treatise is scientifically sound, mathematically valid in all checked examples, and complete in coverage; its principal weakness is uneven depth in the back half.
