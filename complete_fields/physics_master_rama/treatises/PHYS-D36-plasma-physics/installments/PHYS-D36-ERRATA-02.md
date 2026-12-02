---
title: "PHYS-D36 PLASMA PHYSICS — ERRATA-02"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-ERRATA-02.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Issued by:** Stage-4 re-audit correction pass per `standards/STANDARDS_ADDENDUM.md` S4"
authority: "`audit/PHYS-D36_REAUDIT.md` (residual MAJOR finding on ERRATA-01's E-3 block)"
scope: "Supersedes **only** the dispersion-relation portion of `installments/PHYS-D36-ERRATA-01.md` §ERRATA-3 (E-3). All other ERRATA-01 content stands unchanged. Installment prose (`PHYS-D36-Inst-04.md` §5.3.3) remains unedited; this document is authoritative."
---
# PHYS-D36 PLASMA PHYSICS — ERRATA-02

**Date:** 2026-11-24 · **Issued by:** Stage-4 re-audit correction pass per `standards/STANDARDS_ADDENDUM.md` S4
**Authority:** `audit/PHYS-D36_REAUDIT.md` (residual MAJOR finding on ERRATA-01's E-3 block)
**Scope:** Supersedes **only** the dispersion-relation portion of `installments/PHYS-D36-ERRATA-01.md` §ERRATA-3 (E-3). All other ERRATA-01 content stands unchanged. Installment prose (`PHYS-D36-Inst-04.md` §5.3.3) remains unedited; this document is authoritative.

---

## ERRATA-02-1 (MAJOR) — Cold-plasma Appleton–Hartree dispersion relation (corrects ERRATA-01 E-3)

**Location:** `installments/PHYS-D36-ERRATA-01.md`, §ERRATA-3, "Corrected block" — the quartic and its limiting-case sentence. Upstream target: `installments/PHYS-D36-Inst-04.md`, §5.3.3, lines ~199–203.

**What stands:** the restored Stix parameter definitions are correct and are **retained verbatim** — R = 1 − Σ_s ω_ps²/[ω(ω+ε_sΩ_s)], L = 1 − Σ_s ω_ps²/[ω(ω−ε_sΩ_s)], S = (R+L)/2, D = (R−L)/2, P = 1 − Σ_s ω_ps²/ω², K_⊥ = S, K_∧ = −iD, K_∥ = P.

**What is wrong in ERRATA-01:** its replacement quartic

```
N⁴ − N²[S sin²θ + P(1 + cos²θ)] + PS = 0
```

is not the Appleton–Hartree equation. It produces complex (non-physical) roots for representative plasma parameters at θ = 0 and π/4, and its stated limits are incorrect — θ = 0 does **not** give N² = RL/S (that is the perpendicular extraordinary mode; RL/S is not the parallel result either). Verified numerically against the full Stix ε-tensor dispersion det[x(I − n̂n̂) − ε] = 0.

**Correct dispersion relation (Level A; src: B50 Stix *Waves in Plasmas* §1; B41 Gurnett & Bhattacharjee):**

```
(S sin²θ + P cos²θ) N⁴ − [RL sin²θ + PS(1 + cos²θ)] N² + PRL = 0
```

equivalently the Appleton–Hartree angle form

```
tan²θ = −P (N²−R)(N²−L) / [(SN²−RL)(N²−P)]
```

**Limiting cases (derived, verified):**

- **θ = 0 (parallel propagation):** sinθ = 0, cosθ = 1 gives P·N⁴ − 2PS·N² + PRL = 0, i.e. N⁴ − 2S·N² + RL = 0 → N² = S ± √(S²−RL) = S ± D = **R, L** — the right- and left-hand circular polarizations (verified: roots 0.567, 0.033 for the test parameters).
- **θ = π/2 (perpendicular):** S·N⁴ − (RL+PS)·N² + PRL = 0 factorizes as (N²−P)(SN²−RL) = 0 → N² = **P** (ordinary mode, E ∥ **B**) or N² = **RL/S** (extraordinary mode; upper-hybrid resonance at S = 0) (verified: roots 0.062, 0.06237).
- **General θ:** the quartic is a quadratic in N² with A = S sin²θ + P cos²θ, B = RL sin²θ + PS(1+cos²θ), C = PRL; it reproduces the full ε-tensor roots at θ = 0, π/4, π/2.

**Cutoffs and resonances:** unchanged and consistent with §5.3.5 — cutoffs at R = 0, L = 0, P = 0; resonance at S = 0 (upper hybrid) for perpendicular propagation and cyclotron harmonics for parallel propagation.

**Discrepancy note:** the warm-plasma Vlasov/Z-function sentence in Inst-04 §5.3.3 is unaffected. The original installment's `P = S − u²`, `N² = P²/(S−u²)` block remains superseded (as ERRATA-01 correctly ruled); ERRATA-02's quartic is now the governing equation.

**Evidence level:** Level A (independent algebraic derivation + numerical verification against the full cold-plasma dielectric tensor at three propagation angles). **Affected file:** `PHYS-D36-Inst-04.md` (prose untouched; ERRATA-01 E-3 superseded).

---


![PHYS-D36 Plasma Physics: Plasma dispersion ω(k) (Bohm–Gross)](assets/plots/plasma_dispersion.png) <!-- asset:PHYS-D36-plasma_dispersion.png -->
## ERRATA-02-2 (MINOR) — E-5j location correction

**Location:** `installments/PHYS-D36-ERRATA-01.md`, §ERRATA-5, item E-5j.

**Correction:** E-5j's location pointer is wrong. The "~5 MJ scale" yield claim is in **`installments/PHYS-D36-Inst-02.md` §2.5.3, line 94** ("yields approaching the ~5 MJ scale"), with the related unspecific "several megajoules" claim at **Inst-02 §2.4.9, line 68** — both citing [D36-B21]. `Inst-04` §5.5.4 (line ~263) contains no upper-yield claim (it states target gain ~1.5–1.9 and plant gain ≪ 1). The E-5j disposition itself (cite specific shots or hedge to "several megajoules") is unchanged; only the target location moves from Inst-04 §5.5.4 to **Inst-02 lines 68/94**. Affected file: `PHYS-D36-Inst-02.md`.

---

## Summary

| Item | Severity | Supersedes | Correction | Status |
|---|---|---|---|---|
| E-02-1 | MAJOR | ERRATA-01 E-3 quartic | Appleton–Hartree: (S sin²θ + P cos²θ)N⁴ − [RL sin²θ + PS(1+cos²θ)]N² + PRL = 0; limits θ=0 → R,L; θ=π/2 → P (O), RL/S (X) | Applied |
| E-02-2 | MINOR | ERRATA-01 E-5j location | NIF yield claims located at Inst-02 lines 68/94, not Inst-04 §5.5.4 | Applied |

**Status after this erratum:** all Stage-4 re-audit findings are dispositioned — the residual MAJOR is corrected and E-5j's location is fixed. Treatise ready for final re-audit; status may advance to `complete_audited` on confirmation.
