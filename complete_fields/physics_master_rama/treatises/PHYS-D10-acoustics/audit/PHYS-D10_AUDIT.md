---
title: "PHYS-D10 ACOUSTICS & WAVE MECHANICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/audit/PHYS-D10_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per standards/AUDIT_PROMPT.md · **Scope:** installments/PHYS-D10-Inst-01..11.md (62,984 words), plan/, 00_metadata.json"
---
# PHYS-D10 ACOUSTICS & WAVE MECHANICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per standards/AUDIT_PROMPT.md · **Scope:** installments/PHYS-D10-Inst-01..11.md (62,984 words), plan/, 00_metadata.json

## A. Scientific accuracy report

Overall accuracy is high. The conservation-law derivation chain, impedance framework, decibel arithmetic, Sabine/Eyring bookkeeping, sonar equation, elastic-wave taxonomy, and nonlinear hierarchy are all stated correctly with appropriate evidence levels. Spot-checks of ~20 worked examples across Inst-01..11 recomputed cleanly (see §B). One significant error found (F-01 below) in the critical-distance worked example; one moderate numerical imprecision (F-02); minor editorial issues (F-03..F-05). No fabricated physics, no invented citations, no misrepresented laws detected.

## B. Mathematical integrity report

Recomputed worked examples (all units checked):

| Location | Example | Result | Verdict |
|----------|---------|--------|---------|
| Inst-05 §5.11.5 | Shock distance x̄ = ρ₀c₀³/(βωp₀), 131 dB pk, 1 kHz | ~64 m | ✓ correct; formula (5.25) dimensionally and physically consistent |
| Inst-06 §6.6/6.7 | Modal density 132 m³ room, f_sch ≈ 116 Hz | ✓ | correct (Weyl + Schroeder agree ~15%) |
| Inst-07 §7.1.5 | Fresnel zone barrier, 1 kHz L=100 m | r_F1 = 4.14 m | ✓ |
| Inst-07 §7.3.4 | Duct mode f=2 kHz, f_c=857.5 Hz | c_ph=379.7, c_g=309.8 m/s, c_ph·c_g=c₀² | ✓ |
| Inst-07 §7.4.3 | 5×4×3 m room modal spacing | dN/df=1.87e-5 f², f_sch=163 Hz | ✓ |
| Inst-07 §7.4.2 | **Critical distance 200 m³, T₆₀=1 s** | **14.8 m — WRONG** | **F-01** |
| Inst-07 §7.5.3 | Minnaert resonance 100 μm bubble | ~32.6 kHz | ✓ |
| Inst-07 §7.6.5 | Steel plate P/S/R arrivals | 171/320/345 μs | ✓ |
| Inst-08 §7.7.5 | Shock distance 110 dB 100 Hz | ~7.2 km | ✓ (consistent with (5.25)) |
| Inst-08 §7.9.2 | Helmholtz bottle 500 cm³ | 183 Hz | ✓ |
| Inst-08 §7.10.3 | Doppler carotid 5 MHz, 3.5 kHz | 0.539 m/s | ✓ |
| Inst-09 §8.2.1 | Mic sensitivity 12.5 mV/Pa, 80 dB | 2.5 mV | ✓ |
| Inst-10 §10.2.1 | Lamb wave 2 mm Al, 100 kHz | c_ph≈1399 m/s, kh≈0.90 | ✓ (thin-plate approx marginal — flagged in text) |
| Inst-10 §10.11.1 | Energy diffusion 200 m³ room | D_E≈436 m²/s, L_diff≈20.9 m | ✓ |

**F-01 (MAJOR) — Inst-07 §7.4.2, critical-distance worked example.** The text computes the reverberant "intensity" as I_rev = 4W/(c₀ΣαS) = W/2758. But 4W/(c₀ΣαS) has units of energy density [J/m³], not intensity [W/m²] — it is E, not I. The correct diffuse-field intensity is I_rev = c₀E/4 = W/ΣαS = W/32.2 = 0.0311 W/m² per W. Setting I_dir = W/(4πr²) = I_rev gives r_c = √(ΣαS/4π) = √(32.2/12.57) = **1.60 m** (intensity convention) — not 14.8 m. The SPL convention (L_p,dir = L_p,rev with L_p,rev = L_W + 10log(4/R)) gives r_c = √(QR/(16π)) ≈ **0.80 m** for Q=1. The published 14.8 m is wrong by a factor ~9–18. Compounding this, the quoted formula "r_c ≈ 0.14√(Q·V/T₆₀)" is itself suspect: the standard coefficient is ≈0.057 (r_c = 0.057√(QV/T₆₀) with implicit units; equivalently √(QR/(16π)) with R=0.161V/T₆₀). The stray alternative "r_c ≈ 0.057√(W·T₆₀/V)" is also dimensionally wrong (WT/V is energy density, not area). Propagates to: Inst-07 session record (historical, leave), Inst-11 §13.2 equation index (lists the wrong 0.14 formula), Inst-11 §12.8 flag (vii) disposition.

**F-02 (MINOR→MODERATE) — Inst-10 §10.3 target strength.** "A hard sphere of radius a has TS ≈ 10log(a²) for ka ≫ 1" omits the −6 dB geometric factor: σ ≈ πa² → TS = 10log(σ/4π) = 10log(a²/4) = 10log(a²) − 6.02 dB.

**F-03 (MINOR) — Inst-11 §13.1 glossary** contains "DT, DT," duplication typo in the sonar-levels entry.

**F-04 (MINOR) — bibliography coverage.** Entries #35 (Rossing *Science of Sound*) and #53 (Truesdell) are listed but never cited in text; acceptable for a survey bibliography but noted.

**F-05 (MINOR) — Inst-08 session record flag (ix)** incorrectly suggested the Part-5 shock-distance formula might be dimensionally incomplete. Audit verifies (5.25) x̄ = 1/(βεk) = ρ₀c₀³/(βωp₀) is correct and dimensionally consistent; since ε = p₀/(ρ₀c₀²) = M_a (acoustic Mach number), Inst-08's x̄ = 1/(βkM_a) is identical. Flag (ix) withdrawn — no correction needed.

## C. Coverage and completeness report

All 15 TOC parts and all listed sections (§1.1–§15.2) are present. TOC_AND_ALLOCATION.md has been updated with the actual 11-installment mapping and a dated correction note. **Word count: 62,984 vs 75,000 target (~16% shortfall)**, concentrated in Parts 8–15 which were compressed relative to plan (Part 8: ~4,200 vs 5,250 planned; Part 9: included in Inst-09; Part 10: 4,500 vs 5,500; Parts 11–15: 5,888 vs 7,500). Coverage of every TOC subsection is present; the shortfall is depth, not missing sections. MODERATE finding — recommend accepting with note or commissioning a supplementary depth installment.

Perceptual acoustics (§7.12) is introductory by design — appropriate given psychoacoustics is a separate domain; waived.

## D. Source verification report

All [D10-Bnn] citation keys used in installments verified against plan/BIBLIOGRAPHY.md: **zero invented keys** (script-checked all 11 files). Cited keys span B18–B55 plus primaries #1–#20. Bibliography entries are real, verifiable works with correct authors/years/venues. Tier-3 standards entries (ISO/IEC/ANSI/ICAO/CTBTO/CODATA) are correctly identified as standards/documentation classes. No fabricated DOIs or page numbers detected.

## E. Missing topics and sections

No TOC-mandated section is missing. Gaps relative to a maximal survey (all minor, none blocking): (i) no dedicated treatment of audibility/detection thresholds vs hearing conservation (partially in §7.12); (ii) architectural-acoustics material tables are abbreviated vs Kuttruff's depth; (iii) no coverage of acoustic emission testing as a distinct NDT modality (mentioned in glossary only); (iv) seismo-acoustic coupling mentioned but not developed (appropriate — D37 boundary). All are MODERATE-at-most omissions consistent with the word budget.

## F. Recommended corrections

1. **F-01 (MAJOR):** Issue errata correcting Inst-07 §7.4.2 — replace I_rev = 4W/(c₀ΣαS) with I_rev = W/ΣαS (or present energy-density and intensity forms distinctly), recompute r_c ≈ 1.6 m (intensity) / 0.80 m (SPL), correct the formula to r_c = √(QR/(16π)) ≈ 0.057√(QV/T₆₀), and propagate the correction note to Inst-11 §13.2. Do NOT silently rewrite Inst-07 (S4 protocol).
2. **F-02:** Errata note for Inst-10 §10.3: TS = 10log(a²/4) for a hard sphere (−6 dB correction).
3. **F-03:** Errata note for Inst-11 §13.1 glossary typo.
4. **F-04/F-05:** No action (documentation notes).
5. Word-count shortfall: accept with justification (coverage complete; depth adequate for treatise level) OR commission supplementary installments — decision deferred to corpus owner.

## G. Final readiness assessment

**audited_with_flags → complete_audited pending errata disposition.** One MAJOR mathematical error (F-01) and two MINOR items require errata; no CRITICAL errors; no fabricated sources; coverage complete. After ERRATA-01 is issued and verified, the treatise is ready for `complete_audited` status with residual notes: word-count shortfall accepted, §7.12 scope boundary documented, bibliography uncited entries noted.
