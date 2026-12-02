---
title: "PHYS-D38 BIOPHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/audit/PHYS-D38_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass (did not author installments)"
scope: "all 14 installments (Parts 1–15), plan files, `00_metadata.json`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`"
inputs_read: "`standards/AUDIT_PROMPT.md`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md` (via TOC), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md` (B01–B123), `00_metadata.json`, and all `installments/PHYS-D38-Inst-01.md`–`Inst-14.md`. Prose audit covers Parts 1–15; quantitative audit re-derives every numbered worked example."
---
# PHYS-D38 BIOPHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass (did not author installments)
**Scope:** all 14 installments (Parts 1–15), plan files, `00_metadata.json`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`
**Inputs read:** `standards/AUDIT_PROMPT.md`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md` (via TOC), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md` (B01–B123), `00_metadata.json`, and all `installments/PHYS-D38-Inst-01.md`–`Inst-14.md`. Prose audit covers Parts 1–15; quantitative audit re-derives every numbered worked example.

---

## A. Scientific accuracy report

The treatise is scientifically sound at the level of its claims. Epistemic tagging (Level A–E) is applied consistently and honestly; contested topics (quantum biology, cortical criticality, olfactory vibration theory, connectome sufficiency, WBE mechanism, Gompertz mechanism, LLPS pathology, raft hypothesis, 30-nm fiber, tensegrity) are flagged rather than asserted. The dominant pattern across ~20 worked examples is correct physics with correct unit bookkeeping.

**Verified worked examples (recomputed independently):**

| Example | Location | Result | Verdict |
|---|---|---|---|
| WE-1 thermal energy | Inst-01 §1.1.2 | k_BT = 4.28 pN·nm = 2.58 kJ/mol; ATP ~19.4 k_BT | Correct |
| WE-2 DNA entropic force | Inst-02 | k_BT/l_p = 4.28/50 = 0.0856 pN | Correct |
| WE-3 membrane capacitance | Inst-02 | 5-µm cell → 3.14 pF, ~2.0×10⁶ ions/100 mV | Correct |
| WE-4 Nernst K⁺ | Inst-03 | E_K = 26.7·ln(5/140) = −89.0 mV | Correct |
| WE-5 ATP in k_BT | Inst-03 | −50 kJ/mol → −19.4 k_BT | Correct |
| WE-6 Bell rupture | Inst-04 | F* ≈ 143 pN for k₀=0.01 s⁻¹, x_b=0.25 nm, r=1000 pN/s | Correct |
| WE-7 Marko–Siggia | Inst-04 | λ-DNA at 5 pN → z ≈ 0.93 L ≈ 15.3 µm | Correct (verified bracket ≈60, u≈0.935) |
| WE-8 Jarzynski/Gaussian | Inst-04 | ΔF = ⟨w⟩ − σ²/2 = 6 k_BT | Correct |
| WE-9 GHK squid axon | Inst-05 | V_m = 26.7·ln(55.6/654) = −65.8 mV | Correct |
| WE-10 cable constants | Inst-05 | λ = 4.23 mm, τ = 1 ms | Correct |
| WE-11 Rouse time | Inst-06 | τ_R ≈ 2.7 µs for 500-residue chain | Correct within stated Level-C idealization |
| WE-12 tether force | Inst-06 | f ≈ 19 pN, r* ≈ 29 nm | Correct (= 2π√(2κσ) cross-check) |
| WE-13 Windkessel | Inst-07 | τ = RC = 1.44 s; P(0.3 s) = 98.4, P(0.55 s) = 83.4 mmHg | Correct |
| WE-14 GHK neuron | Inst-08 | E_m ≈ −77.6 mV, τ_m ≈ 3.3 ms | Correct |
| **WE-15 Hill muscle** | **Inst-09 §7.3.9** | **claimed v* = b = 0.125 m/s, F = 100 N, P_max = 12.5 W — INCORRECT (see ERR-1)** | **FAIL** |
| WE-16 Windkessel | Inst-09 §7.3.10 | τ = RC = 1.34 s; P(0.5 s) = 107.5 mmHg; P(0.7 s) = 103.7 mmHg | Correct |
| WE-16 GHK neuron | Inst-10 §7.4 | V_GHK ≈ −67 mV (target ≈ −70) | Correct |
| WE-17 Kleiber | Inst-10 §7.3.3... §7.6.3 | 2333^0.75 ≈ 336× vs observed ~333×; surface-law 176× | Correct |
| Inst-11 tweezer calibration | §8.1.1 | f_c = κ/2πγ ≈ 3.4 kHz; ⟨x²⟩ = k_BT/κ ≈ 41 nm², rms ≈ 6.4 nm | Correct |
| Inst-11 FRET example | §8.1.3 | R₀=5, r=6 → E ≈ 0.25 | Correct |
| Inst-11 patch-clamp flux | §8.3/§13.4 | 1 pA ≈ 6.24×10⁶ ions/s (written 6.2×10⁶) | Correct |
| Inst-12 WE-19 drug binding | §9.1.1 | K_d=10 nM → ΔG° ≈ −47.5 kJ/mol ≈ −18.4 k_BT; k_on=10⁸ M⁻¹s⁻¹ → k_off = 1 s⁻¹, τ = 1 s | Correct |
| Inst-13 WE-20 Gompertz | §12.8 | ln2/γ ≈ 7.7 yr (γ=0.09); h(80)/h(30) = e^4.5 ≈ 90 | Correct |

**Findings (scored on the 20-point investigation):**

1–2. **Missing topics:** One genuine subdiscipline gap — **plant biophysics** (stomatal mechanics, cell-wall mechanics, photosynthetic light harvesting as physical system) is absent from the TOC and installments; quantum-biology material treats photosynthesis only as a coherence debate, not as plant physical biology. **MODERATE.** Extracellular vesicles/exosomes biophysics and protein homeostasis (proteostasis network physics beyond chaperones/aggregation) are under-covered. **MINOR–MODERATE.**
3. **Incorrect physical explanations:** none found beyond ERR-1.
4. **Mathematical errors:** ERR-1 (Hill P_max), ERR-2 (k_BT = 2.66 kJ/mol).
5. **Invalid derivations:** none found; derivations are appropriately sketched with D-domain cross-references.
6. **Dimensional inconsistencies:** none found; unit checks are present and correct in every worked example.
7. **Incorrect assumptions:** none found; assumptions are stated per equation.
8. **Misrepresented laws:** none found.
9. **Unsupported claims:** none found beyond flagged Level C/D items (all flagged in-document).
10. **Fabricated/unverifiable references:** none found — see §D.
11. **Historical inaccuracies:** none found. Galvani–Volta resolution, HH 1952, Neher–Sakmann 1976, Anfinsen, Levinthal, Békésy, connectome dates all accurate. Minor imprecision: "5–14 photons at the cornea" (§7.5.1) — Hecht–Shlaer–Pirenne's figure is ~5–14 **absorbed** photons/rods (~50–150 at cornea); wording conflates the two. **MINOR.**
12. **Missing experimental evidence:** adequate throughout; landmark experiments are documented.
13. **Theory/observation confusion:** properly separated; repeated explicit.
14. **Unclear terminology:** handled well via §3.3.6 disambiguation table and §3.3.7 misconceptions catalog.
15. **Unnecessary duplication:** three GHK worked examples (WE-9 squid, WE-14 mammalian, WE-16 mammalian) are pedagogically defensible but borderline; two Windkessel examples (WE-13, WE-16) with different parameter sets are duplicative. **MINOR.**
16. **Inadequate advanced material:** adequate — MSMs/milestoning, PNP, active nematics, neural field theory, adaptive dynamics all present.
17. **Missing open problems:** complete (Part 12, all 11 items).
18. **Missing interdisciplinary relationships:** Part 11 covers D07/D08/D09/D19/D20/D24/D39/D40/D42/D49/D50 with boundary rulings; adequate.
19. **Inadequate bibliography:** B01–B123 verified; residual gaps honestly documented (§15.3). Adequate.
20. **Inconsistencies with other corpus documents:** no cross-domain contradictions detected; boundary rulings consistent with AGENTS.md domain map.

## B. Mathematical integrity report

- All worked-example arithmetic was re-derived. **One failure: ERR-1.**
- The Hill force–velocity analysis in WE-15 (Inst-09 §7.3.9) states that maximum mechanical power occurs at v = b = 0.125 m/s with F = F₀/2 = 100 N and P_max = 12.5 W. Re-derivation: Hill's equation (F+a)(v+b) = (F₀+a)b with a = 50 N, b = 0.125 m/s, F₀ = 200 N gives F(v) = 31.25/(v+0.125) − 50. At v = b = 0.125, F = 75 N (not 100 N), P = 9.375 W. Maximizing P(v) = Fv gives dP/dv = 0 → (v+b)² = Cb/a = 0.078125 → v* ≈ 0.155 m/s, F* ≈ 61.8 N, **P_max ≈ 9.5–9.6 W**. The claimed 12.5 W overestimates peak power by ~30% and the "v_max = b" rule is not a property of Hill's law.
- ERR-2: Inst-04 §5.1.1 states k_BT = 4.28 pN·nm = **2.66 kJ/mol** at 310 K. Correct value is 2.58 kJ/mol (as correctly stated in Inst-01, Inst-03, and Inst-13). Internal inconsistency, ~3% numerical error.
- ERR-3 (minor): Inst-04 WE-6's closing remark that "weaker bonds (x_b = 0.1 nm, k₀ = 1 s⁻¹) rupture at ~10–30 pN" does not follow from the same loading rate: at r = 1000 pN/s the Bell–Evans formula gives F* ≈ 131 pN. The remark implicitly assumes lower loading rates; should be stated or corrected.
- ERR-4 (formatting): Inst-06 §6.1.1 contains broken LaTeX — `k_{\nm B}T` and `\boldsymbol{x}` render as literal text fragments (lines ~80–82, ~89). Cosmetic but should be fixed in an errata pass.
- Dimensionless numbers (Re, Pe, Fr, St, De, Ca, Womersley) correctly defined and applied.
- Markov/Kramers/TST/FDT/Jarzynski/Crooks presentations are mathematically correct at stated level.

## C. Coverage and completeness report

- **All 15 Parts present** with complete leaf-section coverage matching `plan/TOC_AND_ALLOCATION.md`: Part 2 history through §2.6.6; Part 3 §§3.1–3.3; Part 4 §§4.1–4.5; Part 5 §§5.1–5.7; Part 6 §§6.1–6.5 (complete); Part 7 all ~60 leaf sections (7.1: 10, 7.2: 10, 7.3: 15, 7.4: 10, 7.5: 8, 7.6: 7); Part 8 §§8.1–8.3 (21 leaves); Part 9 §§9.1–9.3 (16 leaves); Part 10 §§10.1–10.3 (27 leaves); Parts 11–15 complete.
- Word count: 102,455 vs re-revised target 103,000 — within 1%, justified by archival-content minimums.
- **Documented limitation:** Part 13 glossary ~90 terms vs blueprint ~200 aspiration — disclosed in Inst-13 and metadata, not hidden.
- Coverage gaps: plant biophysics (MODERATE, noted above); extracellular-vesicle biophysics; proteostasis-network physics; single-molecule enzymology is covered adequately; biomolecular NMR/MS covered at textbook level only (flagged in metadata).
- No section is a stub; every leaf has substantive content. Duplication is limited to the GHK/Windkessel worked-example repetition noted above.

## D. Source verification report

`plan/BIBLIOGRAPHY.md` contains B01–B123 in six tiers. All Tier-6 gap-fill entries (B106–B123) were spot-verified against bibliographic knowledge:

- **Verified correct:** Eigen 1971 (Nat.wiss. 58:465–523); Kirkwood & Holliday 1979 (Proc. R. Soc. B 205:531–546 — correctly resolves the disposable-soma citation to the real paper, replacing the earlier nonexistent "Kirkwood 1957" formulation); Medawar 1952; Williams 1957 (Evolution 11:398–411 — DOI plausible but **not independently re-verified**, flagged in §15.3); Wright 1932; Rall 1969 (Biophys. J. 9:1483–1508); Balzarotti MINFLUX (Science 355:606–612); Jun Neuropixels (Nature 551:232–236); Chen ExM (Science 347:543–548); Mathis DeepLabCut (Nat. Neurosci. 21:1281–1289); Jeschke DEER review (Annu. Rev. Phys. Chem. 63:419–446) + Schweiger & Jeschke PELDOR treatise (OUP 2001); Jonas 2DES (Annu. Rev. Phys. Chem. 54:425–463); Ernst/Bodenhausen/Wokaun NMR (OUP 1987); Aebersold & Mann MS proteomics (Nature 422:198–207); Riek PrP^C NMR (Nature 382:180–182); Autumn gecko vdW (PNAS 99:12252–12256); Mukamel (OUP 1995).
- Tier-5 entries B79–B105 previously verified in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`; spot-checks (Einstein 1905/1906, Langevin 1908, Kramers 1940, Hill 1910, Adair 1925, MWC 1965, Turing 1952, Shannon 1948, Marko–Siggia 1995, Rouse 1953, de Gennes 1971, Flory 1971, Huxley–Hanson 1954, Fatt & Katz 1952, del Castillo & Katz 1954, Rust STORM 2006, Zemelman 2002, Boyden 2005, Ramaswamy 2010, Marchetti 2013, Vicsek & Zafeiris 2012, Lambert 2013, Békésy, Koshland–Némethy–Filmer 1966) all resolve to real publications.
- **Residual gaps (documented, acceptable):** prion templating mechanism has no mechanism-level key (B120 covers PrP^C structure only); Raman/IR biophysical applications anchored only to general theory text B122; MS foundational instrument papers (MALDI/ESI) not separately keyed; quantum-biology topic-specific reviews (radical-pair magnetoreception e.g. Ritz 2000; photosynthetic coherence e.g. Engel 2007) noted as unverified in BIBLIOGRAPHY_GAPS_RESOLVED.md and still not added; B123 Williams DOI flagged for publisher verification.
- **Minor citation imprecision:** Inst-12 §9.1.1 cites [D38-B85] (Hill 1910) for general drug-binding thermodynamics — Hill is apt for cooperative binding but a general binding-thermodynamics reference (e.g., Fersht B53 is also cited) is preferable; not an error.

## E. Missing topics and sections

1. **Plant biophysics** — stomatal/microfibril mechanics, cell-wall biomechanics, photosynthetic antenna physics, phototropism/gravitropism signal transduction. Recognized biophysics subdiscipline absent from TOC and text. **MODERATE.**
2. **Extracellular vesicle/exosome biophysics** — release mechanics, cargo sorting, intercellular transport. **MINOR.**
3. **Proteostasis network physics** — degradation pathways (UPS/proteasome, autophagy) as physical machines; only partially covered via chaperones/aggregation. **MINOR–MODERATE.**
4. **Biomolecular condensate material properties** — covered at mechanism level (LLPS) but droplet rheology/interfacial tension physics thin. **MINOR.**
5. **Neural-repair/neuroprosthetic biophysics interface** — partially delegated to D24/D40; acceptable boundary ruling.
6. **Glossary compression** — ~90 vs ~200 terms (documented limitation; should be restored in a future expanded edition).

## F. Recommended corrections (ERRATA)

| ID | Severity | Location | Problem | Correction |
|---|---|---|---|---|
| ERR-1 | **MAJOR** | Inst-09 §7.3.9, WE-15 Steps 3–4 | Hill muscle power maximization is wrong: claims v*=b=0.125 m/s, F=F₀/2=100 N, P_max=12.5 W. Correct: v*≈0.155 m/s, F*≈62 N, **P_max≈9.5 W**; at v=b, F=75 N, P=9.375 W | Re-derive d(Fv)/dv=0 for Hill's law; state that power maximum occurs at F ≈ 0.31F₀ for these parameters, not at v=b; correct P_max and the efficiency commentary that depends on it (metabolic-power comparison at ~50–60 W remains plausible but should be re-anchored) |
| ERR-2 | MINOR | Inst-04 §5.1.1 | k_BT stated as 2.66 kJ/mol; correct is 2.58 kJ/mol (inconsistent with Inst-01/03/13) | Correct to 2.58 kJ/mol (N_A·k_B·T at 310 K) |
| ERR-3 | MINOR | Inst-04 WE-6 closing remark | "Weaker bonds rupture at ~10–30 pN" inconsistent with stated loading rate (gives ~131 pN at r=1000 pN/s) | Specify lower loading rate or restate as typical AFM range with stated parameters |
| ERR-4 | MINOR | Inst-06 §6.1.1 | Broken LaTeX: `k_{\nm B}T`, `\boldsymbol{x}` | Repair math delimiters |
| ERR-5 | MINOR | Inst-10 §7.5.1 | "5–14 photons at the cornea" should be "absorbed by rods" (~50–150 at cornea) | Clarify absorbed-vs-incident photon count |
| ERR-6 | MINOR | Inst-04 WE-7 / Inst-06 WE-11 | WE-7 iterative solver presentation is clunky but correct; WE-11 Rouse formula lacks the factor convention note (τ_R vs τ_1 differ by O(1)) | Optional: add one-line convention note |
| ERR-7 | MINOR | Part 2 Ch. 7 missing (TOC) | Plant biophysics absent | Add §7.x or cross-domain note in a future edition; not required for COMPLETE status |
| ERR-8 | MINOR | Bibliography | B123 (Williams 1957) DOI unverified against publisher; quantum-biology topic reviews still unkeyed | Verify DOI at Stage-4 print; add Ritz/Engel keys if expanding |

## G. Final readiness assessment

**Verdict: audited_with_flags — NOT ready for `complete_audited`.**

The treatise is comprehensive, honest, and scientifically credible: all 15 parts written, ~102.5k words, consistent epistemic tagging, no fabricated references, no dimensional errors, and 19 of 20 worked examples verified correct. However:

- **ERR-1 is a MAJOR mathematical error in a flagship worked example** (Hill muscle power). Per AUDIT_PROMPT, `complete_audited` requires CRITICAL and MAJOR issues resolved or explicitly waived. This must be corrected via an errata installment or dated correction note before the status can advance.
- ERR-2 through ERR-8 are MINOR and can be bundled into the same errata pass.
- The plant-biophysics gap (E-1) is a documented coverage omission; it does not block COMPLETE status if explicitly waived with justification (the domain's core mandate — physical mechanisms of life — is fully covered), but should be recorded.

**Recommended status:** `audited_with_flags` pending a short errata installment correcting ERR-1–ERR-5, after which `complete_audited` is appropriate with the glossary-compression and plant-biophysics limitations explicitly waived.
