---
title: "PHYS-D25 FOUNDATIONS OF QUANTUM THEORY — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/audit/PHYS-D25_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (auditor did not write the installments)"
inputs_audited: "`installments/PHYS-D25-Inst-01.md` … `Inst-011.md` (11 files, 75,998 words); `plan/TOC_AND_ALLOCATION.md`; `plan/BIBLIOGRAPHY.md`; `plan/RECONNAISSANCE.md`; `00_metadata.json`; `MASTER_DIRECTIVE.md`; `BLUEPRINT.md`; `standards/STANDARDS_ADDENDUM.md`."
method: "full read of Parts 11–15 installment (Inst-011) and `00_metadata.json`; section-level read of all worked examples across Inst-01..Inst-10; independent recomputation of every numeric worked example; exhaustive `[D25-Bnn]` key census vs `plan/BIBLIOGRAPHY.md`; TOC coverage diff; external verification of pending-key citations via publisher/journal records."
---
# PHYS-D25 FOUNDATIONS OF QUANTUM THEORY — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (auditor did not write the installments)
**Inputs audited:** `installments/PHYS-D25-Inst-01.md` … `Inst-011.md` (11 files, 75,998 words); `plan/TOC_AND_ALLOCATION.md`; `plan/BIBLIOGRAPHY.md`; `plan/RECONNAISSANCE.md`; `00_metadata.json`; `MASTER_DIRECTIVE.md`; `BLUEPRINT.md`; `standards/STANDARDS_ADDENDUM.md`.
**Method:** full read of Parts 11–15 installment (Inst-011) and `00_metadata.json`; section-level read of all worked examples across Inst-01..Inst-10; independent recomputation of every numeric worked example; exhaustive `[D25-Bnn]` key census vs `plan/BIBLIOGRAPHY.md`; TOC coverage diff; external verification of pending-key citations via publisher/journal records.

---

## A. Scientific accuracy report

The treatise's *qualitative* physics is consistently accurate and appropriately Level-tagged: Copenhagen-as-construct historiography (Inst-06 §6.1), ensemble/statistical reading and its PBR boundary (§6.2), consistent-histories formalism (§6.3), MWI/Bohmian/collapse/QBism/RQM/superdeterminism/modal treatments (§§6.4–6.10), the interpretation-neutral treatment of Wigner's friend and Frauchiger–Renner (§§7.11, 8.8, 10.5), and the honest §9.5 demarcation ("no technology requires an interpretation") are all correct and well-calibrated. Historical claims (Freedman–Clauser 1972, Aspect 1981/82, Weihs 1998, 2015 loophole-free trio, Rosenfeld 2017, Nobel 2022) are accurate at Level B.

**However, five worked examples contain verifiably wrong mathematics** — three of them tagged "Level A" / "unit-checked" — and two of them are recorded verbatim in `00_metadata.json`. Details in §B.1–B.5 below. None of these errors changes the *conclusions* drawn (all anomalous weak values, Bell violations, collapse bounds survive), but they are presented as verified computations and must be corrected via errata.

Historical inaccuracies found: one attribution conflation (Aspect 1981/82, see B.8), one stale bibliography venue in Inst-04 text (B.11), one internal numerical inconsistency between Inst-02 and Inst-08 (Freedman–Clauser significance; Weihs baseline).

## B. Mathematical integrity report

### B.1 — MAJOR · Inst-02 §2.13 CHSH worked example is wrong
- **Section:** `PHYS-D25-Inst-02.md` lines 231–238.
- **Problem:** Settings a = ẑ, a′ = x̂, b = (ẑ+x̂)/√2, b′ = (ẑ−x̂)/√2 give E(a,b) = E(a,b′) = E(a′,b) = −1/√2, E(a′,b′) = +1/√2, so S = E(a,b)−E(a,b′)+E(a′,b)+E(a′,b′) = **0**, not −2√2. The text's own displayed sum "(−0.7071) − (−0.7071) + (−0.7071) + (0.7071)" equals 0, yet is asserted to equal −2.828. Even the E-values are consistent with S = 0. To saturate the Tsirelson bound with a = ẑ, a′ = x̂ one needs b′ = (x̂−ẑ)/√2, not (ẑ−x̂)/√2.
- **Significance:** a "Level A; unit/sign check" worked example that is doubly wrong (settings don't saturate; displayed arithmetic is false). The correct value is given properly in Inst-08 §7.1, so the error is contained but embarrassing for a foundations treatise.
- **Severity:** MAJOR (borderline CRITICAL — it is a presented derivation whose conclusion is not entailed by its own premises).
- **Correction:** replace b′ with (x̂−ẑ)/√2 and recompute E-values/S; or substitute the Inst-08 equatorial settings (a=0°, a′=90°, b=45°, b′=135°).
- **Verification source:** direct recomputation; Tsirelson-bound literature [D25-B78].

### B.2 — MAJOR · Inst-04 §4.8 CHSH worked example is wrong
- **Section:** `PHYS-D25-Inst-04.md` line 144.
- **Problem:** States E(a,b) = E(a′,b′) = −1/√2 and E(a,b′) = E(a′,b) = +1/√2 for a = x̂, a′ = ŷ, b = (x̂+ŷ)/√2, b′ = (x̂−ŷ)/√2. Correct values: E(a,b) = −1/√2, E(a,b′) = −1/√2, E(a′,b) = −1/√2, E(a′,b′) = +1/√2. Even under the text's own (incorrect) E-values, S = −√2 ≈ −1.414, not −2√2 as claimed ("−1/√2 − 1/√2 − 1/√2 − 1/√2" misapplies the CHSH sign pattern).
- **Severity:** MAJOR (same class as B.1; two independent botched CHSH examples suggest a bad template was propagated).
- **Correction:** use the settings that actually saturate (e.g., Inst-08's) or fix the E-value signs and recompute.

### B.3 — MAJOR · Inst-09 §7.7 weak-value worked example arithmetic error
- **Section:** `PHYS-D25-Inst-09.md` lines 51–56; propagated to `00_metadata.json` experiments entry ("A_w = √2/δ = 141.42 at δ=0.01, P_post ≈ 1.26×10⁻⁵").
- **Problem:** With |ψ_i⟩ = (|0⟩+|1⟩)/√2, Â = P_0, |ψ̃_f⟩ = |0⟩−(1−δ)|1⟩: the overlap is ⟨ψ̃_f|ψ_i⟩ = δ/√2 ≈ 7.07×10⁻³, **not** δ/2 = 5×10⁻³ as written (the "/2" should be "/√2"). Consequently A_w = (1/√2)/(δ/√2) = **1/δ = 100** at δ = 0.01, not √2/δ ≈ 141.42; and P_post = (δ²/2)/(1+(1−δ)²) ≈ **2.53×10⁻⁵ (≈1 in 39,600)**, not 1.26×10⁻⁵ (≈1 in 79,000).
- **Significance:** still a valid anomalous weak value (100 ≫ eigenvalue bound 1) — the physics conclusion is unchanged — but every number in the example is wrong and the metadata propagates them.
- **Severity:** MAJOR.
- **Correction:** fix denominator to δ/√2; A_w = 1/δ = 100; P ≈ 2.5×10⁻⁵; update metadata experiments entry.

### B.4 — MAJOR · Inst-05 §5.6 collapse-heating numbers inconsistent and wrong
- **Section:** `PHYS-D25-Inst-05.md` lines 136–142.
- **Problem (c):** For a nucleon, dE/dt ≈ λ₀ℏ²/(4r_C²m₀) at canonical params computes to ≈1.7×10⁻⁴⁴ J/s ≈ 10⁻²⁵ eV/s, not the claimed "~10⁻³⁶ J/s ~ 10⁻¹⁷ eV/s" (off ~8 orders of magnitude). The gram-scale extrapolation "~10⁻¹⁴ J/s ~ 10⁻⁷ W" is also wrong — 10⁻¹⁴ J/s = 10⁻¹⁴ W (a 10⁷ unit error), and the correct value (~2×10⁻²⁰ J/s) is what the installment's own worked example (d) computes.
- **Problem (d) aside:** "about 20 pW per kilogram-scale sample" — 2×10⁻²⁰ J/s per gram ≈ 2×10⁻⁵ pW per kg; off by ~10⁶. The headline number in (d) itself (2.0×10⁻²⁰ J/s ≈ 0.12 eV/s) **is correct** (verified: λ₀ℏ²M/(2m₀²r_C²) with given constants).
- **Significance:** paragraph (c) contradicts paragraph (d) within the same section and misstates a heating-rate prediction by orders of magnitude — exactly the kind of quantitative claim this section exists to make.
- **Severity:** MAJOR (paragraph c) / MINOR (the pW aside in d).
- **Correction:** recompute (c): nucleon ~1.7×10⁻⁴⁴ J/s; gram ~2×10⁻²⁰ J/s = 2×10⁻²⁰ W; fix unit conversion; correct the pW aside.

### B.5 — MAJOR · Inst-04 §4.5 quantum-Darwinism worked example has wrong entropies
- **Section:** `PHYS-D25-Inst-04.md` line 118.
- **Problem:** ρ_F = ½(|0⟩^m⟨0|^m + |1⟩^m⟨1|^m) is a mixture of two orthogonal pure states — its von Neumann entropy is **1 bit, not m bits**, and it is not "maximally mixed" (that would be I/2^m). Similarly S(ρ_SF) = 1 bit, not m bits. The correct computation gives I(S:F) = 1 + 1 − 1 = **1 bit** — the stated final answer — so the conclusion survives, but both intermediate entropy values and the "maximally mixed" characterization are wrong.
- **Severity:** MAJOR (invalid intermediate steps in a Level-A-tagged example; right answer for the wrong reason).
- **Correction:** S(ρ_F) = S(ρ_SF) = 1 bit for any m ≥ 1; I(S:F) = 1 bit independent of m.

### B.6 — MODERATE · Inst-02 §2.9.3 KCBS value gloss
- "(= −√5 for the optimal state)" is wrong: the quantum minimum is 5−4√5 ≈ −3.944 (as correctly stated in Inst-04/05 and in the same sentence's "≈ −3.94"). −√5 ≈ −2.236 is the pentagon's Lovász number — the E-graph quantity conflated in §7.8/§10.4 (where it is used correctly as ϑ = √5). One-word erratum.

### B.7 — MODERATE · Inst-04 §4.5 dust-grain decoherence intermediate values
- Thermal de Broglie wavelength of N₂ quoted ≈6.0×10⁻¹¹ m; correct h/√(2πm_N₂k_BT) ≈ 1.9×10⁻¹¹ m (~3× off). Collision cross-section π(10⁻⁶)² m² corresponds to a 1-μm-radius grain, not the stated 0.5-μm radius (~4× off). Final τ_dec ~ 10⁻²⁵ s remains within the declared Level-C order-of-magnitude (recompute gives ~10⁻²⁶–10⁻²⁵ s). Fix intermediate numbers or note them as rounded.

### B.8 — MODERATE · Aspect-paper attribution conflation (Inst-08 §8.1 vs Inst-02 §2.7.2)
- Inst-08 attributes S = 2.697 ± 0.015 (~46σ) to "the 1981 experiment ([D25-B46], PRL 49, 91)" and says the Dec-1982 paper ([D25-B47]) "measured S = 2.697 ± 0.015 again". In fact 2.697 ± 0.015 is the Aspect–Dalibard–Roger (B47) result; B46 is the earlier Aspect–Grangier–Roger paper with different statistics; and ~46σ is the naive (2.697−2)/0.015 figure — systematics-aware analyses quote ~13σ. Inst-02's own account (~5σ for B46; time-varying analyzers for B47) is the more accurate one. Minor internal inconsistency.

### B.9 — MINOR · Cross-installment numeric inconsistencies
- Freedman–Clauser significance: Inst-02 "~four standard deviations" vs Inst-08 "~6σ" (literature ~5–6σ). Weihs separation: Inst-02 "800 m fiber separation" vs Inst-08 "~400 m" (actual station separation ~400 m). Flag for harmonization in errata.
- TOC ACTUAL MAPPING total "75,999" vs metadata/actual 75,998 — trivial.

### Verified-correct worked examples (sampled and recomputed)
- Lyman-α two ways (Inst-01): 121.53/121.54 nm vs experimental 121.567 nm ✓
- Gaussian minimum-uncertainty packet σ_x = 10⁻¹⁰ m → σ_p = 5.27×10⁻²⁵, ΔxΔp = ℏ/2 ✓
- Spin-½ Robertson saturation (Inst-05 §5.2) ✓
- GRW collapse amplification: 6×10¹¹ nucleons → τ ≈ 1.7×10⁴ s ≈ 5 h; electron ~3×10⁸ yr ✓
- CSL heating worked example (d) main result 2.0×10⁻²⁰ J/s ≈ 0.12 eV/s ✓
- LG K₃ = 2cos ωτ − cos 2ωτ, max 3/2 at ωτ = π/3 ✓
- KCBS bound 5−4√5 ≈ −3.944 vs classical −3 ✓
- Binomial frequency σ_f = 5.0×10⁻⁴ (N=10⁶), 1.6×10⁻⁵ (N=10⁹) ✓
- Bohmian double-slit: λ = 1.227×10⁻¹⁰ m, Δy = 1.2 μm ✓
- Von Neumann chain ρ_S = diag(½,½) improper mixture ✓
- **Metrology spot-check (Inst-10 §9.3):** N = 10⁶ → Δφ_SQL = 1/√N = 10⁻³ rad, Δφ_HL = 1/N = 10⁻⁶ rad, ratio √N = 1000 ✓ correct; NOON-state attainability honestly flagged Level C.
- CHSH equatorial settings (Inst-08 §7.1): S = −2√2 = −2.82843, 41.4% above bound 2 ✓ correct.
- Cosmic lookback z ≈ 3.9 → ~11.9 Gyr ✓ (Planck 2018 cosmology, Level C).
- Detection threshold η > 2/(1+1/√2) ≈ 0.8284 ✓ (Eberhard).
- KCBS pentagon E-graph α = 2 vs ϑ = √5 ≈ 2.236 ✓.
- Three-box weak values +1/+1/−1 ✓ (standard AAV result).

## C. Coverage and completeness report

All TOC §§1.1–§10.10 are present (verified by section-header census against `TOC_AND_ALLOCATION.md`; deviations from the original installment mapping are documented in each continuity record and the ACTUAL MAPPING table). Content density is high for a foundations treatise; the interpretive core (Parts 6–7) is the strongest material.

**Parts 11–15 compression decision (the deferred audit question):** Inst-011 delivers ~2,347 words vs ~7,625 allocated; cumulative total 75,998 ≈ target +998. Assessment:

- **Parts 11, 12, 14, 15 — compression ACCEPTABLE.** Each retains its mandated content classes (comparative relations, open-problem register, critical synthesis, tiered bibliography + pending-key list). Parts 12 and 14 are registers/synthesis where compressed prose loses little; Part 15 defers to `plan/BIBLIOGRAPHY.md`, which is the real deliverable and is complete. For an interpretive/philosophy-heavy domain, depth expectations for these apparatus parts are lower than for Parts 3–8 — **no expansion errata required for 11, 12, 14, 15.**
- **Part 13 — genuine coverage gap (MODERATE).** The TOC specifies an *archive*: glossary (~200 terms), inequality/equation index, parameter tables, timeline, scientist table, loophole taxonomy table, interpretation matrix, landmark-experiment table. Inst-011 §13 delivers a ~60-term *undefined* glossary index, a one-paragraph equation index, a parameter-tables paragraph, a timeline, and pointers ("compile from metadata `scientists`/`experiments` arrays") — but **the promised scientist table, experiment table, and interpretation matrix are never actually produced** (the metadata arrays are flat name lists, not tables). The loophole taxonomy table does exist inline at Inst-08 §8.2 (Table 8.1) — partial credit. This is the one place where compression removed a promised deliverable rather than prose density.
- **Recommendation:** either (a) add a single errata installment `PHYS-D25-Inst-012.md` (~1,500–2,000 words) producing the glossary definitions and the three missing tables, or (b) formally waive Part 13's archive tables with justification (content exists distributed through Parts 3–10 and metadata arrays). I recommend (a) if the corpus intends Part 13 to function as a reference archive; if word-budget discipline is preferred, (b) is defensible. Either way, `target_words`/`actual_words` must be reconciled in metadata (currently claims +998 over target).

**Omissions check (AUDIT_PROMPT items 1–2, 12, 16–18):** no fundamental topic is missing — all TOC items map to delivered sections. Thin spots: transactional interpretation (Cramer) and 't Hooft superdeterminism receive name-level treatment only (§6.9–6.10, now keyed B132/B140); modal interpretations are summarized rather than developed (B139/B146 added); photonic quantum-Darwinism experiments remain unkeyed (waived — Level C descriptive). Open problems are well covered (§10.10, Inst-011 §12). Interdisciplinary relationships are covered (§11.1–11.6). Experimental-evidence coverage is strong (Part 8 complete).

## D. Source verification report

- **Cited-key census:** every `[D25-Bnn]` key used in installments resolves to `plan/BIBLIOGRAPHY.md`; the maximum key cited is B111 and all intermediate keys exist. No fabricated keys; no key > B111 cited before this audit. Bare "[D25-Bnn]" occurrences are notation, not citations.
- **Prior gap-closure:** `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` correctly resolved B76–B111 (36 verified entries) and correctly skipped unverifiable items. Note its "Sun experiment unverified — do not cite" skip is now **superseded**: Sun et al. 2019 is verified (B125) and was added this audit.
- **Pending-key resolution (Inst-011 §15 list):** the consolidated list is real but partially stale — several items it lists as pending are already keyed (KCBS=B90, Lapkiewicz=B91, Pan=B93, Gröblacher=B94, Proietti=B95, Bong=B96, Handsteiner=B97, Wootters–Zurek=B98, Dieks=B99, Fuchs–Peres=B100, Spekkens=B101, Lindblad=B102, GKSL=B103, Caldeira–Leggett=B104, Joos–Zeh=B105, Deutsch=B106, Wallace=B107, Vaidman=B108, Nimmrichter–Hornberger=B109, Arndt/Brezger=B110, Vinante=B111, Maassen–Uffink=B82). **Added as B112–B146** (35 entries, all verified against journal records): AAV 1988 (B112), Cheshire-cat proposal (B113), Hosten–Kwiat (B114), Resch three-box (B115), Dixon critique (B116), Jacques (B117), Kim eraser (B118), Scully–Englert–Walther (B119), Denkmayr (B120), Ma delayed-choice eraser (B121), Howard 2014 (B122), Veitch 2012 (B123), Popescu–Rohrlich (B124), Sun 2019 (B125), Shin 2019 (B126), Bose 2017 (B127), Marletto–Vedral 2017 (B128), **Eberhard 1993 (B129 — was flagged pending in Inst-08 but missing from §15's list; now resolved)**, Conway–Kochen (B130), DeWitt 1970 (B131), Cramer (B132), Omnès (B133), Gell-Mann–Hartle (B134), Kirchmair (B135), Borges (B136), Palacios-Laloy (B137), Chiorescu (B138), Vermaas–Dieks (B139), 't Hooft (B140), Penrose/Diósi gravity-collapse (B141), Kolmogorov (B142), Wheeler delayed-choice (B143), Wootters concurrence (B144), Peres–Horodecki PPT (B145), Bacciagaluppi–Crull (B146).
- **Waived (documented, not added):** Haroche/Wineland cavity-QED/ion-trap Darwinism experiment papers (descriptive Level C, not load-bearing); photonic quantum-Darwinism tests (same); levitated-optomechanics proposals (Level C feasibility); Maroney 2012/Leifer 2014 PBR extensions (secondary — assumption analysis covered by B41); van Fraassen/Dickson modal literature (B139/B146 cover the modal program); Cabello–Severini–Winter exclusivity-graph papers (E-graph treated at statement level, flagged pending in prose — acceptable); Deutsch–Wallace/Vaidman QFT Born-rule extensions (B106–B108 cover; QFT extension noted as open in §10.10); Wheeler–Zurek additional readings (B28 anthology suffices); NSIT/clumsiness-loophole experiment papers beyond Palacios-Laloy (Level C).
- **Bibliography quality:** 146 entries, tiered, verified real works; no fabricated DOIs detected in spot checks (B76 Gleason venue corrected to Indiana Univ. Math. J. — but see B.11 for the stale in-text venue).

## E. Missing topics and sections

- Part 13 archive tables (see §C) — the only structural omission.
- No missing fundamental topic found; TOC §§1.1–10.10 all delivered.
- Minor depth thinness (MODERATE→MINOR): Cramer transactional and 't Hooft superdeterminism are now sourced (B132/B140) but remain name-level treatments; acceptable for their speculative status (Level D/E) but could be deepened in a future revision.
- 't Hooft publication venue is given as arXiv + Found. Phys. 47 (2017) — flagged in entry as needing venue confirmation before formal citation.

## F. Recommended corrections (ERRATA LIST)

| # | Severity | Location | Correction |
|---|----------|----------|------------|
| E1 | MAJOR | Inst-02 §2.13 | Fix CHSH worked example: use b′ = (x̂−ẑ)/√2 or Inst-08 equatorial settings; recompute S = −2√2. |
| E2 | MAJOR | Inst-04 §4.8 | Fix CHSH worked example E-values and S computation (same class as E1). |
| E3 | MAJOR | Inst-09 §7.7 | Fix weak-value example: overlap δ/√2; A_w = 1/δ = 100; P ≈ 2.53×10⁻⁵. Update `00_metadata.json` experiments entry. |
| E4 | MAJOR | Inst-05 §5.6(c,d) | Fix CSL heating paragraph: nucleon ~1.7×10⁻⁴⁴ J/s; gram ~2×10⁻²⁰ J/s = 2×10⁻²⁰ W; fix pW aside (~2×10⁻⁵ pW/kg). |
| E5 | MAJOR | Inst-04 §4.5 | Fix Darwinism entropies: S(ρ_F) = S(ρ_SF) = 1 bit; I(S:F) = 1 bit. |
| E6 | MODERATE | Inst-02 §2.9.3 | Correct "(= −√5)" → quantum value 5−4√5 ≈ −3.944. |
| E7 | MODERATE | Inst-04 §4.5 | Correct dust-grain intermediate values (λ_N₂ ≈ 1.9×10⁻¹¹ m; cross-section for r = 0.5 μm). |
| E8 | MODERATE | Inst-08 §8.1 | Attribute S = 2.697±0.015 to B47 (1982); note ~13σ w/ systematics; harmonize Weihs ~400 m with Inst-02. |
| E9 | MODERATE | Inst-011 §13 | Produce Part-13 archive tables (glossary definitions, scientist/experiment/interpretation tables) via errata installment, or formally waive. |
| E10 | MINOR | Inst-04 §4.1 | "Gleason 1957, J. Math. Mech." → Indiana Univ. Math. J. (matches corrected B76). |
| E11 | MINOR | Inst-02/Inst-08 | Harmonize FC significance (~5–6σ) and Weihs baseline (~400 m). |
| E12 | MINOR | Inst-011 §15 | Regenerate pending-key list post-B112–B146; note stale entries resolved. |

## G. Final readiness assessment

**Verdict: NOT ready for COMPLETE — recommend `audited_with_flags`.**

- No CRITICAL errors (no wrong law, no fabricated source, no invalid core derivation).
- Five MAJOR worked-example/derivation errors (B.1–B.5), all correctable by errata without touching interpretive prose; three propagate into `00_metadata.json` and must be fixed there.
- Source integrity is excellent after this audit: all cited keys resolve; B112–B146 added; remaining pending items waived with justification.
- Coverage is complete except the Part-13 archive tables — adjudicate via errata installment or documented waiver.
- `00_metadata.json` status set to `audited_with_flags` pending resolution of E1–E5 (MAJOR) per AUDIT_PROMPT §"after audit" rule (complete_audited requires CRITICAL+MAJOR resolved or explicitly waived).

**Path to COMPLETE:** apply errata E1–E5 (+E6–E11 as feasible) in a dated correction installment or `audit/` correction notes; update metadata `actual_words`/`status` → `complete_audited`.
