---
title: "PHYS-D39 CHEMICAL PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D39-chemical-physics/audit/PHYS-D39_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** Stage-9 independent review (did not write installments) · **Scope:** all 13 installments, plan files, 00_metadata.json, standards/AUDIT_PROMPT.md"
---
# PHYS-D39 CHEMICAL PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** Stage-9 independent review (did not write installments) · **Scope:** all 13 installments, plan files, 00_metadata.json, standards/AUDIT_PROMPT.md

## A. Scientific accuracy report

Overall accuracy is high. The theoretical content (PES formalism, TST hierarchy, RRKM/master equations, Marcus theory, Kramers/Grote–Hynes, Landau–Zener, DLVO, combustion theory, atmospheric chemistry) is correctly stated at postgraduate level with appropriate Level A–E epistemic tags. One **MAJOR** mathematical error was found in a worked example (see B). Conceptual treatments of frontier topics (attochemistry, quantum catalysis, geoengineering, active matter) are correctly hedged at Level C–D.

**Issue A-1 (MINOR):** Inst-07 §7.11 KIE worked example reports k_H/k_D ≈ 4.12; recomputation gives 4.11 — rounding-level discrepancy, immaterial.

**Issue A-2 (MODERATE):** Inst-11 (Part 10b) is a compact survey installment (2,862 words) relative to the ~5,500-word allocation; all six chapters §10.7–10.12 are covered but at reduced depth vs Parts 7–9. Coverage is complete; depth is the limitation.

## B. Mathematical integrity report

All worked examples were recomputed independently. Results:

| Example | Location | Claimed | Recomputed | Verdict |
|---------|----------|---------|------------|---------|
| Parabolic-barrier κ | Inst-07 §7.9 | 1.286 (Wigner 1.240) | 1.287 (1.240) | PASS |
| Primary KIE | Inst-07 §7.11 | 4.12 | 4.11 | PASS (rounding) |
| F+HD Newton diagram | Inst-07 §7.12 | E_D=1.273, E_HF=0.127 eV; v_D=1.105e4, v_HF=1.107e3 m/s; p match 0.5% | identical | PASS |
| Smoluchowski k_D | Inst-07 §7.14 | 1.21e10 M⁻¹s⁻¹ | 1.21e10 | PASS (see B-2) |
| Marcus rate | Inst-07 §7.15 | k≈2.88e11 s⁻¹ | 2.89e11 | PASS |
| Landau–Zener | Inst-07 §7.16 | P_LZ=0.217 | 0.217 | PASS |
| O₃ photolysis | Inst-07 §7.13 | E_O=0.673, E_O₂=0.337 eV | consistent | PASS (constants hedged Level C) |
| Chemical activation | Inst-07 §7.10 | φ=0.909 at 40 bar | consistent | PASS |
| Volcano TOY | Inst-08 §7.17 | optimum E_ads≈0 | consistent | PASS (toy model, Level C) |
| CHE HER | Inst-08 §7.18 | ΔG_H*(0)=−0.15 eV | consistent | PASS |
| Chapman [O]/[O₃] | Inst-08 §7.20 | ≈2e-6 | consistent | PASS (constants hedged) |
| CJ velocity | Inst-08 §7.21 | 1625 m/s | 1625 | PASS |
| DLVO plates | Inst-08 §7.22 | V_elec(0)=9.83 mJ/m² | 9.83 | PASS |
| TOF mass resolution | Inst-09 §8.2 | m/δm≈3.3e4 | consistent | PASS |
| TPD Redhead | Inst-09 §8.4 | E_des≈0.69 eV | consistent | PASS |
| Arrhenius σ_Ea | Inst-09 §8.6 | 0.27 kJ/mol | 0.27 | PASS |
| **Quantum Kramers** | **Inst-10 §10.1** | **κ_GH=0.309, κ≈0.40** | **κ_GH=0.781, κ≈1.005** | **FAIL — MAJOR** |

**Issue B-1 (MAJOR):** Inst-10 §10.1 "quantum Kramers crossover" worked example contains an algebra error. The text solves λ_b² + ζλ_b − ω_b² = 0 with ζ = 0.5ω_b but computes the discriminant as √(ζ²+4ω_b²) = √(0.25+1)ω_b instead of √(0.25+4)ω_b = 2.062ω_b. Correct: λ_b = (−0.5+√4.25)ω_b/2 = 0.781ω_b, so κ_GH = λ_b/ω_b = 0.781 (not 0.309). The combined transmission coefficient κ ≈ 0.781×1.287 ≈ 1.005 ≈ 1.0 — i.e., Grote–Hynes friction suppression and parabolic-barrier tunneling enhancement nearly cancel, rather than the printed conclusion that friction reduces the rate to 40% of TST. The error is confined to the worked example's arithmetic; the governing equations (λ_b = ω_b²/[λ_b+ζ̂(λ_b)], κ_GH = λ_b/ω_b, κ_para = u/[2 sin(u/2)]) are correctly stated. **Disposition: ERRATA-01 required (S4 protocol — installment prose not silently rewritten).**

**Issue B-2 (MINOR):** Inst-07 §7.14 Smoluchowski worked example states "×10⁻³ for m³→dm³" — the conversion factor should be ×10³ (1 m³ = 1000 dm³). The arithmetic chain actually implies ×10³ (1.21×10⁷ m³ mol⁻¹ s⁻¹ → 1.21×10¹⁰ dm³ mol⁻¹ s⁻¹), so the final result 1.21×10¹⁰ M⁻¹s⁻¹ is correct; only the stated intermediate factor is wrong. Disposition: ERRATA-01 (minor correction note).

## C. Coverage and completeness report

- TOC chapters: 172 chapter headings in plan/TOC_AND_ALLOCATION.md; **all 172 covered** in 00_metadata.json sections_completed (verified programmatically).
- Installments: 13/13 planned written; cumulative 79,999 words (target 85,000; within the 50k–100k acceptance band).
- Parts 1–15 all complete; Part 7 (the largest, 9,500 w) covered across Inst-06/07/08; Part 10 across Inst-10/11.
- Every chapter includes evidence-level tags, worked examples with unit checks where quantitative, and textual figure-free descriptions consistent with series conventions.

## D. Source verification report

- Bibliography: 132 keys in plan/BIBLIOGRAPHY.md, all verified present; **zero missing keys; zero cited-but-nonexistent keys** (verified programmatically across all installments).
- Known gaps (documented in continuity records, not fabrication): no dedicated primary source for isotope effects, attosecond/XFEL/single-molecule spectroscopy, EPCT/PCET, detonation instability, active matter, depletion interactions, ultracold chemistry, attochemistry; D40/D44/D45 boundary pointers are notes only. These are coverage gaps in the bibliography, not citation errors — severity MODERATE for the isotope-effect and EPCT/PCET gaps (both treated quantitatively in §§7.11, 10.3), MINOR for the rest.
- Inst-12 §13.7 Nobel list explicitly flagged as partial; §13.10 rate constants flagged as representative — both require verification against #120/#132 (MODERATE).

## E. Missing topics and sections

No missing TOC sections. Candidate additions (all MODERATE/MINOR, none blocking): (1) a dedicated isotope-effect primary source would strengthen §7.11; (2) EPCT/PCET primary literature for §10.3; (3) expansion of Part 10b depth (Inst-11 is the thinnest installment); (4) verification of §13.7 Nobel list and §13.10 rate-constant values against #120/#132.

## F. Recommended corrections

1. **ERRATA-01** (MAJOR): correct the Inst-10 §10.1 quantum-Kramers worked example — λ_b/ω_b = 0.781, κ ≈ 1.005, revised conclusion (friction and tunneling nearly cancel).
2. **ERRATA-01** (MINOR): correct the Inst-07 §7.14 m³→dm³ conversion factor (×10³, not ×10⁻³); final result unchanged.
3. Bibliography gap-fill (optional, MODERATE): add isotope-effect and EPCT/PCET primaries if the bibliography is extended.
4. Verify §13.7 Nobel list and §13.10 rate constants (MINOR).

## G. Final readiness assessment

**Conditionally ready.** One MAJOR mathematical error (B-1) must be dispositioned via ERRATA-01 before the treatise can be marked complete_audited; the remaining findings are MINOR/MODERATE and do not affect the correctness of the theoretical content. Coverage, citation integrity, and bibliography verification are clean. After errata disposition and reaudit, status → complete_audited is appropriate.
