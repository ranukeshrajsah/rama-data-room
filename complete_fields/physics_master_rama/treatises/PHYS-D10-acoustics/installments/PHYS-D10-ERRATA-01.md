---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D10
---
# PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS

```
DOCUMENT ID:            PHYS-D10
DOCUMENT TYPE:          Errata installment (S4 protocol — corrections only;
                        original installment prose is NOT modified)
VERSION:                1.0
DATE ISSUED:            2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
APPLIES TO:             installments/PHYS-D10-Inst-07.md §7.4.2;
                        installments/PHYS-D10-Inst-10.md §10.3;
                        installments/PHYS-D10-Inst-11.md §13.1, §13.2, §12.8
SOURCE AUDIT:           audit/PHYS-D10_AUDIT.md findings F-01..F-05
```

**Errata:** 01 · **Date:** 2026-11-24 · **Status:** issued to disposition audit findings F-01 (MAJOR), F-02, F-03 (MINOR); F-04/F-05 are documentation notes requiring no correction.

Per S4 protocol, the original installment text stands unmodified; this file carries the authoritative corrections. Readers should treat the corrected statements below as superseding the cited passages.

---


![PHYS-D10 Acoustics and Wave Mechanics: Driven oscillator steady-state amplitude](assets/plots/acoustic_resonance.png) <!-- asset:PHYS-D10-acoustic_resonance.png -->
## ERRATUM E-01 (MAJOR) — Critical-distance worked example, Inst-07 §7.4.2

**Location:** PHYS-D10-Inst-07.md, §7.4.2 "Absorption and the critical distance" (paragraph beginning "Absorption converts acoustic energy…").

**Error:** The reverberant-field quantity was computed as I_rev = 4W/(c₀ΣαS) = W/2758 and treated as an intensity [W/m²]. This expression is the steady-state *energy density* E = 4W/(c₀ΣαS) [J/m³], not intensity. Using it in the intensity balance produced r_c = 14.8 m — wrong by a factor ~9–18. The formula hints "r_c ≈ 0.14√(Q·V/T₆₀)" and the stray alternative "r_c ≈ 0.057√(W·T₆₀/V)" are both incorrect as printed (the first has a wrong coefficient; the second places source power W inside the radical, which is dimensionally inconsistent — critical distance is independent of source power since W cancels).

**Correct treatment.** For a room of volume V with total absorption ΣαS = 0.161V/T₆₀ (Sabine), source power W, directivity Q:

- Steady-state diffuse energy density: E = 4W/(c₀ΣαS) [J/m³].
- Diffuse-field intensity (energy flux onto a surface): I_rev = c₀E/4 = **W/ΣαS** [W/m²].
- Direct intensity: I_dir = WQ/(4πr²) [W/m²].

Setting I_dir = I_rev (intensity convention):

  r_c = √(Q·ΣαS/(4π)) = √(Q·0.161V/(4π·T₆₀)) ≈ **0.113√(Q·V/T₆₀)**·[m]  — intensity convention.

The more common **SPL convention** (equating L_p,dir = L_W + 10log(Q/4πr²) with L_p,rev = L_W + 10log(4/R), R = ΣαS) gives the standard closed form:

  r_c = √(Q·ΣαS/(16π)) = √(Q·R/(16π)) ≈ 0.057√(Q·V/T₆₀)

where the numerical coefficient carries implicit units (m^(-1/2)·s^(1/2) scaling folded into the constant).

**Corrected worked example** (200 m³ room, T₆₀ = 1.0 s, ΣαS = 0.161×200/1.0 = 32.2 m², Q = 1):

- Intensity convention: r_c = √(32.2/(4π)) = √2.563 = **1.60 m**.
- SPL convention: r_c = √(32.2/(16π)) = √0.641 = **0.80 m**.

The factor-of-two difference between conventions is the diffuse-field pressure–intensity relation (p_rms² = 4ρc·I_rev vs the plane-wave p² = ρc·I); both are legitimate definitions and both give r_c of order 1 m — consistent with the design rule that speech-critical distance in live rooms is ~1–3 m. The printed "reverberant field dominates beyond ~15 m" conclusion is wrong; the correct statement is "reverberant field dominates beyond ~1–2 m for an omnidirectional source in this room." Concert-hall design targets r_c ≈ 2–4 m for *directional* sources (Q > 1 raises r_c as √Q) — the original interpretive point survives but with corrected numbers.

**Unit check (corrected):** ΣαS [m²]; 4π dimensionless → r_c² [m²] → r_c [m] ✓. W cancels in the ratio — critical distance is source-power independent, a well-known and useful property.

**Propagation:** The wrong formula "r_c ≈ 0.14√(Q·V/T₆₀)" also appears in PHYS-D10-Inst-11.md §13.2 equation index (Part 7 list). Treat the index entry as superseded by this erratum: r_c = √(QR/(16π)), R = ΣαS = 0.161V/T₆₀.

## ERRATUM E-02 (MINOR) — Target strength of a hard sphere, Inst-10 §10.3

**Location:** PHYS-D10-Inst-10.md §10.3, sentence "a hard sphere of radius a has TS ≈ 10log(a²) for ka ≫ 1".

**Correction:** For a rigid sphere in the geometric regime the backscatter cross-section σ ≈ πa², so TS = 10log(σ/4π) = 10log(a²/4) = **10log(a²) − 6.02 dB**. The printed form overestimates TS by 6 dB. (For ka ≫ 1 the exact rigid-sphere solution oscillates about this geometric value; the −6 dB offset is the correct leading term.)

## ERRATUM E-03 (MINOR) — Glossary typo, Inst-11 §13.1

**Location:** PHYS-D10-Inst-11.md §13.1 glossary, sonar-levels entry.

**Correction:** "SL/TS/DT/TL — sonar levels [dB]" — the symbol list duplicated "DT" (appears as "DT, DT" in the sonar-levels cluster). DT = detection threshold; intended entries: SL (source level), TS (target strength), DT (detection threshold), TL (transmission loss), plus EL (echo level) where used.

## Documentation notes (no correction required)

- **F-04:** Bibliography entries #35 (Rossing, *The Science of Sound*) and #53 (Truesdell) are uncited in text — acceptable for a survey bibliography; noted for completeness.
- **F-05:** Inst-08 session-continuity flag (ix) suggested a possible dimensional problem in the Part-5 shock-distance formula (5.25). Audit verified (5.25) x̄ = 1/(βεk) = ρ₀c₀³/(βωp₀) is correct; since ε = p₀/(ρ₀c₀²) equals the acoustic Mach number M_a = u₀/c₀, the Inst-08 form x̄ = 1/(βkM_a) is identical. **Flag (ix) is withdrawn** — no defect exists.

## Verification

All corrections recomputed independently during audit (audit/PHYS-D10_AUDIT.md §B). E-01 changes one worked-example result and one formula; no other content in Inst-07 §7.4.2, Inst-10 §10.3, or Inst-11 is affected. Carried research flags (i)–(xii) are otherwise unchanged.
