---
title: "PHYS-D25 — ERRATA 01 (dated corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/installments/PHYS-D25-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Status:** authoritative correction record · **Basis:** `audit/PHYS-D25_AUDIT.md` (ERRATA E1–E12) and `standards/STANDARDS_ADDENDUM.md` S4 (no silent edits — corrections are recorded here, not by rewriting installment prose)."
scope: "all audit errata E1–E12 plus the moderate items folded into E6–E8. Every entry gives: original claim & location → correct value with derivation/verification → evidence level → affected file."
re_verification: "all corrected numbers below were recomputed independently on 2026-11-24 (Python, float64) and agree with the audit."
---
# PHYS-D25 — ERRATA 01 (dated corrections)

**Date:** 2026-11-24 · **Status:** authoritative correction record · **Basis:** `audit/PHYS-D25_AUDIT.md` (ERRATA E1–E12) and `standards/STANDARDS_ADDENDUM.md` S4 (no silent edits — corrections are recorded here, not by rewriting installment prose).
**Scope:** all audit errata E1–E12 plus the moderate items folded into E6–E8. Every entry gives: original claim & location → correct value with derivation/verification → evidence level → affected file.
**Re-verification:** all corrected numbers below were recomputed independently on 2026-11-24 (Python, float64) and agree with the audit.

---

## MAJOR corrections

### E1 — CHSH worked example, Inst-02 §2.13 (Inst-02 lines 231–238)

**Original claim:** settings a = ẑ, a′ = x̂, b = (ẑ+x̂)/√2, **b′ = (ẑ−x̂)/√2** give E-values (−0.7071, −0.7071, −0.7071, +0.7071) and S = −2.828 ≈ −2√2.
**What is actually true (verified):**
- E(a,b) = −ẑ·b = −1/√2; E(a,b′) = −ẑ·b′ = −1/√2; E(a′,b) = −x̂·b = −1/√2; E(a′,b′) = −x̂·b′ = **+1/√2** (the text's E-values are themselves correct).
- But S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′) = (−c) − (−c) + (−c) + (+c) = **0**, and the displayed sum "(−0.7071) − (−0.7071) + (−0.7071) + (0.7071)" equals **0**, not −2.828. The stated conclusion is not entailed.
**Correction (two valid fixes; prefer (i)):**
- (i) Keep a = ẑ, a′ = x̂, b = (ẑ+x̂)/√2 and change **b′ → (x̂−ẑ)/√2 = −(ẑ−x̂)/√2**. Then E(a,b) = E(a′,b) = E(a′,b′) = −1/√2 and E(a,b′) = +1/√2, giving S = (−c) − (+c) + (−c) + (−c) = −4/√2 = **−2√2 ≈ −2.828** — Tsirelson bound saturated.
- (ii) Substitute the Inst-08 §7.1 equatorial settings a = 0° (x̂), a′ = 90° (ŷ), b = 45°, b′ = 135°, for which all |E| = 1/√2 with signs giving S = −2√2 (already computed correctly in Inst-08).
**Evidence level:** Level A (direct recomputation; singlet E(a,b) = −a·b and Tsirelson bound [D25-B78]).
**Affected file:** `installments/PHYS-D25-Inst-02.md` (§2.13 worked example). Metadata: no erroneous propagation (Inst-02's claim is prose-only).

### E2 — CHSH worked example, Inst-04 §4.8 (Inst-04 line 144)

**Original claim:** for a = x̂, a′ = ŷ, b = (x̂+ŷ)/√2, b′ = (x̂−ŷ)/√2, "E(a,b) = E(a′,b′) = −1/√2 and E(a,b′) = E(a′,b) = +1/√2, so S = −2√2."
**What is actually true (verified):**
- Correct E-values under the *stated* settings: E(a,b) = −1/√2, E(a,b′) = **−1/√2** (not +1/√2 — x̂·b′ = +1/√2 ⇒ E = −1/√2), E(a′,b) = **−1/√2** (not +1/√2), E(a′,b′) = +1/√2.
- With the text's own (wrong) E-values, S = (−c) − (+c) + (+c) + (−c) = −2c = **−√2 ≈ −1.414**, not −2√2 — the displayed "−1/√2 − 1/√2 − 1/√2 − 1/√2" misapplies the CHSH sign pattern.
- With the *correct* E-values under the stated settings, S = (−c) − (−c) + (−c) + (+c) = **0** — the settings themselves do not saturate the bound.
**Correction:** change b′ to **b′ = (ŷ−x̂)/√2 = −(x̂−ŷ)/√2** (i.e., the 135° equatorial direction, as in Inst-08). Then E(a,b) = −1/√2, E(a,b′) = +1/√2, E(a′,b) = −1/√2, E(a′,b′) = −1/√2, and S = (−c) − (+c) + (−c) + (−c) = **−2√2 ≈ −2.83**. Alternatively adopt the Inst-08 equatorial settings verbatim.
**Evidence level:** Level A (direct recomputation; same class of template error as E1).
**Affected file:** `installments/PHYS-D25-Inst-04.md` (§4.8). No metadata propagation.

### E3 — Weak-value worked example, Inst-09 §7.7 (Inst-09 lines 51–56; propagated to `00_metadata.json`)

**Original claim:** pre |ψ_i⟩ = (|0⟩+|1⟩)/√2, Â = P_0, post |ψ̃_f⟩ = |0⟩ − (1−δ)|1⟩, δ = 0.01: overlap "δ/2 = 0.005"; P ≈ 1.26×10⁻⁵ (~1 in 79,000); A_w = √2/δ ≈ 141.42.
**Correct derivation (verified):**
- Overlap: ⟨ψ̃_f|ψ_i⟩ = [1·1 + (−(1−δ))·1]/√2 = **δ/√2** ≈ 7.071×10⁻³ — the installment's "δ/2" is wrong (missing 1/√2 from |ψ_i⟩).
- Postselection probability: P = |⟨ψ_f|ψ_i⟩|² = (δ²/2)/(1+(1−δ)²). At δ = 0.01: (5×10⁻⁵)/1.9801 = **2.525×10⁻⁵ ≈ 2.53×10⁻⁵ — about 1 run in 39,600** (not 1.26×10⁻⁵ / 79,000).
- Weak value: ⟨ψ̃_f|P_0|ψ_i⟩ = ⟨ψ̃_f|0⟩⟨0|ψ_i⟩ = 1·(1/√2) = 1/√2. A_w = (1/√2)/(δ/√2) = **1/δ = 100** at δ = 0.01 (not √2/δ ≈ 141.42).
- The physics conclusion is unchanged: A_w = 100 still exceeds the eigenvalue bound {0,1} — a valid anomalous weak value.
**Evidence level:** Level A (direct recomputation; AAV weak-value formalism [D25-B112]).
**Affected files:** `installments/PHYS-D25-Inst-09.md` (§7.7 worked example — prose not rewritten; this erratum is authoritative). `00_metadata.json` experiments entry was already corrected in place on 2026-11-24 (line ~519 records A_w = 1/δ = 100, P ≈ 2.53×10⁻⁵ with a correction note).

### E4 — CSL collapse-heating numbers, Inst-05 §5.6(c,d) (Inst-05 lines 136–142)

**Original claim (c):** "dE/dt ~ 10⁻³⁶ J/s ~ 10⁻¹⁷ eV/s" for a nucleon; "a gram of material would gain ~10⁻¹⁴ J/s ~ 10⁻⁷ W."
**Correct values (verified):**
- Per nucleon: dE/dt = λ₀ℏ²/(4r_C²m₀) = (10⁻¹⁶)(1.055×10⁻³⁴)²/[4(10⁻⁷)²(1.67×10⁻²⁷)] ≈ **1.7×10⁻⁴⁴ J/s ≈ 1.0×10⁻²⁵ eV/s** — off by ~8 orders of magnitude from the claim.
- Per gram: λ₀ℏ²M/(2m₀²r_C²) ≈ **2.0×10⁻²⁰ J/s = 2.0×10⁻²⁰ W** (J/s = W; the "10⁻¹⁴ J/s ~ 10⁻⁷ W" line has a 10⁷ unit error: 10⁻¹⁴ J/s is 10⁻¹⁴ W, and even that is wrong).
- Aside in (d): "about 20 pW per kilogram-scale sample" is off by ~10⁶; correct is **≈ 2×10⁻⁵ pW per kg** (2×10⁻²⁰ J/s per gram → 2×10⁻¹⁷ W per kg → 2×10⁻⁵ pW/kg).
- The headline result of (d) itself — 2.0×10⁻²⁰ J/s ≈ 0.12 eV/s per gram — **is correct** and is consistent with the corrected (c).
**Evidence level:** Level C (canonical GRW-era parameters; convention-dependent prefactor) for the numbers; Level A for the scaling dE/dt ∝ λ₀M/r_C².
**Affected file:** `installments/PHYS-D25-Inst-05.md` (§5.6(c) and the pW aside in §5.6(d)). No metadata propagation (the metadata CSL-heating entry records the correct 2×10⁻²⁰ J/s value).

### E5 — Quantum-Darwinism entropies, Inst-04 §4.5 (Inst-04 line 118)

**Original claim:** ρ_F = ½(|0⟩⟨0|^⊗m + |1⟩⟨1|^⊗m) is "maximally mixed, S(ρ_F) = m bits"; ρ_SF "is classical-quantum with S(ρ_SF) = m bits"; hence I(S:F) = 1 + m − m = 1 bit.
**What is actually true:**
- ρ_F is a mixture of **two orthogonal pure states** — eigenvalues {½, ½} — so S(ρ_F) = **1 bit for any m ≥ 1**, independent of m. It is *not* the maximally mixed state on the m-qubit fragment (that would be I/2^m, entropy m bits); the two classical branches |0⟩^⊗m and |1⟩^⊗m span only a 2-dimensional subspace.
- ρ_SF likewise has two orthogonal classical branches ⇒ S(ρ_SF) = **1 bit**, not m bits.
- Correct computation: I(S:F) = S(ρ_S) + S(ρ_F) − S(ρ_SF) = 1 + 1 − 1 = **1 bit** — the stated final answer survives; the redundancy conclusion R_δ = N = 100 is unchanged.
**Evidence level:** Level A (von Neumann entropy of a two-branch classical-quantum state; direct computation).
**Affected file:** `installments/PHYS-D25-Inst-04.md` (§4.5 worked example). No metadata propagation (metadata already states "I(S:F) = 1 bit independent of fragment size").

---


![PHYS-D25 Foundations of Quantum Theory: Double-slit intensity λ=550 nm, d=50 µm](assets/plots/which_way.png) <!-- asset:PHYS-D25-which_way.png -->
## MODERATE corrections

### E6 — KCBS value gloss, Inst-02 §2.9.3 (Inst-02 line 112)

**Original claim:** "violating a noncontextual bound of −3 down to ≈ −3.94 (**= −√5** for the optimal state)."
**Correction:** the quantum minimum is **5 − 4√5 ≈ −3.944** (as correctly stated in Inst-04 §4.8, Inst-05 §5.4, and in the same sentence's "≈ −3.94"). **−√5 ≈ −2.236** is the pentagon's Lovász number ϑ(G) — the E-graph quantity used correctly in Inst-08 §7.8 and Inst-10 §10.4. The "= −√5" gloss conflates the inequality value with the graph bound.
**Evidence level:** Level A (KCBS [D25-B90, B91]; pentagon exclusivity graph α = 2 vs ϑ = √5).
**Affected file:** `installments/PHYS-D25-Inst-02.md`.

### E7 — Dust-grain decoherence intermediate values, Inst-04 §4.5 (Inst-04 lines 108–116)

**Original claims:** thermal de Broglie wavelength of N₂ "≈ 6.0×10⁻¹¹ m"; collision cross-section π(10⁻⁶)² m² "for the 0.5 μm grain."
**Corrections (verified):**
- λ_N₂ = h/√(2πm_N₂k_BT) = 6.626×10⁻³⁴/√(2π·4.65×10⁻²⁶·1.38×10⁻²³·300) ≈ **1.9×10⁻¹¹ m** (~3× smaller than quoted).
- π(10⁻⁶)² = π·(1 μm)² is the cross-section for a **1-μm-radius** grain; for the stated r = 0.5 μm the value is π(0.5×10⁻⁶)² ≈ 7.85×10⁻¹³ m² (~4× smaller).
- Recomputed with corrected values: Λ ≈ 9.0×10¹⁵ s⁻¹, Γ ≈ 2.5×10²⁵ s⁻¹, **τ_dec ≈ 4×10⁻²⁶ s** — consistent with the audit's ~10⁻²⁶–10⁻²⁵ s and the installment's declared Level-C order-of-magnitude. The final headline τ_dec ~ 10⁻²⁵ s stands.
**Evidence level:** Level C (order-of-magnitude estimate; formalism Level A).
**Affected file:** `installments/PHYS-D25-Inst-04.md`.

### E8 — Aspect-paper attribution conflation, Inst-08 §8.1 vs Inst-02 §2.7.2

**Original claims (Inst-08 line 131):** "The 1981 experiment ([D25-B46], PRL 49, 91) ... measuring S = 2.697 ± 0.015 — a violation ... by ~46 standard deviations" and "the 1982 experiment ([D25-B47]) ... measured S = 2.697 ± 0.015 again."
**Corrections:**
- **S = 2.697 ± 0.015 is the Aspect–Dalibard–Roger result — B47 (December 1982, PRL 49, 1804).** B46 is the earlier Aspect–Grangier–Roger paper (January 1982, PRL 49, 91) with different statistics; attributing 2.697 to B46 conflates the two papers.
- **~46σ is the naive figure (2.697−2)/0.015.** Systematics-aware analyses quote ≈13σ; the naive number should be flagged as such.
- Inst-02 §2.7.2's account (B46 ≈5σ; B47 time-varying analyzers) is the more accurate one — harmonize Inst-08 to it.
**Evidence level:** Level B (journal records; citation audit).
**Affected file:** `installments/PHYS-D25-Inst-08.md` (§8.1). Also harmonized under E11.

### E9 — Part-13 archive tables, Inst-011 §13 — DEFERRED

**Audit finding:** Inst-011 §13 promised glossary definitions plus scientist/experiment/interpretation tables; only pointers ("compile from metadata arrays") were delivered. **Disposition per errata plan:** handled by a **separate expansion installment** (`PHYS-D25-Inst-012.md`, ~1,500–2,000 words producing the archive tables), not by this errata document. This erratum stands as the dated record that E9 is open pending that installment.
**Affected file:** `installments/PHYS-D25-Inst-011.md` (no prose change here).

### E10 — Gleason venue, Inst-04 §4.1 (Inst-04 line 49 and BIBLIOGRAPHY-GAPS note line 249)

**Original claim:** "Gleason 1957, *J. Math. Mech.* 6, 885–893."
**Correction:** correct venue is **Indiana Univ. Math. J. 6, 885–893 (1957)** — matching the corrected [D25-B76] bibliography entry.
**Evidence level:** Level A (bibliographic fact).
**Affected file:** `installments/PHYS-D25-Inst-04.md`.

### E11 — Cross-installment numeric inconsistencies

| Quantity | Inst-02 | Inst-08 | Correct value |
|---|---|---|---|
| Freedman–Clauser significance | "roughly four standard deviations" (§2.7.1) | "~6σ" (§8.1) | literature ~5–6σ; harmonize to "~5–6σ" |
| Weihs station separation | "800 m fiber separation" (§2.7.3) | "~400 m" (§8.1) | actual measurement-station separation ~400 m; harmonize to ~400 m |

**Evidence level:** Level B.
**Affected files:** `installments/PHYS-D25-Inst-02.md`, `installments/PHYS-D25-Inst-08.md`. (TOC ACTUAL MAPPING "75,999" vs actual 75,998 — trivial, noted for the record.)

### E12 — Stale pending-key list, Inst-011 §15

**Original state:** Inst-011 §15 carries the consolidated pending-key list and cites "111 verified entries, B01–B111."
**Correction (resolved by audit, recorded here):** the pending list is fully resolved — audit additions **B112–B146** (35 verified entries) now cover all flagged works (AAV 1988 B112, Hosten–Kwiat B114, Resch B115, Kim eraser B118, Denkmayr B120, Howard B122, Veitch B123, Popescu–Rohrlich B124, Sun B125, Bose B127, Marletto–Vedral B128, Eberhard B129, DeWitt B131, Cramer B132, Gell-Mann–Hartle B134, Penrose/Diósi B141, etc.); remaining items waived with justification in `audit/PHYS-D25_AUDIT.md` §D. Bibliography now stands at **146 entries**. Future readers should treat Inst-011 §15's pending list and "111 entries" count as superseded by this erratum + the audit.
**Evidence level:** Level A (bibliographic; verified against journal records).
**Affected file:** `installments/PHYS-D25-Inst-011.md` (prose not rewritten; this erratum is authoritative).

---

## Summary table

| Erratum | Severity | Location | Status |
|---|---|---|---|
| E1 | MAJOR | Inst-02 §2.13 CHSH | corrected (fix: b′ = (x̂−ẑ)/√2 or equatorial settings → S = −2√2) |
| E2 | MAJOR | Inst-04 §4.8 CHSH | corrected (fix: b′ = (ŷ−x̂)/√2 → S = −2√2) |
| E3 | MAJOR | Inst-09 §7.7 weak value | corrected (A_w = 1/δ = 100; P ≈ 2.53×10⁻⁵); metadata already fixed |
| E4 | MAJOR | Inst-05 §5.6(c,d) CSL heating | corrected (~1.7×10⁻⁴⁴ J/s nucleon; ~2×10⁻²⁰ J/s per gram; ~2×10⁻⁵ pW/kg) |
| E5 | MAJOR | Inst-04 §4.5 Darwinism | corrected (S(ρ_F) = S(ρ_SF) = 1 bit; I(S:F) = 1 bit) |
| E6 | MODERATE | Inst-02 §2.9.3 KCBS gloss | corrected (5−4√5 ≈ −3.944; −√5 is ϑ) |
| E7 | MODERATE | Inst-04 §4.5 dust grain | corrected (λ_N₂ ≈ 1.9×10⁻¹¹ m; σ for r = 0.5 μm; τ ≈ 4×10⁻²⁶ s) |
| E8 | MODERATE | Inst-08 §8.1 Aspect attribution | corrected (S = 2.697±0.015 → B47/1982; ~13σ w/ systematics; ~46σ is naive) |
| E9 | MODERATE | Inst-011 §13 Part-13 tables | **deferred — separate expansion installment** |
| E10 | MINOR | Inst-04 §4.1 Gleason venue | corrected (Indiana Univ. Math. J.) |
| E11 | MINOR | Inst-02/Inst-08 numerics | harmonization noted (FC ~5–6σ; Weihs ~400 m) |
| E12 | MINOR | Inst-011 §15 pending keys | resolved (B112–B146 added; 146 total) |

**Net assessment:** all five MAJOR errors corrected here; no interpretive prose altered; conclusions of every affected example (Bell violation, anomalous weak value, collapse bound, Darwinist objectivity) are unchanged — only the intermediate arithmetic was wrong.
