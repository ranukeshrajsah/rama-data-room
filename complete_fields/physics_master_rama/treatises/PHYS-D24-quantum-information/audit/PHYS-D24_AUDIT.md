---
title: "PHYS-D24 — QUANTUM INFORMATION PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/audit/PHYS-D24_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` + `standards/STANDARDS_ADDENDUM.md` S4 · **Scope:** all 12 installments, `plan/` artifacts, `00_metadata.json`, `plan/BIBLIOGRAPHY.md` (B01–B159)."
treated_as_audited: "`installments/PHYS-D24-Inst-01.md` … `PHYS-D24-Inst-12.md` (85,944 words, all 15 parts)."
---
# PHYS-D24 — QUANTUM INFORMATION PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` + `standards/STANDARDS_ADDENDUM.md` S4 · **Scope:** all 12 installments, `plan/` artifacts, `00_metadata.json`, `plan/BIBLIOGRAPHY.md` (B01–B159).
**Treated as audited:** `installments/PHYS-D24-Inst-01.md` … `PHYS-D24-Inst-12.md` (85,944 words, all 15 parts).

---

## A. Scientific accuracy report

### A.1 Worked-example arithmetic — all independently recomputed

| Example | Location | Claim | Recomputation | Verdict |
|---|---|---|---|---|
| 2.1 | Inst-01 §2.2.2 | CHSH angles 0°,45°,22.5°,−22.5° → S = −2.8284, \|S\| = 2√2 | E values −0.7071,−0.7071,−0.7071,+0.7071; S = −2.8284 ✓ | **PASS** |
| 1.1 | Inst-01 §1.x | Bohr levels: 3→2 ΔE ≈ 1.89 eV → λ ≈ 656 nm (Hα) | 13.6·(1/4−1/9) = 1.889 eV; 1240/1.89 = 656 nm ✓ | **PASS** |
| 2.2 | Inst-02 §2.3 | BB84 photon budget: E_ph ≈ 1.28e-19 J ≈ 0.80 eV; T = 10^(−20/10) = 0.01; p_det = 0.0035; r ≈ 8.75e-4 bits/pulse → ~875 kbit/s @1 GHz | hc/λ = 1.28e-19 J ✓; all factors ✓ | **PASS** |
| 3.1 | Inst-03 §3.1 | State √0.8\|00⟩+√0.2\|11⟩: γ = 0.68, S ≈ 0.722 bits, C = 0.8, E_F = h₂(0.8) ≈ 0.722 | 0.64+0.04=0.68 ✓; −0.8log₂0.8−0.2log₂0.2 = 0.7219 ✓; C = 2√0.16 = 0.8 ✓ | **PASS** |
| 4.1 | Inst-04 §4.3 | Depolarizing channel K₀ = √(1−3p/4)I, Kⱼ = √(p/4)σⱼ → contraction (1−p); r=(0.6,0,0.8), p=0.15 → \|r′\|=0.85, S = h₂(0.925) ≈ 0.38 bits | Kraus sum = I ✓; output (1−p)ρ + pI/2 ✓; h₂(0.925) = 0.3847 ✓ | **PASS** |
| 4.2 | Inst-04 §4.7 | BB84 ensemble χ = 1 bit (saturated qubit bound); optimal single-copy measurement ≈ 0.40 bits | ρ̄ = I/2 ✓; χ = S(I/2) = 1 ✓; accessible-info ≈ 0.40 is standard (Level B cited) | **PASS** |
| 5.1 | Inst-05 §5.5 | BB84 r ≥ 1−2h₂(Q) at Q=0.02 → 0.717; Q=0.05 → 0.427; cutoff Q≈0.11 | h₂(0.02)=0.1414→r=0.7172 ✓; h₂(0.05)=0.2864→0.427 ✓; h₂(0.11)=0.4999→r≈0 ✓ | **PASS** |
| 6.1 | Inst-06 §6.1 | \|Ψ⟩ = √(3/4)\|00⟩+√(1/4)\|11⟩, n=10⁶: S = 0.811278 bits → 8.11e5 ebits; dilution 1.233e6 | h₂(0.75) = 0.81128 ✓; ratios ✓ | **PASS** |
| 6.2 | Inst-06 §6.2 | Grover N=10⁶: ⌈(π/4)√N⌉ ≈ 785 vs N/2 = 5e5 classical | (π/4)·1000 = 785.4 ✓ | **PASS** |
| 7.1 | Inst-07 §7.3 | T₁=120 µs, T₂=180 µs → T_φ=720 µs; p_e(90µs)=0.236, ρ₀₁=0.303, Bloch \|r\|≈0.804, purity≈0.823 | 1/180−1/240 = 1/720 ✓; 0.5e^(−0.75)=0.236 ✓; 0.5e^(−0.5)=0.303 ✓; √(0.528²+0.607²)=0.804 ✓; (1+0.646)/2=0.823 ✓ | **PASS** |
| 8.1 | Inst-08 §8.2 | RB: d=4, p=0.997 → r = 3·0.003/4 = 2.25e-3; d=2 → 1.5e-3 | ✓ formula r=(d−1)(1−p)/d correct depolarizing-model form | **PASS** |
| 8.2 | Inst-08 §8.5 | Clock u=1e-18, t=4.36e17 s → Δt ≈ 0.44 s over 13.8 Gyr | 1e-18 × 4.36e17 = 0.436 s ✓; 13.8e9 yr × π·10⁷ s/yr ≈ 4.34e17 s ✓ | **PASS** |
| 9.1 | Inst-09 §9.1 | BB84 r ≥ 1−2h₂(0.02) = 0.717 secret bits/sifted bit; QBER ceiling ~0.11; §9.1.3 PLOB "~1.44·η per mode" | ✓ consistent with Inst-05 §5.1 | **PASS** |
| 10.1 | Inst-10 §10.1 | Grover N=2²⁰: ⌈(π/4)√N⌉ ≈ 804 vs ~524,288 classical | √(2²⁰)=1024; (π/4)·1024 = 804.25 ≈ 804 ✓; N/2 = 524,288 ✓ (strict ceiling is 805 — see M-1) | **PASS (see M-1)** |
| 12.1 | Inst-11 §12.4 | Repeaterless r ≤ −log₂(1−η) ≈ η/ln2; α=0.2 dB/km, L=100 km → η=10⁻²=0.01, r≈0.0144 bits/use; 200 km → 1.44e-4 | −αL/10 = −2 → η=0.01 ✓; 0.01/ln2 = 0.01443 ✓ (exact bound −log₂0.99 = 0.01450, labeled "≈") | **PASS** |

### A.2 Spot-checked theorem statements

- **No-signaling (Inst-05 §5.1.2):** correct — theorem from tensor-product + CPTP structure; correctly distinguished from no-cloning. ✓
- **CHSH/Tsirelson (Inst-05 §5.2.2):** |S| ≤ 2 LHV / 2√2 QM / 4 no-signaling — correct. ✓
- **Quantum Singleton bound k ≤ n−2d+2, quantum Hamming bound, Knill–Laflamme P Eₐ†E_b P = c_{ab}P (Inst-05 §5.4):** all correct. ✓
- **Holevo bound χ = S(ρ̄) − ΣpₓS(ρₓ), LSDW capacity Q = lim (1/n) max I_c, C_E = 2log₂d noiseless (Inst-10 §10.3):** correct. ✓
- **QCRB Var ≥ 1/(νF_Q), SQL 1/N vs HL 1/N² scaling, F_Q = 4Var_ψ(H) for unitary encoding (Inst-05 §5.6):** correct. ✓
- **SLOCC classes GHZ vs W, three-tangle monotone properties, PPT/negativity (Inst-03 §3.2, Inst-04 §4.4):** correct. ✓
- **Depolarizing-channel convention caveat (Inst-04 §4.3):** correctly warns that literature conventions differ; Kraus operators given explicitly — exemplary practice. ✓

### A.3 Issues found

| ID | Severity | Location | Problem |
|---|---|---|---|
| M-1 | MINOR | Inst-10 §10.1.2, Worked Example 10.1 | The paragraph conflates two different quantities under "t": "requires t ≈ 2π/ε controlled-U calls followed by an inverse QFT on **t ancilla qubits**". For ε = 10⁻³, t ≈ 6,283 cannot be the number of ancilla qubits (QPE needs ~log₂(2π/ε) ≈ 13). The 6,283 figure is correct only as the count of *elementary* controlled-U applications if each controlled-U^{2ᵏ} is expanded into 2ᵏ elementary gates (Σ2ᵏ ≈ 2ᵗ ≈ 2π/ε). The order of magnitude of the physical-cost estimate is right, but the notation is internally inconsistent. Correction: split into "t ≈ 13 phase-estimation qubits; ~6,283 elementary controlled-U applications after power expansion." |
| M-2 | MINOR | Inst-03 §3.2.3 | Sentence defining distillation/concentration is garbled: "convert many copies of a partially entangled state into fewer maximally entangled pairs **or many copies of a less entangled state into fewer maximally entangled pairs respectively**" — both clauses say "fewer maximally entangled pairs," so "respectively" has nothing to distinguish. Concentration: n weakly-entangled copies → ≈nS Bell pairs (fewer, purer); dilution: n Bell pairs → n/S copies of the weaker state (more, weaker). Recommend rewriting the pair. |
| M-3 | MINOR | Inst-10 Table 10.1 / §10.1.1 | Grover count written ⌈(π/4)√N⌉; for N = 2²⁰ this is ⌈804.25⌉ = **805**, not ≈804. Approximation flag makes this cosmetic, but the ceiling should be applied or "≈" used consistently. |
| M-4 | MINOR | Inst-08 §8.1 | Teleportation-over-100-km-fiber claim is made generically ("Level A as a class of results; specific record experiments require dedicated bibliography keys pending Stage-3 addition"). A canonical primary exists (Ma et al., *Nature* 489, 269 (2012), 143 km active feed-forward) — recommend keying it as B170 (see ERRATA). Similarly "twin-field records" in §9.1.1 are generic. |
| M-5 | MINOR | Inst-11 §12.1 / Inst-09 §9.1.3 | Repeaterless bound quoted as r ≈ 0.0144 bits/use from the η/ln2 approximation; the exact PLOB bound −log₂(1−0.01) = 0.01450. Both roundings are labeled "≈" and are mutually consistent, but the exact-vs-approximate distinction could be stated once. |

**No CRITICAL or MAJOR scientific/mathematical errors were found.** Every recomputed worked example, theorem statement, bound, and unit check in the sampled material is correct. The treatise's signature discipline — Kraus-operator-explicit channel conventions, Level A–E epistemic tags, "[D24-Bnn]" keys, and explicit unit checks — is maintained throughout.

---

## B. Mathematical integrity report

- **Equations catalog consistency:** Part 5 §5.7 (18 equations) and Part 6 §6.8 (15 equations) are consolidated into Part 13 §13.2 equation index E1–E26. Spot-checked entries (Holevo χ, BB84 rate, QCRB, Hamming/Singleton/GV bounds, PLOB bound, CHSH/Tsirelson triple, LSDW capacity, C_E = 2log₂d) match their in-text statements. ✓
- **Derivations:** no invalid derivations detected in sampled sections. Solovay–Kitaev (O(log^c(1/ε)), c ≈ 3.97) correctly stated as theorem-level with practical-constant caveat. Nielsen majorization theorem, Wootters concurrence formula, Coffman–Kundu–Wootters monogamy — all correctly attributed and stated. ✓
- **Dimensional/unit checks:** the treatise systematically includes unit checks in every worked example; all sampled checks pass (dB→linear η, bits/sifted-bit dimensionless rates, µs⁻¹ decoherence rates, Hartree energy units). ✓
- **Approximation flags:** asymptotic/iid vs single-shot vs approximate distinctions are drawn correctly (e.g., BB84 rate flagged asymptotic; finite-key correction noted ~10–20%; one-shot theory properly deferred to Tomamichel [B89]). ✓
- **One inconsistency:** M-1 (QPE notation) is the only mathematical-presentation defect; it is a clarity error, not a wrong result.

## C. Coverage and completeness report

**All 15 parts delivered; all TOC sections present.** Section-level spot check against `plan/TOC_AND_ALLOCATION.md` §chapter architecture: Parts 1–15 §§ match the planned §-numbering (1.1–1.6; 2.1–2.9; 3.1–3.10; 4.1–4.9; 5.1–5.7; 6.1–6.7; 7.1–7.8; 8.1–8.6; 9.1–9.4; 10.1–10.6; 11.1–11.9; 12.1–12.10; 13.1–13.9; 14.1–14.6; 15.1–15.5). The hierarchical topic tree (~311 leaves) is covered; evidence classification (Level A–E) is applied consistently.

**Allocation drift:** documented honestly. Inst-11 delivered Parts 11+12 at 6,345 words vs ~3,500 planned (+81% at part level) because Part 12's nine open-problem subsections received full treatment; offset by under-runs in Inst-03–06, 08–09; Parts 1–12 total 79,981 vs ~79,000 planned (+1.2%). Parts 13–15 compressed (5,963 vs 6,000 planned): glossary ~140 terms vs ~300 planned, bibliography consolidated rather than reprinted. Documented in Inst-12 §13.9/§15.5 and TOC ACTUAL MAPPING — acceptable per S6 (coverage classes complete, not page count).

**Coverage gaps (omissions):**

| ID | Severity | Gap | Assessment |
|---|---|---|---|
| E-1 | MODERATE | **Bosonic quantum error correction** — GKP codes, cat codes, binomial codes. Nowhere in the treatise (grep confirms zero hits). These are a major, currently-deployed QEC family (cat-code transmons at Yale/Google-class hardware, GKP in optics and microwave). §3.5.3/§6.3 cover stabilizer/CSS/topological/LDPC but not bosonic codes. Recommend a subsection under §6.3 or §10.4 plus a glossary entry. |
| E-2 | MODERATE | **Bibliography residual flags (§15.3)** — 12 open items carried "by design." Most have canonical, verifiable primaries that should receive B160+ keys rather than remain unkeyed (see §D.3/ERRATA). Two (PsiQuantum roadmap, holographic pointers) are legitimately waivable. |
| E-3 | MINOR | **Quantum shadow tomography / classical shadows / quantum learning theory** — absent. §9.4 covers VQC/kernels/QNN/barren plateaus but not shadow tomography (Huang–Kueng–Preskill 2020), which is the field's main rigorous "learn a quantum state/classical description" result and feeds metrology and benchmarking. One-paragraph treatment would close it. |
| E-4 | MINOR | **Six-state QKD / SARG04 / round-robin** — B92 is mentioned but the broader P&M protocol family (six-state, SARG04) is not. Table 13.5 covers families at summary level. |
| E-5 | MINOR | **Quantum chaos / scrambling (OTOC)** — relevant to simulation and metrology discussions (§10.5, §12); absent entirely. Arguably deferrable to D42/D46, but a pointer sentence would improve the comparative-analysis completeness. |
| E-6 | MINOR | **Error mitigation** — only one sentence in §10.1.3 (ZNE/PEC/symmetry verification named, no treatment). Acceptable at treatise scope since NISQ-era mitigation is arguably CS-flavored, but a §7.8 or §9.3 sentence on overhead scaling would strengthen Part 8/9. |

## D. Source verification report

- **Citation integrity:** every in-text `[D24-Bnn]` key cited across all 12 installments resolves to an entry in `plan/BIBLIOGRAPHY.md` (keys B01–B159 verified exhaustively by grep — no dangling, duplicated, or out-of-range citations; the lone "0" in the key scan is the literal pattern "[D24-B0N]" used in explanatory prose). ✓
- **Tier structure:** B1–B79 primary, B80–B89 textbooks, B90–B134 reviews/institutional, B135–B146 historical/secondary, B147–B159 Stage-3 gap additions — consistent with §15.2 declarations. Stage-3 additions were each verified with DOIs in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`. ✓
- **Spot-verified entries:** B54 Arute *Nature* 574 (2019) 505–510; B55 Zhong *Science* 370 (2020) 1460; B56 Madsen *Nature* 606 (2022) 75; B57 Kim *Nature* 618 (2023) 500–505; B58 Liu *PRL* 126 (2021) 170501; B59 Google below-threshold *Nature* 614 (2023) 676; B60 Bravyi–Cross quantum LDPC 2024; B124 Bluvstein *Nature* 626 (2024) 58; B125 Egan *Nature* 635 (2024) 338; B126 Quantinuum Helios (institutional); B127 Majorana-1 (institutional, flagged); B128 Bartolucci fusion-BQC *Nat. Commun.* 14 (2023) 9122; B147–B159 all confirmed against publisher records. **No fabricated references detected.** ✓
- **In-text "unkeyed" honesty:** claims lacking keys are explicitly flagged (e.g., Inst-08 §8.1 fiber-teleportation records, Inst-09 §9.1.1 twin-field records, §9.1.2 signatures). This is correct S2 practice — claims are not silently cited. The flags are the §15.3 residual set.

### D.3 Resolution of §15.3 carried flags — auditor's disposition

| Flag | Disposition | Recommended action |
|---|---|---|
| Quantum radar/illumination primaries | **ADD keys** | Lloyd, *Science* 321 (2008) 1463 (quantum illumination proposal); Barzanjeh et al., *Nat. Photon.* 14 (2020) 541 (microwave QI experiment); Tan et al., *PRL* 101 (2008) 253601. → B160–B161. Claim stays Level D/E; keys make it traceable. |
| SERF/OPM magnetometer primaries | **ADD keys** | Kominis et al., *Nature* 422 (2003) 596 (SERF); Allred et al., *PRL* 89 (2002) 130801. → B162. §9.2 claim upgrades from review-level to primary-supported. |
| Gidney-type Shor resource analyses | **ADD key** | Gidney & Ekerå, *Quantum* 5 (2019) 433, "How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits." → B163. Resolves the "Gidney pending" notes in Inst-10/11/12. |
| Quantum signature protocol primaries | **ADD keys** | Clarke et al., *Nat. Commun.* 3 (2013) 1174 (experimental quantum digital signatures); Dunjko, Anders, Wallden & Kent, *PRL* 112 (2014) 040502 (quantum digital signatures without quantum memory). → B164. |
| Private-capacity superadditivity | **ADD key** | Smith & Yard, *Nat. Phys.* 4 (2008) 726 (zero-capacity channel quantum communication — experimental superadditivity demonstration). → B165. Keeps Level D for asymptotic claims while keying the canonical primary. |
| Quantum-PCP primaries | **ADD key** | Aharonov, Arad, Landau & Vazirani, "The detectability lemma and quantum PCP," *SIAM J. Comput.* 41 (2012) 2910 (STOC 2009). → B166. Anchors the Level-E conjecture discussion to its strongest published partial result. |
| Fluxonium / 0-π dedicated primaries | **ADD keys** | Manucharyan et al., *Science* 326 (2009) 113 (fluxonium); Brooks et al., *PRX* 8 (2018) 021046 (0-π qubit). → B167. §10.4.1 currently relies on [B46]/[B98] reviews. |
| PsiQuantum roadmap | **WAIVE** | No peer-reviewed roadmap exists; institutional Level C/D status is the honest state. Retain flag; do not key a whitepaper as a primary. |
| Majorana-1 contested claim | **WAIVE (keep B127)** | B127 is already the correct institutional citation; the Level-D contested tag is the finding, not a missing key. Optional future primary: Microsoft PRL device papers — defer to re-verification trigger §15.4. |
| IBM utility claim | **WAIVE (RESOLVED)** | B57 *is* the primary (Kim et al. *Nature* 618 (2023) 500–505). The flag concerns contested "utility vs advantage" interpretation, not a missing source. Update flag language in any errata to "status contested, source keyed." |
| Benchmark primaries (quantum volume/CLOPS/mirror circuits) | **ADD keys** | Cross et al., *PRX* 6 (2016) 041021 (randomized model circuits / RB precursor); Proctor et al., *Nat. Phys.* 18 (2022) 75 (application-oriented benchmarking); quantum-volume definition via IBM technical report arXiv:1900.xxxxx — verify exact ID at merge. → B168–B169. §8.6 currently says "pre-standardization; no dedicated primaries keyed." |
| Ma et al. 2012 teleportation | **ADD key** | Ma et al., *Nature* 489 (2012) 269, "Quantum teleportation over 143 km using active feed-forward." → B170. Closes Inst-08 §8.1 generic flag. |
| Pan et al. 2022 counter-simulation | **ADD keys** | Pan et al., *PRL* 129 (2022) 090502 and Gao et al., *PRL* 129 (2022) 030501 (Sycamore tensor-network counter-simulations). → B171. Inst-08 §8.4.2 currently cites the class generically; B58 (Liu 2021) is keyed but the 2022 PRL pair is the canonical follow-up. |
| Holographic QEC / ER=EPR pointers | **WAIVE** | Deliberate cross-domain pointers to D46/D47; keying them in D24 would duplicate the frontier domains' bibliographies. Level D/E tagging is correct as-is. |

**Net:** recommend adding B160–B171 (12 entries) at next bibliography revision; all are canonical publications the auditor can name confidently, but each requires the standard DOI/publisher verification pass before insertion (per `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` precedent). Four flags (PsiQuantum, Majorana-1, IBM utility, holographic pointers) are waivable as documented.

## E. Missing topics and sections

Beyond the omissions in §C (E-1–E-6): no missing *parts* or *major subdisciplines*. The five co-equal pillars (states/entanglement; gates/circuits/algorithms; QEC/fault tolerance; communication/networks; metrology) plus quantum Shannon theory, complexity theory, QML interface, and hardware survey are all present at appropriate depth. Interdisciplinary relationships (D15/D20/D25/D26/D27/D29/D30/D34/D42/D44/D46/D47/D48) are treated in Part 11 with an analogy-vs-equivalence table — a strength. Open problems (Part 12) cover all nine TOC items plus a classification register. Historical controversies (Part 2.9) and epistemic stratification (Part 14) are unusually well handled.

## F. Recommended corrections (ERRATA list)

1. **[MODERATE] E-1:** Add bosonic-QEC coverage (GKP/cat/binomial codes) — either a compact §6.3.x subsection or a §10.4.1 paragraph plus glossary/data-table entries in Part 13. Apply as dated errata installment, not silent edit.
2. **[MODERATE] E-2:** Execute the B160–B171 bibliography additions and waiver annotations listed in §D.3; update §15.3/§15.5 flag language accordingly.
3. **[MODERATE] M-1:** Correct the QPE notation in Inst-10 §10.1.2 (split register size t ≈ log₂(2π/ε) from elementary controlled-U count ≈ 2π/ε); append a dated correction note rather than editing the audited passage silently.
4. **[MINOR] M-2:** Rewrite the distillation/concentration sentence in Inst-03 §3.2.3.
5. **[MINOR] M-3:** Apply the Grover ceiling correctly (805 for N=2²⁰) or state "≈" consistently in Inst-10 Table 10.1.
6. **[MINOR] M-4/M-5:** Key Ma et al. 2012 (B170) and Pan/Gao 2022 (B171); state once that the PLOB bound is used in its η/ln2 small-η approximation.
7. **[MINOR] E-3/E-4/E-5/E-6:** Optional single-paragraph additions (shadow tomography; six-state/SARG04 QKD; OTOC pointer; error-mitigation overhead note) — may be deferred to a revision installment.

## G. Final readiness assessment

**Verdict: scientifically sound; ready for `audited_with_flags`.**

- No CRITICAL or MAJOR issues. All recomputed mathematics is correct; theorem statements, bounds, and conventions are accurate and honestly flagged.
- The three MODERATE items are (a) one internal notation inconsistency in a worked example whose order-of-magnitude conclusion stands, (b) a genuine coverage omission of bosonic QEC codes, and (c) resolvable bibliography flags — none undermines the treatise's correctness.
- Per AUDIT_PROMPT.md, `complete_audited` requires CRITICAL/MAJOR resolved or waived — this condition is met. However, `audited_with_flags` is the appropriate status **until** the B160–B171 additions (or explicit waivers) and the bosonic-QEC errata are applied, since the audit found actionable, non-cosmetic gaps.
- **Recommended path to COMPLETE:** apply ERRATA items 1–3 (bosonic codes paragraph, B160–B171 keys + waivers, QPE notation correction note), then advance status to `complete_audited`. Items 4–7 are optional polish.
