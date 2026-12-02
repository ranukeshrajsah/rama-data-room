---
title: "META-000013 — Known-Issues Log"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000013-known-issues-log.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: "Active — living register"
last_verified: 2026-11-25
cross_references: "CORPUS_LOG.md; META-000004 (audit), META-000012 (unresolved questions — distinct: this log tracks *corpus defects/workflow problems*, not scientific open questions), META-000014 (update protocol)"
---
# META-000013 — Known-Issues Log

**Record type:** Meta/organizational register
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active — living register
**Last verified:** 2026-11-25
**Cross-references:** CORPUS_LOG.md; META-000004 (audit), META-000012 (unresolved questions — distinct: this log tracks *corpus defects/workflow problems*, not scientific open questions), META-000014 (update protocol)

## 1. Purpose and scope

The unresolved-questions register (META-000012) tracks what the *science* doesn't know. This log tracks what is wrong, missing, or fragile in the *corpus itself*: structural defects, numbering collisions, missing blueprints, stalled work, schema drift, and verification debts. Entries are append-mostly: issues are added when discovered, annotated when mitigated, and closed only when verified fixed. Nothing here is silently repaired — fixes are logged in CORPUS_LOG.md.


## 2. Issue format

`KI-NNNN | severity | area | description | status | first noted | resolution`.
Severity: **BLOCKER** (corpus correctness/usability), **MAJOR** (significant gap or inconsistency), **MINOR** (cosmetic or low-impact). Status: OPEN / MITIGATED / CLOSED / ACCEPTED (won't-fix with rationale).

## 3. Structural and registry issues

- **KI-0001 | MAJOR | blueprint/ | Missing blueprint files for department_08 (Clinical Departments) and department_16 (Occupational/Environmental band)** — domains 38 and 79 proceeded under working blueprints defined in their own treatise_part001.md files; recorded in CORPUS_LOG Entries 004–005. Status: ACCEPTED (working blueprints documented; formal blueprint files could be backfilled). First noted: Entry 004.
- **KI-0002 | MINOR | CORPUS_LOG.md | Duplicate entry numbers** — two "Entry 005" headers (domains 38 and 29) and two "Entry 008" headers (evidence and guidelines archives); also a bare bullet line after the last entry not under a numbered header. Append-only rule prohibits renumbering; future entries should use fresh numbers and auditors should treat numbers as labels, not sequence. Status: ACCEPTED. First noted: 2026-11-25.
- **KI-0003 | MAJOR | domains/ | Domain-number vs blueprint-label mismatches** — domain_029 drafted under blueprint file `department_06_microbiology.md` labeled "Domain 28"; resolved by user directive numbering it 029, logged in Entries 006–007. Status: CLOSED (documented). Verify no other domain/blueprint label mismatches exist — spot-check pending.
- **KI-0004 | MAJOR | domains/domain_081→092 | Misplaced content relocated** — health-systems treatise content written under nutrition domain was relocated to domain_092 (healthcare administration) as treatise_part004/005; headers and PROGRESS corrected in both domains (Entry 006). Status: CLOSED. Audit should verify no orphaned references to the old location remain.
- **KI-0005 | MINOR | blueprint §3 | Prefix registry incomplete** — blueprint lists 17 prefixes; EV-, ORPH-, META- added as working conventions not in the blueprint. Status: MITIGATED (documented in META-000002; blueprint amendment optional). Recommend a blueprint §3 amendment at next revision.

## 4. Content and verification issues

- **KI-0006 | MAJOR | archives/ | Archive population lag** — at phase transition, ~230 structured records were planned across diseases/anatomy/physiology/pharmacology/diagnostics/guidelines/evidence/rare_diseases/global_medicine/lifespan/history/technology/statistics; several archives remain thin or empty relative to treatise citation needs (e.g., DISEASE- covers 40 diseases vs. thousands referenced). Status: OPEN — ongoing population per phase-transition directive.
- **KI-0007 | MAJOR | corpus-wide | Word-count targets unmet for many domains** — treatise corpus reached ~5.04M words vs. ~7.5M target; deepening sweeps paused per "final completion" directive. Many domains sit at 30–45k words vs. ~75k target. Status: ACCEPTED for current phase (directive: final completion rather than expansion); completion criteria (META-000015) define what "done" means under this constraint.
- **KI-0008 | MINOR | domains/ | PROGRESS.md reconciliation debt** — some PROGRESS.md files may not reflect relocated parts or finisher-agent completions; Level-2 audits must reconcile tables vs. actual files. Status: OPEN.
- **KI-0009 | MINOR | archives/META-000005 | Terminology master list is seed-stage** — ~120 terms vs. ~500 target; deprecated-term enforcement uneven across domains drafted before the list existed. Status: OPEN — expand during audit pass.
- **KI-0010 | MINOR | archives/META-000009 | Bibliography master index under construction** — source classes defined; per-source indexing incomplete; treatise citations not yet fully rolled up. Status: OPEN.

## 5. Workflow issues

- **KI-0011 | MINOR | generation | Agent stall pattern** — agents completing part005 but terminating before part006 required dedicated finisher agents (domains 044, 057, 011 per Entry 006). Mitigation: continuity protocol (META-000008) makes resume cheap; no structural fix needed. Status: ACCEPTED.
- **KI-0012 | MINOR | CORPUS_LOG.md | Parallel-agent log interleaving** — deepening sweep entries compress ~55 agents' work into single entries; per-domain detail lives in PROGRESS.md files. Auditors needing per-domain word counts must use `wc -w` on domain directories, not the log. Status: ACCEPTED (documented here for auditor guidance).

## 6. Triage guidance for auditors

When an audit surfaces a new defect: first ask whether it is a *content* problem (wrong claim → fix per META-000014 U-B), a *structure* problem (missing file/schema violation → KI entry + fix), a *process* problem (stall, mislabel → KI entry + protocol note), or a *scope* problem (missing blueprint/archive coverage → KI entry + possibly UQ register cross-reference). Content fixes do not need KI entries unless systemic; structural and process problems always do. The test: would a future auditor benefit from knowing this happened? If yes, log it.

## 7. Governance

New issues are appended with the next KI- number. Mitigations and closures reference the CORPUS_LOG entry that resolved them. The register is reviewed at every Level-3 corpus audit (META-000004). ACCEPTED items require a one-line rationale; nothing is accepted silently.
