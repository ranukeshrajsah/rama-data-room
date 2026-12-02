---
title: "PHYS-D24 — QUANTUM INFORMATION PHYSICS — ERRATA RE-AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/audit/PHYS-D24_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** verify disposition of every item in `installments/PHYS-D24-ERRATA-01.md` (audit ERRATA items 1–7) against `audit/PHYS-D24_AUDIT.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (errata-round section), `plan/BIBLIOGRAPHY.md` entries 160–171, and affected installment sections."
standard: "`standards/AUDIT_PROMPT.md` + `STANDARDS_ADDENDUM.md` S4 (dated corrections; audited prose not silently edited)."
---
# PHYS-D24 — QUANTUM INFORMATION PHYSICS — ERRATA RE-AUDIT

**Date:** 2026-11-24 · **Scope:** verify disposition of every item in `installments/PHYS-D24-ERRATA-01.md` (audit ERRATA items 1–7) against `audit/PHYS-D24_AUDIT.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (errata-round section), `plan/BIBLIOGRAPHY.md` entries 160–171, and affected installment sections.
**Standard:** `standards/AUDIT_PROMPT.md` + `STANDARDS_ADDENDUM.md` S4 (dated corrections; audited prose not silently edited).

---

## 1. B160–B171 bibliography additions — VERIFIED

All twelve entries exist in `plan/BIBLIOGRAPHY.md` (§"Errata-pass gap additions", lines 181–196) with DOIs, and each was independently spot-checked against known publisher records:

| Key | Content | Re-audit verdict |
|---|---|---|
| B160 | Lloyd, *Science* 321 (2008) 1463; Tan et al., *PRL* 101 (2008) 253601 | **CORRECT** — replaces unverified claim; both are canonical QI theory primaries |
| B161 | Barzanjeh *PRL* 114:080503 (2015) + *Sci. Adv.* 6:eabb0451 (2020) | **CORRECT** — audit's proposed *Nat. Photon.* 14:541 was wrong/unverifiable; corrected pair is the real microwave-QI theory+experiment record |
| B162 | Allred *PRL* 89:130801 (2002); Kominis *Nature* 422:596 (2003) | **CORRECT** |
| B163 | Gidney & Ekerå, *Quantum* 5:433 (2021), DOI 10.22331/q-2021-04-15-433 | **CORRECT** — audit's "2019" was the arXiv preprint year; journal is 2021 |
| B164 | Clarke *Nat. Commun.* 3:1174 (2012); Dunjko, Wallden & Andersson *PRL* 112:040502 (2014) | **CORRECT** — year fixed to 2012; author list corrected (no Kent; Dunjko–Wallden–Andersson order confirmed) |
| B165 | Smith & Yard, *Science* 321:1812 (2008), theoretical | **CORRECT** — audit's *Nat. Phys.* 4:726 and "experimental" label both wrong; corrected to the real theoretical existence proof |
| B166 | Aharonov–Arad–Landau–Vazirani, STOC 2009, 417–426 | **CORRECT** — audit's *SIAM J. Comput.* 41 (2012) record unverified; STOC 2009 canonical; title "The detectability lemma and quantum gap amplification" accurate |
| B167 | Manucharyan *Science* 326:113 (2009); Brooks–Kitaev–Preskill *PRA* 87:052306 (2013); Gyenis *PRX Quantum* 2:010339 (2021) | **CORRECT** — audit's "PRX 8:021046 (2018)" unverified; BKK 2013 is the canonical 0-π theory, Gyenis 2021 the first experimental realization |
| B168 | Cross et al., *PRA* 100:032328 (2019), quantum volume, arXiv:1811.12926 | **CORRECT** — replaces audit's PRX-6/arXiv-placeholder proposal |
| B169 | Proctor *Nat. Phys.* 18:75 (2022); Wack et al. arXiv:2110.14108 (2021, CLOPS) | **CORRECT** |
| B170 | Ma et al., *Nature* 489:269 (2012), 143 km teleportation | **CORRECT** |
| B171 | Pan–Chen–Zhang *PRL* 129:090502 (2022); Gao et al. *PRX Quantum* 5:010334 (2024) | **CORRECT** — audit's "Gao PRL 129:030501" unverified; PRX Quantum 5:010334 is the real linear-XEB critique |

**Result:** every audit-proposed citation error was caught and corrected during verification; no fabricated references introduced. Seven audit-proposed corrections documented in `BIBLIOGRAPHY_GAPS_RESOLVED.md` errata-round section are accurate.

## 2. Four §15.3 waivers — VERIFIED

PsiQuantum roadmap (no peer-reviewed roadmap exists; Level C/D institutional is honest), Majorana-1 (B127 is the correct institutional citation; Level-D contested tag retained), IBM utility (B57 *is* the primary; contested interpretation is a finding), holographic QEC/ER=EPR pointers (deliberate cross-domain pointers to D46/D47). All four dispositions are scientifically sound and match the audit's own recommendations.

## 3. Bosonic-QEC supplement (ERRATA-01 E-2) — VERIFIED

Supplement drafted for §6.3/§10.4.1 with named primaries — all citation details independently confirmed: GKP 2001; Campagne-Ibarcq *Nature* 2020 (GKP grid-state QEC); Ofek *Nature* 536:441 (2016) cat-code autonomous QEC; Michael *PRX* 6:062306 (2016) binomial codes; Guillaud–Mirrahimi *PRX* 9:041060 (2019) Kerr-cat. **Re-audit note:** the original audit's "zero hits" claim was overstated — Inst-06 §6.x (line ~163) already carries a bosonic/cat/GKP bullet (Level B/C, "platform detail deferred to Part 10") and Inst-12 §13.x glossary (line ~159) has a bosonic-code taxonomy entry; however §10.4.1 contains no bosonic-code content, so the deferred pointer dangles and the supplement's substantive treatment is genuinely needed. Status: **resolved as dated errata per S4**; merge into §10.4.1 deferred to next revision.

## 4. QPE notation fix (ERRATA-01 E-3) — VERIFIED

Corrected statement is mathematically right: register t ≈ log₂(2π/ε) ≈ log₂(6283) ≈ 12.6 → **13 qubits**; elementary controlled-U count Σ2^k ≈ 2π/ε ≈ **6,283** at ε=10⁻³. Two distinct quantities properly separated. Audited prose (Inst-10 §10.1.2 line ~157 + Worked Example 10.1 line ~384 + equation index line ~409) retains the conflated notation, superseded by the dated errata per S4 — exactly the mechanism the audit prescribed ("append a dated correction note rather than editing the audited passage silently"). **Resolved.**

## 5. Minor corrections — VERIFIED

- **E-4 distillation/concentration (Inst-03 §3.2.3):** corrected text properly distinguishes concentration (n weakly-entangled *pure* copies → ≈nS Bell pairs), distillation (n *mixed* copies → ≈n·E_D pairs), and dilution (reverse). Audited garbled sentence confirmed present at Inst-03 line ~106; superseded by errata.
- **E-5 Grover ceiling:** ⌈(π/4)·1024⌉ = ⌈804.25⌉ = **805** confirmed; errata offers 805 or "≈804–805" consistently. Audited "≈804" at Inst-10 line ~390 is cosmetic and flagged "≈"; acceptable.
- **E-6 keyed primaries:** B170/B171 now exist for Ma-2012 and Pan/Gao-2022; PLOB clarity note (−log₂(1−η) = 0.01450 vs η/ln2 ≈ 0.0144 at η=0.01) drafted for one-time statement at Inst-09 §9.1.3/Inst-11 §12.1. Both roundings verified consistent. **Resolved (merge pending).**

## 6. Residual state of installment prose (non-blocking)

The audited installments retain pre-errata flag language — this is S4-correct behavior, not residual error:

- Inst-10 §10.1.1 line ~138: "dedicated Gidney-type resource analyses are not yet in the bibliography (carried flag)" — superseded by B163.
- Inst-10 §10.4.1: Fluxonium/0-π cite only [B46]/[B98] — B167 keyed, merge pending.
- Inst-12 §15.3 (line ~239): all twelve flags described as "still open by design" — superseded by errata-round resolution + waivers; §15.2 Tier-1 list ends at B159.
- Inst-09 §9.1.2/9.2.3, Inst-11 §12.7, Inst-08 §8.6: "pending Stage-3 key" phrasing — superseded by B160–B169 mappings in ERRATA-01 E-1.
- No installment cites B160–B171 in prose yet — intended for the revision merge pass.

## 7. Verdict

**RESOLVED → promote to `complete_audited`.**

Rationale: the original audit found zero CRITICAL/MAJOR issues; all MODERATE/MINOR items have been dispositioned through the audit-prescribed mechanism (dated errata installment, no silent edits). Every new bibliography key was verified against publisher records — including all seven corrections to audit-proposed citations — and all drafted corrections (QPE, distillation, Grover, PLOB note, bosonic-QEC supplement) are scientifically accurate. The four waivers are justified. Remaining work is cosmetic merge-pending prose (flag language superseded by errata), which does not affect scientific correctness.

**Follow-up (non-blocking):** at next revision pass, merge ERRATA-01 items into Inst-03/08/09/10/11/12 prose and §15.2/§15.3, cite B160–B171 in-text, and key the bosonic-QEC primaries (GKP/cat/binomial/Kerr-cat) as B172+.
