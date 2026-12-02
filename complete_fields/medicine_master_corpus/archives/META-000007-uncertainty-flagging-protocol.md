---
title: "META-000007 — Uncertainty-Flagging Protocol"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000007-uncertainty-flagging-protocol.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "META-000004 (audit checklist), META-000006 (evidence grading), META-000012 (unresolved questions); domain_001 Ch 12 (medical uncertainty); EV-000016 (p-values)"
---
# META-000007 — Uncertainty-Flagging Protocol

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** META-000004 (audit checklist), META-000006 (evidence grading), META-000012 (unresolved questions); domain_001 Ch 12 (medical uncertainty); EV-000016 (p-values)

## 1. Purpose and scope

Medical knowledge is graded in certainty (META-000006), but certainty grading says nothing about *what kind* of uncertainty remains or how confident the corpus itself is in a specific statement. This record defines the corpus's uncertainty-flagging protocol: the controlled vocabulary and placement rules for signaling doubt, approximation, contestation, and absence of evidence. Its purpose is honesty without paralysis — readers must be able to distinguish "established fact" from "best current estimate" from "open question" at a glance.




## 2. The uncertainty taxonomy

Corpus text uses four flag categories, each with standard phrasing:

**U1 — Approximation.** Quantities that are estimates rather than measurements: epidemiological figures, prevalence rates, mortality counts, effect sizes from pooled analyses. Standard flag: *"(approximate)"* or *"figures approximate, early-2020s estimates"*. Applied pervasively in archive records (ORPH- and GUIDE- series do this consistently).

**U2 — Contested.** Claims where reputable evidence or authorities disagree: boundary definitions (asthma–COPD overlap), efficacy of marginal interventions (larazotide in celiac disease), pathogenicity of commensals (Blastocystis), regulatory thresholds. Standard flag: *"(contested)"* plus a one-line statement of the disagreement. The corpus never silently resolves contested items.

**U3 — Pending verification.** Claims correct at time of writing but requiring re-verification before citation as current: drug approvals/status, guideline versions, resistance patterns, prevalence estimates in fast-moving fields. Standard flag: *"verify locally"*, *"per current guidelines (verify date)"*, or a `Last verified` header field. Blueprint §9 mandates this for anything cited as current.

**U4 — Absence of evidence.** Explicit statements that the evidence base is empty or insufficient: *"no randomized trials have evaluated…"*, *"evidence is very low certainty"*, *"long-term safety unknown"*. Absence is stated plainly — it is never papered over with mechanistic speculation presented as fact.

## 3. Mechanistic vs. clinical certainty

A distinct axis: basic-science chapters (3–6 of the universal structure) describe mechanisms whose certainty language differs from clinical claims. Standard triad: **established** (replicated, consensus mechanism — e.g., β-1,3-glucan in fungal cell walls), **likely** (strong indirect evidence — e.g., glymphatic clearance role in sleep), **hypothesized** (active research question — e.g., specific function of a newly described cell type). Mechanistic claims are never upgraded to clinical certainties; a well-established mechanism does not imply a proven therapy.

## 4. Placement rules

- Flags attach to the *claim*, not the paragraph: parenthetical immediately after the figure/claim, or a dedicated "Evidence reviewed"/"Limitations" section in archive records.
- Every archive record header carries `Last verified:` — the date the record's factual claims were last checked against sources.
- CORPUS_LOG entries carry "Evidence reviewed" and "Unresolved questions" fields per blueprint §6 — these are the corpus-level uncertainty ledger.
- Treatise Ch 20 (advanced/emerging research) is where U2/U4 flags concentrate; Ch 19 (research and evidence) states the evidence state of the whole domain.

## 5. Forbidden patterns

- False precision: reporting "32.7%" when the source is "approximately one-third".
- Certainty laundering: converting "may reduce" → "reduces" through successive editing passes.
- Orphan hedges: "some studies suggest" without naming the studies, the direction of disagreement, or the certainty grade.
- Retrospective flag removal: once a claim is flagged contested/pending, the flag persists until a CORPUS_LOG entry documents resolution.

## 6. Worked examples

- **U1:** "schistosomiasis affects an estimated 236 million people (approximate; WHO 2023 figures)" — the flag travels with the number, not just the sentence.
- **U2:** "the benefit of adjunctive corticosteroids in PCP is contested — trials show mortality benefit in some severity strata but harm signals in others" — names the axis of disagreement.
- **U3:** "ibrexafungerp was approved for invasive candidiasis in 2023 (verify current label status and regional availability)" — time-stamped claim with verification hook.
- **U4:** "no disease-modifying therapy exists for Alzheimer's disease; cholinesterase inhibitors provide symptomatic benefit only" — states what is absent as firmly as what is present.

## 7. Flags in structured records

In archive records, U-flags concentrate in the "Evidence reviewed," "Limitations," and "Unresolved questions" sections rather than inline parentheticals — the record format gives them dedicated homes. The `Last verified` header field is itself a U3 mechanism. When a record's claims are superseded by newer evidence (e.g., a withdrawn drug, a revised guideline), the record is updated per META-000014 and its `Last verified` date bumped; silent staleness is the failure mode this protocol exists to prevent.

## 8. Anti-overflagging

Flags are precision instruments, not blanket disclaimers. A well-established claim ("penicillin treats syphilis") carries no flag; overflagging everything trains readers to ignore flags, which is worse than no flags. The calibration test: would a knowledgeable reader be surprised by the claim's certainty? If yes, flag it; if the claim is textbook-established, state it plainly. Flag density should be highest in Ch 19–20 (research/emerging) and lowest in foundational chapters — an inversion signals miscalibration worth auditing.

## 9. Interaction with grading and register

U-flags and GRADE grades are complementary: GRADE grades the *body* of evidence for a recommendation; U-flags mark *specific claims* needing caveats. Items that resist resolution (U2 persistent, U4 structural) are candidates for the unresolved-questions register (META-000012) when they recur across installments.
