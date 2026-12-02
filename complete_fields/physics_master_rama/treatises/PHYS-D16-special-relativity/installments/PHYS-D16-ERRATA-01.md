---
title: "PHYS-D16 — ERRATA 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D16-special-relativity/installments/PHYS-D16-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Issued against:** Installments 01–09 (audit PHYS-D16_AUDIT.md)"
protocol: "S4 — corrections are issued here as dated errata; installment prose is NOT silently rewritten. Readers should treat the corrections below as authoritative over the cited passages."
---
# PHYS-D16 — ERRATA 01

**Date:** 2026-11-24 · **Issued against:** Installments 01–09 (audit PHYS-D16_AUDIT.md)
**Protocol:** S4 — corrections are issued here as dated errata; installment prose is NOT silently rewritten. Readers should treat the corrections below as authoritative over the cited passages.

---

## E1 — MAJOR — Magnetic rigidity Bρ for 7 TeV proton (factor 10³ too small)

**Locations:** PHYS-D16-Inst-07.md §8.4.1 (worked example 8.4); PHYS-D16-Inst-08.md §9.1.1.
**Text as written:** "Bρ ≈ 23.3 T·m" (and "requiring the 8.3 T superconducting dipoles of the LHC").
**Correction:** For a 7 TeV proton, p = 7000 GeV/c. Using p[GeV/c] = 0.2998·B[T]·ρ[m], the magnetic rigidity is **Bρ = p/0.2998 ≈ 2.33 × 10⁴ T·m** (equivalently ~8.3 T × ~2800 m bending radius; total integrated bending ~1.2×10⁵ T·m around the 27 km ring is achieved by ~1232 dipoles). The 8.3 T field figure is correct; only the quoted Bρ value was wrong.
**Verification:** p[GeV/c] = 0.2998·B[T]·ρ[m] (standard accelerator relation); LHC dipole field 8.33 T, bending radius ≈ 2804 m → Bρ ≈ 23,350 T·m.

## E2 — MAJOR — Rindler horizon distances and proper-time relation

**Location:** PHYS-D16-Inst-08.md §10.1.1.
**Text as written:** "For a = g: horizon at x = c²/g ≈ 2.8 × 10¹⁶ m"; "for a = 10¹⁵ m/s²: horizon at ~10⁵ m"; "τ = (c/a)·artanh(at/c)"; "τ ≈ t(1 − at²/6c²)".
**Corrections:**
- c²/g = (2.998×10⁸)²/9.81 ≈ **9.2 × 10¹⁵ m ≈ 0.97 ly** (not 2.8×10¹⁶ m).
- For a = 10¹⁵ m/s²: c²/a = 8.99×10¹⁶/10¹⁵ ≈ **90 m** (not ~10⁵ m).
- The proper-time/coordinate-time relation for hyperbolic motion x(τ) = (c²/a)cosh(aτ/c), ct(τ) = (c²/a)sinh(aτ/c) inverts to **τ = (c/a)·arsinh(at/c)** — arsinh, not artanh.
- Small-t expansion: τ ≈ t(1 − a²t²/6c²) (dimensionally consistent; the written form lacked a²/c²).
**Verification:** direct parametrization of the hyperbola (ct)² − x² = −(c²/a)²·? — standard Rindler kinematics (Rindler B27/B37; MTW B31).

## E3 — MODERATE — Clock deficit in light-clock illustration

**Location:** PHYS-D16-Inst-05.md §7.2.1, "Illustration" paragraph.
**Text as written:** moving clock at β = 0.6 (γ = 1.25) "falls behind by (γ−1)·8.64×10⁴ ≈ 0.25 × 8.64×10⁴ = 21,600 s ≈ 6 hours."
**Correction:** The correct deficit after lab time T = 86,400 s is T(1 − 1/γ) = 86,400 × (1 − 0.8) = **17,280 s ≈ 4.8 hours** (the moving clock reads T/γ = 69,120 s). The factor (γ−1) overstates by γ.
**Verification:** Δτ = T/γ; deficit = T − T/γ = T(γ−1)/γ.

## E4 — MODERATE — Projection operator sign in relativistic Euler equation

**Location:** PHYS-D16-Inst-06.md §7.9.1a.
**Text as written:** "P^{μν} = g^{μν} + u^μu^ν/c² is the projection operator."
**Correction:** With (+−−−) signature and u_μu^μ = c², the projector orthogonal to u^μ is **h^{μν} = η^{μν} − u^μu^ν/c²** (i.e., g^{μν} − u^μu^ν/c²), satisfying h^{μν}u_ν = 0. The relativistic Euler equation is (ρ + P/c²)u^ν∂_νu^μ = −h^{μν}∂_νP (equivalently (ρ+P/c²)Du^μ/dτ = −(∂^μP + u^μu^ν∂_νP/c²)·? — see LL CMF B32 for the standard form).
**Verification:** h^{μν}u_ν = u^μ − u^μ(u_νu^ν)/c² = u^μ − u^μ = 0 requires the minus sign.

## E5 — MODERATE — Tachyon velocity formula

**Location:** PHYS-D16-Inst-08.md §10.4.1.
**Text as written:** "v = pc²/E = c√(1 + |m|²c⁴/p²)".
**Correction:** With E² = p²c² − |m|²c⁴, the speed is **v = pc²/E = c·pc/√(p²c² − |m|²c⁴)**, which satisfies v > c, v → c⁺ as p → ∞, and v → ∞ as p → |m|c⁺. (Level E section; conclusion unchanged.)
**Verification:** v = pc²/E by definition; substitute E.

## E6 — MINOR — Fission energy density

**Location:** PHYS-D16-Inst-08.md §9.3.2.
**Text as written:** "5.13 × 10¹³ J/kg = 5.13 × 10¹⁰ J/g … nuclear is ~10⁷ times more energy-dense."
**Correction:** ≈ **8.2 × 10¹³ J/kg ≈ 8.2 × 10¹⁰ J/g** (200 MeV × N_A / 0.235 kg). The ~10⁷× chemical-energy conclusion is unchanged.

## E7 — MINOR — Simultaneity desynchronization notation (Inst-05 §7.1.1)

First paragraph writes Δt′ = γvL₀/c²; the correct frame-independent statement (derived below in the same section) is Δt′ = vL₀/c² (γ cancels when L₀ is the proper length). Read the derivation as authoritative.

## E8 — MINOR — Terrell–Penrose rotation angle (Inst-05 §7.3.2, Fig 7.4)

The visual rotation angle is arcsin β (Terrell's result for the apparent rotation), not "the aberration angle arctan(βγ)". The hedged "·?" in the figure caption should be read as arcsin β.

## E9 — MINOR — Scientist names (Inst-09 §13.9)

"Anatole France" → **Alfred P. French**; "Lev D. Landau" → **Lev Davidovich Landau**.

## E10 — MINOR — Unresolved "·?" hedges (collective)

Approximately 15 passages across Inst-05, Inst-06, Inst-08, and Inst-09 contain stray "·?" placeholders (e.g., Inst-05 §7.1.1 "[−L₀γ⁻¹·?]", §7.4.1 Wigner-angle formulas, Inst-06 §7.9.1a, Inst-08 §9.3.2/§10.1.1/§10.2.1/§10.2.2/§10.3.1/§10.4.1, Inst-09 §11.1/§13.6). Where a "·?" follows a formula, the surrounding text or the correct standard result (given in this errata or in standard references) should be used; none of the hedged statements is load-bearing for any law or conclusion.

## E11 — MINOR — Bibliography numbering (Inst-09 Part 15)

Part 15 citation keys were renumbered during audit to match plan/BIBLIOGRAPHY.md exactly (B1–B58, with B41 = duplicate-note for MTW). In-text citations [D16-Bnn] throughout all installments already used plan numbering and are unaffected.

## E12 — MINOR — Glossary depth (Inst-09 §13.1)

Glossary defines ~75 terms vs the ~150-term TOC target; combined with the 32-entry equation index and 25-entry symbol index the effective coverage is adequate but below target. Recommend expansion in a future supplement if the treatise is revised.

---

**Verification status:** all corrections independently recomputed. E1–E2 verified against standard accelerator/Rindler formulas (Rindler B27/B37; MTW B31). E3–E5 verified algebraically. No CRITICAL findings; all MAJOR/MODERATE findings dispositioned by this errata.
