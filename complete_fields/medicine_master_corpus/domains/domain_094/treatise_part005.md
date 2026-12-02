---
title: "DOMAIN 94 — PATIENT SAFETY, MEDICAL QUALITY AND CLINICAL GOVERNANCE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_094/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
status: "IN PROGRESS — Part 005"
continuation_of: "`treatise_part003.md` (safety science foundations) and `treatise_part004.md` (quality improvement science) — this installment covers Chapters 6 and 9: how harm arises mechanistically through the delivery system, and how safety events present clinically."
chapter_coverage_in_this_installment: "Chapter 6 deep-dive — the pathophysiology of harm (medication, diagnostic, surgical, communication, technology, staffing, and organizational failure mechanisms); Chapter 9 deep-dive — the clinical presentation of safety events (adverse events, near misses, sentinel events, medication errors, diagnostic delays, infections, patient complaints, and staff-reported concerns)."
---
# DOMAIN 94 — PATIENT SAFETY, MEDICAL QUALITY AND CLINICAL GOVERNANCE

## Treatise — PART 005: HARM MECHANISMS AND CLINICAL PRESENTATION — THE PATHOPHYSIOLOGY OF SAFETY EVENTS

**Status:** IN PROGRESS — Part 005
**Continuation of:** `treatise_part003.md` (safety science foundations) and `treatise_part004.md` (quality improvement science) — this installment covers Chapters 6 and 9: how harm arises mechanistically through the delivery system, and how safety events present clinically.
**Chapter coverage in this installment:** Chapter 6 deep-dive — the pathophysiology of harm (medication, diagnostic, surgical, communication, technology, staffing, and organizational failure mechanisms); Chapter 9 deep-dive — the clinical presentation of safety events (adverse events, near misses, sentinel events, medication errors, diagnostic delays, infections, patient complaints, and staff-reported concerns).

---

### 6.1 Why harm has a mechanism

In clinical medicine, pathophysiology explains *how* disease produces its signs and symptoms — the causal chain from insult to presentation. Safety science requires an analogous construct: a **pathophysiology of harm** that explains *how* a system failure produces patient injury. The analogy is exact in its most important respect and misleading in its most obvious one.

It is exact because harm in healthcare is rarely instantaneous or single-causal. Like disease, it results from interacting processes — an order entered incorrectly, transmitted through a pharmacy system with a look-alike drug, administered without an independent verification, and discovered only when the patient deteriorates twelve hours later. Each stage is survivable; the concatenation is not. Understanding the mechanism means tracing the chain, not condemning the last link.

It is misleading because "pathophysiology" in medicine is grounded in verifiable biology, while harm mechanisms are grounded in engineered and social systems whose "anatomy" is organizational. A medication error has no lesion; its mechanism is a sequence of decisions, interfaces, and constraints. The correct borrowing from clinical medicine is therefore methodological, not ontological: take the harm event seriously as a phenomenon with structure, trace its mechanism stepwise, and distinguish the proximal insult from the distal conditions that made it possible.

This chapter treats eight mechanism families — medication, diagnostic, surgical/procedural, communication/handoff, technology-mediated, staffing/fatigue, organizational, and surveillance-related. Each follows the same internal logic: the failure is located at a *stage* of a workflow, the stage is made vulnerable by *design or condition*, and the harm materializes when the failure *passes undetected* through the remaining defenses. Part 003 established the theoretical framework (Swiss cheese, latent/active failures, just culture); this chapter instantiates it.

A methodological caveat applies throughout: most mechanism evidence is observational — incident investigations, closed-claims analyses, trigger-tool studies, and qualitative work-as-done research — rather than experimental. Controlled trials of error mechanisms are neither ethical nor feasible; the evidentiary tier for this chapter is therefore "well-replicated observational and consensus," and specific quantitative claims should be read with the appropriate uncertainty.

### 6.2 Medication error mechanisms

Medication errors are the best-characterized harm mechanism in healthcare because they are both common and measurable. The **five-stage model** organizes the mechanism by workflow stage: **prescribing** (order entry, selection of drug/dose/route/frequency), **transcribing** (historically manual, now largely electronic order transmission), **dispensing** (pharmacy verification, preparation, packaging), **administering** (retrieval, preparation, patient identification, delivery), and **monitoring** (response assessment, lab follow-up, adverse-event detection). Errors at each stage have distinct mechanisms and distinct countermeasures — and errors *between* stages (transitions) are disproportionately dangerous because accountability diffuses.

**Prescribing-stage mechanisms.** The dominant modern prescribing mechanism is the **selection error**: choosing the wrong drug from a dropdown or order set because names are similar, doses overlap, or the prescriber's intent was ambiguous. Computerized physician order entry (CPOE) reduced transcription errors dramatically but introduced new selection-error modes — alert fatigue, copy-forward propagation of stale orders, and dose-default fields that inherit yesterday's values. The mechanism is cognitive before it is technical: the interface presents hundreds of near-equivalent options and rewards speed. Weight-based dosing in pediatrics and renal-adjusted dosing in geriatrics add a second mechanism — **calculation error** — where the arithmetic is correct but the inputs (weight in kg vs lb, creatinine clearance estimate, ideal vs actual body weight) are wrong or ambiguous.

**Dispensing-stage mechanisms.** Pharmacy verification catches most prescribing errors, but the mechanism fails in predictable ways: **look-alike/sound-alike (LASA) drugs** packaged or named similarly; **high-alert medications** (anticoagulants, insulin, chemotherapy, concentrated electrolytes, opioids) where a single decimal error is catastrophic; **concentrated electrolyte storage** where potassium chloride or sodium chloride vials sit within reach of workflow that should never touch them. The classic mechanism — the "salt poisoning" cases of concentrated electrolytes accidentally pushed IV — is now largely engineered out by removing the products from units entirely; that is the correct response, since the mechanism was never "nurses were careless" but "a lethal product was one slip away from routine workflow."

**Administration-stage mechanisms.** Bedside verification systems (barcoded medication administration, BCMA) interpose a scan-check between the medication and the patient. The mechanism of BCMA failure is instructive: rather than eliminating administration errors, it relocates them. Nurses develop **workarounds** — scanning a second patient's wristband, affixing the patient's barcode to the medication bin, or overriding alerts — because the technology's timing conflicts with clinical reality (medications arrive before the patient is in the room; patients are off the unit for procedures; scanners fail). Each workaround is locally rational and globally corrosive: it restores workflow velocity at the cost of the safety interlock. The deeper mechanism is the **imposition of a technology whose embedded assumptions about work-as-imagined diverge from work-as-done** (Part 003, §5.1.5). Studies consistently show BCMA reduces but does not eliminate medication errors, and error rates rebound where workarounds become normalized — a pattern the Swiss cheese model predicts exactly: the new slice of cheese has holes too.

**Monitoring-stage mechanisms.** The most dangerous medication mechanism is **failure to detect** — the drug was given correctly but the patient is being harmed by an unrecognized adverse effect, or an ordered monitoring test was never resulted or acted upon. Heparin-induced thrombocytopenia, opioid-induced respiratory depression, and digoxin toxicity all produce harm through monitoring gaps rather than administration errors. This mechanism is structural: monitoring requires a *closed loop* — someone must notice the abnormal value, attribute it to the drug, and respond — and loops break at every handoff, every shift change, and every instance where the abnormal result sits in an inbox nobody owns.

**Transition-of-care mechanisms.** Medication reconciliation — comparing medication lists across admission, transfer, and discharge — is the countermeasure, but the mechanism of reconciliation failure is *information architecture*: the reconciled list lives in a different system than the one the receiving clinician uses; discrepancies are documented but not communicated; and the receiving clinician has no way to know whether the list represents the best available information or a stale snapshot. The harm mechanism at transitions is therefore not the reconciliation act itself but **uncertainty about which list is authoritative** — a design problem masquerading as a procedural one.

The mechanism deserves a second look because it explains why reconciliation fails *even when performed perfectly*. A pharmacist who reconciles a list at 2 p.m. produces a correct document at 2 p.m.; by the time the receiving clinician reads it, a new medication has been started, another discontinued, and a dose changed. Reconciliation is a *point-in-time* intervention applied to a *continuously changing* process — the same structural mismatch that makes any static checklist vulnerable to dynamic reality. The countermeasures that address this (real-time med-list synchronization, pharmacist-led discharge counseling, post-discharge phone follow-up) all accept that the list will always be slightly stale and compensate for it through redundancy and timing rather than through perfect accuracy at a single moment.

#### 6.2.7 High-alert medication classes and their specific mechanisms

The high-alert medication concept — drugs that carry a heightened risk of harm when misused — organizes medication safety by *therapeutic class* rather than by workflow stage. Each class has a characteristic mechanism:

- **Anticoagulants** (warfarin, heparin, DOACs): the mechanism is **narrow therapeutic index combined with delayed feedback**. A dose error does not produce immediate harm; it produces a slowly accumulating anticoagulant effect that manifests days later as bleeding or thrombosis. The mechanism is therefore *monitoring-dependent*: the drug is only safe if the monitoring loop (INR checks, platelet counts for heparin, renal function for DOACs) is closed. Warfarin's mechanism is further complicated by drug–drug and drug–food interactions that make the dose unstable across the patient's entire stay — the error is often not a wrong dose but a *correct dose applied to a changed physiology*.
- **Insulin**: the mechanism is **dose ambiguity between units and concentration**. Insulin is measured in units, not milligrams; it comes in multiple concentrations (U-100, U-200, U-300, U-500); and sliding-scale orders introduce a second calculation layer (blood glucose → units). The mechanism of harm is *decimal error amplified by concentration ambiguity* — a 10-fold overdose is easy to write and catastrophic to give.
- **Chemotherapy and biologics**: the mechanism is **patient-specific dosing with irreversible toxicity**. Chemotherapy doses are calculated from body surface area or weight; a single decimal error produces a 10-fold overdose; and the toxicities (myelosuppression, cardiotoxicity, neurotoxicity) are often irreversible. The verification mechanism is correspondingly layered — dual pharmacist verification, independent dose recalculation, and in many institutions a mandatory second-clinician check — but each layer is itself subject to normalization of deviance.
- **Concentrated electrolytes**: the mechanism is **product availability** — the drugs are necessary but lethal if given undiluted or too rapidly; the standard countermeasure is removal from units entirely (pharmacy-only preparation), converting a workflow problem into a procurement problem.
- **Opioids**: the mechanism is **respiratory depression with delayed onset** — the patient receives the correct dose for pain but the cumulative effect across multiple doses, or the interaction with a sedative, produces apnea hours later. The mechanism is *monitoring failure* more than administration failure: continuous or frequent respiratory monitoring, not the dose itself, is the safety-critical element.
- **Neuromuscular blockers**: the mechanism is **paralysis without analgesia** — the patient cannot move or breathe but may still feel pain; awareness under paralysis is a recognized harm mechanism distinct from over-relaxation. The countermeasure is processed EEG or other depth-of-anesthesia monitoring, which remains unevenly adopted.

#### 6.2.8 Pediatric and geriatric medication mechanisms

Two populations have distinct mechanism profiles. **Pediatric** medication errors center on *weight-based dosing*: every dose is a calculation, the weight may be stale or estimated, and the margin for error is narrow because children's pharmacokinetics differ from adults'. The mechanism is **calculation under time pressure with incomplete information** — the child's current weight may not have been measured, the parent's report may be in pounds while the order is in kilograms, and the prescriber may be dosing from memory rather than a calculator. Ten-fold errors (decimal point misplacement) are the classic pediatric mechanism and are disproportionately fatal because children's smaller body mass offers less physiological reserve.

**Geriatric** medication errors center on *polypharmacy and altered pharmacokinetics*: patients on 10+ medications have more opportunities for interaction, more chances for a drug to be continued past its indication, and reduced renal/hepatic clearance that makes standard doses excessive. The mechanism is **accumulation** — each individual dose is correct, but the cumulative drug burden produces harm through interactions, falls, delirium, or bleeding. Deprescribing — the systematic removal of unnecessary medications — is the countermeasure, and it is itself a mechanism of harm when done poorly (abrupt discontinuation of benzodiazepines, for instance, can precipitate withdrawal seizures).

### 6.3 Diagnostic error mechanisms

Diagnostic error — a missed, delayed, or wrong diagnosis — is now recognized as the largest single category of malpractice harm and one of the least systematically measured. Its mechanism differs fundamentally from medication and surgical error: there is no checklist of diagnoses to check against, and the failure occurs inside a reasoning process rather than a workflow.

**Cognitive mechanisms.** The dominant models are dual-process theories: **system 1** (fast, pattern-matching, intuitive) and **system 2** (slow, analytical, effortful). Diagnostic error mechanisms include:

- **Anchoring**: the first plausible diagnosis captures subsequent interpretation; contrary evidence is assimilated into the anchor rather than triggering reconsideration.
- **Availability**: recent or memorable cases distort probability estimates — after a string of pulmonary emboli, every dyspneic patient looks like a PE.
- **Premature closure**: accepting a diagnosis before it is adequately supported, stopping the search for alternatives.
- **Search satisficing**: once one explanation is found, the search ends — even if a second, concurrent pathology exists.
- **Base-rate neglect**: judging by the case's dramatic features rather than the disease's population frequency — rare diseases feel common when you're looking for them.
- **Commission vs omission biases in testing**: ordering the test that confirms the leading hypothesis while failing to order the one that would exclude the dangerous alternative.

These mechanisms are individually documented and collectively insufficient: cognitive biases explain *how* a clinician might err but not *why* the same clinician errs more often on night shift, in a crowded ED, with an EHR that buries the key finding on page four of a note. The complete mechanism is always **cognitive × contextual**.

**System mechanisms.** Diagnostic error also propagates through the same workflow failures as other harms: results lost between laboratories and clinicians, critical values that never get acknowledged, handoffs that lose the pending differential, and follow-up systems that assume someone else owns the loop. A substantial fraction of diagnostic harm is not reasoning failure at all but **result-management failure** — the right diagnosis was in the chart, in the lab system, or in a letter that nobody read.

#### 6.3.1 The result-management mechanism in detail

The result-management failure deserves its own analysis because it is the largest *modifiable* component of diagnostic harm. The mechanism is a closed-loop problem: a test is ordered (loop opened), the result is produced (loop still open), the result must be communicated to the ordering clinician (loop narrows), the clinician must review it (loop narrows further), and the clinician must act on it (loop closed). The loop breaks at every stage:

- **Ordering**: the order is placed but never completed (patient discharges before the test, specimen is lost, test is canceled).
- **Production**: the result is generated but flagged as "normal" by a range that does not account for the clinical context (a "normal" troponin in a patient with ongoing chest pain; a "normal" D-dimer in a patient with a known PE).
- **Communication**: the result is routed to the wrong clinician (the ordering physician has rotated off; the covering physician does not know the result exists).
- **Review**: the result is in the inbox but the clinician is too busy to review it — the mechanism is *attention deficit*, not negligence.
- **Action**: the result is reviewed but no action is taken — the clinician sees the abnormal value but does not connect it to the patient's presentation, or assumes someone else will act.

The mechanism is fundamentally the same as the medication monitoring loop (Part 003, §5.x): a closed loop that depends on every human and every interface performing correctly, with no automated backup when any link fails. The countermeasures — critical-value notification systems, result-management dashboards, closed-loop communication protocols for abnormal results — are all attempts to *automate the loop* or at least to *detect when it is open too long*. Their effectiveness varies with implementation fidelity, and the mechanism of failure when they fail is the same as when they succeed: human attention is the bottleneck, and no technology eliminates it.

#### 6.3.2 The diagnostic time-out and cognitive forcing strategies

The **diagnostic time-out** — a structured pause, typically at the point of diagnosis commitment, to ask "what else could this be?" — is the emerging countermeasure, and its evidence base is still developing (Part 002 survey; observational only at present). The mechanism it targets is **premature closure**: the moment when the clinician decides "this is X" and stops searching. The time-out inserts a forcing function — a required question — at exactly the point where the cognitive mechanism is most vulnerable.

Cognitive forcing strategies extend the idea: **diagnostic checklists** (structured lists of high-risk diagnoses to consider in specific presentations), **cognitive debiasing training** (teaching clinicians to recognize their own biases), **structured handoffs** that transmit not just the diagnosis but the *differential and its uncertainty*, and **second opinions** as a mandatory check for high-stakes diagnoses (cancer, rare diseases, surgical candidates). The evidence for each is observational or theoretical; none has the experimental support of a medication safety intervention, largely because diagnostic error is harder to measure and harder to study in controlled trials.

The honest assessment: diagnostic error is the domain's most underdeveloped safety science. We know the mechanisms (cognitive biases, system failures, result-management gaps) but we lack the measurement tools, the intervention trials, and the implementation science to know which countermeasures actually reduce harm at scale. This is the frontier of patient safety research.

### 6.4 Surgical and procedural error mechanisms

Surgical harm mechanisms cluster around three failure points: **wrong target**, **retained foreign body**, and **postoperative deterioration**.

**Wrong-site/wrong-procedure mechanisms.** The mechanism is a *verification failure* at the interface between scheduling, consent, marking, and incision. Each layer can fail: the consent names the correct site but the schedule says otherwise; the mark is placed on the correct site but the patient is positioned such that it becomes ambiguous; the time-out is conducted while the team is simultaneously scrubbing and the discussion is perfunctory. The universal protocol — verify, mark, time-out — inserts three independent checks, but checks share a common-mode failure: if all three rely on the same flawed assumption (the schedule is correct), all three fail together. This is the Swiss cheese alignment problem in its purest form, and it explains why wrong-site surgery persists at low rates even with universal protocols: the protocols catch *most* trajectories, not all.

**Retained-item mechanisms.** The surgical count is the designated defense, but its mechanism of failure is instructive: counts are performed by humans under time pressure, at the end of long procedures, and are subject to **normalization of deviance** (Part 003) — teams learn that discrepancies are usually resolved by recounting, so recounting becomes routine rather than alarming. Retained items therefore cluster in emergency cases, cases with staff turnover mid-procedure, and cases with multiple simultaneous counts (instruments, sharps, sponges) where cognitive load peaks. The mechanism is not "forgot to count" but "the counting system has a documented false-negative rate that the team has learned to discount."

**Anesthesia mechanisms.** Anesthesia's mechanism is **physiological monitoring against pharmacological depression**: the system must detect the moment when the margin between surgical anesthesia and cardiovascular/respiratory collapse narrows. Modern monitoring (capnography, pulse oximetry, neuromuscular monitoring, processed EEG in some contexts) has made this one of healthcare's genuine safety successes — anesthesia mortality has fallen by orders of magnitude over five decades, largely through monitoring standardization rather than through any single intervention. The remaining mechanisms are at the edges: **emergence and handoff** (the period when monitoring attention relaxes while residual drug effects persist), **OSA and difficult airways** (anatomical variation that defeats standard plans), and **medication errors in the anesthesia workspace** (the most error-dense environment in the hospital by some measures, where dozens of syringes with similar labels coexist under time pressure).

**Postoperative deterioration mechanisms.** The mechanism here is **detection latency**: patients deteriorate on surgical wards where monitoring is intermittent (vital signs every 4–8 hours) and nursing ratios are lowest. The failure is not that deterioration occurs — some patients will always deteriorate — but that the system's surveillance frequency is too low to catch the trajectory early enough for intervention. This is the mechanism that rapid response teams and continuous monitoring aim to address, with mixed evidence (Part 002, §16.3).

#### 6.4.1 Procedure-specific mechanism families

Beyond the three dominant surgical mechanisms, several procedure-specific families recur:

- **Central line mechanisms**: the mechanism is **insertion-site infection** — the catheter is a foreign body that breaches the skin barrier and provides a direct path for organisms to enter the bloodstream. The bundle countermeasures (maximal sterile barrier, chlorhexidine prep, site selection, daily necessity review) each address a specific mechanism: barrier reduces contamination at insertion, antisepsis reduces the skin flora, femoral-site avoidance reduces contamination risk, and daily review reduces the duration of exposure. The mechanism is *time-dependent*: every day the line remains, the risk accumulates, which is why removal is as important as insertion technique.
- **Transfusion mechanisms**: the mechanism is **wrong-product administration** — a unit of blood intended for patient A is transfused to patient B, or the wrong component (red cells vs platelets vs plasma) is given. The verification mechanism is *two-person independent check* — two clinicians independently verify the unit, the patient, and the order — but the mechanism of failure is *automation bias in reverse*: the second person confirms the first person's work rather than independently verifying, a phenomenon documented in human factors research as "verification without vigilance."
- **Endoscopy and GI procedures**: the mechanism is **incomplete examination** — the procedure is performed but the examination is incomplete (the colonoscopy that misses a lesion because the prep was inadequate or the scope did not reach the cecum). The mechanism is *quality of the procedure*, not safety of the procedure — a distinction that matters because the harm is a missed diagnosis rather than a complication.
- **Interventional radiology and cardiology**: the mechanism is **contrast and radiation exposure** — procedures that are individually safe but cumulatively harmful when repeated; the mechanism is *dose accumulation* over a patient's lifetime, which is invisible to any single procedure's safety check.

### 6.5 Communication and handoff failure mechanisms

Communication failures are implicated in a large fraction of sentinel events, and their mechanism is structural rather than personal. **Handoffs** — shift changes, service transfers, admission/discharge — are the highest-risk communication moments because they are *compressed in time*, *lossy by design* (not everything can be transmitted), and *unidirectional* (the outgoing clinician's knowledge is only as good as the incoming clinician's reconstruction of it).

The mechanism of handoff failure is **information entropy**: each handoff is a lossy compression of a complex clinical situation into a brief verbal or written summary. Critical details — the pending culture result, the family conversation that hasn't happened yet, the patient's baseline confusion versus new delirium — are the first to be dropped because they don't fit the standard format. Standardized tools (SBAR, I-PASS) reduce entropy by mandating structure, but they cannot eliminate it; the residual mechanism is **the gap between what was said and what was understood** — the incoming clinician who nodded along but did not register the significance of the detail.

**Closed-loop communication** — the read-back, the confirmation — is the countermeasure at the point of information transfer, and its absence is the mechanism at the point of information *use*: an order given but never confirmed, a critical result communicated but never acknowledged, a handoff completed but never closed.

#### 6.5.1 The SBAR/I-PASS mechanism and its limits

Structured communication tools (SBAR — Situation, Background, Assessment, Recommendation; I-PASS — Illness severity, Patient summary, Action list, Situation awareness and contingency planning, Synthesis by receiver) work by *forcing the transmission of specific categories of information* that unstructured handoffs tend to drop. The mechanism is *schema enforcement*: the template ensures that the incoming clinician receives the illness severity, the action items, and the contingency plan, not just the diagnosis.

But the mechanism has limits that are structural rather than implementation failures:

- **The synthesis problem**: I-PASS includes a "synthesis by receiver" step — the incoming clinician must repeat back their understanding — but in practice this is often abbreviated to "okay" or "got it" because the outgoing clinician is leaving and the incoming clinician is already managing a new patient. The mechanism fails at exactly the point it is designed to protect.
- **The cognitive load problem**: handoffs occur at the end of shifts when both parties are fatigued; the structured format reduces entropy but cannot eliminate the attention deficit that makes even a perfect handoff incompletely received.
- **The context problem**: SBAR and I-PASS are designed for clinical handoffs; they do not address the *interprofessional* handoffs (nurse to physician, physician to pharmacist, clinician to patient) where the communication failure mechanism is different — not information loss but *authority gradient* (the junior clinician who does not feel empowered to question the senior's plan).

#### 6.5.2 Interprofessional communication mechanisms

The authority gradient is the interprofessional mechanism most associated with catastrophic events: the nurse who does not question the surgeon's plan, the resident who does not question the attending's diagnosis, the pharmacist who does not question the prescriber's order. The mechanism is *hierarchical deference* — the junior clinician's silence is locally rational (questioning authority has social costs) and globally catastrophic (the error that nobody questioned proceeds unchallenged).

The countermeasure is **psychological safety** — the shared belief that the team is safe for interpersonal risk-taking — which is itself a property of the organization's safety culture (Part 003, §5.1.4). Teams with high psychological safety have more communication, more questions, and fewer catastrophic errors; teams with low psychological safety have silence that is indistinguishable from agreement. The mechanism is therefore not the communication tool but the *climate in which the tool is used* — a blunt-end condition, not a sharp-end skill.

### 6.6 Technology-mediated error mechanisms

The EHR is simultaneously healthcare's greatest safety tool and its most complex error substrate. Its mechanism of harm operates at several levels:

- **Alert fatigue**: clinical decision support generates hundreds of alerts per clinician per day; the mechanism is *signal dilution* — when 90% of alerts are overridden, the 10% that matter are overridden too. The system trains its users to ignore it.
- **Copy-forward contamination**: documentation templates propagate yesterday's findings, diagnoses, and plans into today's note; the mechanism is *stale data presented as current*, which is more dangerous than missing data because it is plausible.
- **Interface-induced slips**: dropdowns that require scrolling past similar options, default doses that are convenient but wrong for the specific patient, order sets that bundle inappropriate items for edge cases.
- **Automation bias**: clinicians over-trust system recommendations — accepting the CDS suggestion without independent verification, or conversely ignoring clinical judgment that contradicts the algorithm.
- **Data fragmentation**: the medication list in the EHR, the lab result in the LIS, the imaging in the PACS, and the nursing note in a flowsheet are separate systems; the mechanism of error is *the clinician who never sees the whole picture* — not because the information doesn't exist but because it exists in pieces that require active assembly.

Barcode medication administration, smart infusion pumps, ADCs, and specimen-labeling systems each introduce their own workaround ecosystems (Part 002, §14.4). The general mechanism is **technology creates new error types while suppressing old ones** — the net effect is positive but the residual errors are *new and less understood*, because they emerge from the interaction between human and machine rather than from either alone.

#### 6.6.1 The interoperability mechanism

A subtler technology mechanism operates at the *system* level rather than the *device* level: **interoperability failure**. The EHR, the laboratory information system, the pharmacy system, the radiology PACS, and the nursing documentation system are often separate products that exchange data imperfectly. The mechanism of harm is *the clinician who sees an incomplete picture* — the medication list that is missing the drug the patient takes at home, the allergy that was entered in one system but not propagated to another, the lab result that was resulted in the LIS but never appeared in the EHR's results feed.

This mechanism is distinct from the EHR's internal usability problems: even a perfectly designed EHR cannot compensate for data that lives in a system it cannot access. The harm mechanism is therefore *architectural* — the organization's technology procurement decisions (which vendor for which function, whether to integrate or federate) create the conditions under which information is fragmented, and the clinicians at the sharp end inherit the fragmentation as cognitive load.

#### 6.6.2 AI and automation mechanisms

Emerging technology adds new mechanism families: **automation bias** (over-trusting algorithmic recommendations), **automation surprise** (the system behaves unexpectedly and the clinician does not understand why), **data drift** (the model's training data no longer represents the current population), and **feedback loops** (the system's recommendations change clinician behavior, which changes the data, which changes the model). These mechanisms are largely theoretical at present — the empirical literature on AI safety in healthcare is nascent — but the pattern is consistent with every prior technology: the tool is safer than the alternative, but the residual errors are *new and poorly understood*.

### 6.7 Staffing, fatigue, and resource mechanisms

The mechanism here is **capacity deficit**: the system's demand exceeds its designed capacity, and the deficit is absorbed by the humans in the system through overtime, skipped breaks, compressed handoffs, and cognitive overload. The harm mechanism is indirect but well-documented: fatigue degrades the same cognitive functions that diagnostic reasoning and medication verification depend on; understaffing reduces the redundancy that makes double-checks meaningful (two nurses who both know the patient catch each other's errors; one nurse checking alone does not).

The ACGME duty-hour reforms reduced resident work hours but did not eliminate fatigue — the mechanism shifted from *continuous wakefulness* to *sleep disruption* and *handoff frequency*. The deeper mechanism is **the substitution of human resilience for system design**: when a unit is chronically short-staffed, the "safety margin" is the nurses' willingness to stay late, skip breaks, and absorb the overload — a margin that erodes invisibly until it doesn't.

#### 6.7.1 The workload mechanism in detail

The workload mechanism deserves expansion because it is the most *ubiquitous* latent condition in healthcare and the least often addressed as a safety issue. The mechanism is **cognitive overload**: clinicians are asked to perform more tasks, in less time, with less redundancy, and the overload degrades exactly the functions that safety depends on — attention, verification, communication, and judgment.

The evidence is consistent across domains: nurses with higher patient loads have more medication errors and more missed care; physicians with more patients per day have higher diagnostic error rates; residents working longer hours have more attentional failures. But the mechanism is not simply "more work = more errors" — it is *the specific way overload degrades safety*: skipped double-checks, abbreviated handoffs, deferred documentation, and the cognitive triage that deprioritizes the verification steps that feel redundant. The mechanism is therefore *selective* — the errors are not random but clustered in the steps that are most likely to be skipped under pressure.

#### 6.7.2 The experience gradient mechanism

A related mechanism is **experience asymmetry**: the safety-critical tasks (medication verification, diagnostic reasoning, surgical decision-making) are performed by the least experienced clinicians — residents, new nurses, agency staff — while the most experienced clinicians (attendings, senior nurses) are consumed by supervision, documentation, and administrative work. The mechanism is *inverted mentorship*: the people who most need oversight have the least access to it, and the people who could provide oversight are too busy to provide it. This mechanism is particularly pronounced during staffing shortages, when the most experienced clinicians are pulled into direct care and the least experienced are left unsupervised.

### 6.8 Organizational failure mechanisms

The blunt-end mechanisms are the ones most likely to be misattributed to individuals:

- **Production pressure**: throughput targets, boarding times, and financial margins create the local rationality (Dekker's term) under which corner-cutting becomes the *correct* action. The nurse who skips the second patient check because the ED is flooding is not negligent; the system that makes the check optional under pressure is negligent.
- **Normalization of deviance** (Vaughan): repeated successful deviations from procedure teach the organization that the procedure is wrong, not the deviation. The time-out that is skipped for "quick cases" eventually becomes the time-out that is skipped for all cases.
- **Normalization of silence**: when incident reporting produces no visible response, reporting stops; when near-misses are never discussed, they become invisible; when leadership never walks the floor, the sharp end learns that safety concerns are not heard.
- **Metric gaming**: when a measure becomes a target (Part 004), the mechanism is *measure-capture* — the organization optimizes for the metric rather than the underlying safety goal, producing compliance theater that insulates the system from the signal it was designed to receive.

### 9.1 How safety events present clinically

Chapter 9 asks the clinical counterpart to Chapter 6's mechanistic question: *what does harm look like at the bedside?* The presentation is the observable endpoint — the deterioration, the complaint, the unexpected death — and recognizing safety events requires the same diagnostic discipline as recognizing disease.

**Adverse events** present as *unexpected clinical deterioration or complication* in the context of care that should have been safe. The clinical pattern is always the same shape: a patient who was stable or improving develops a new problem that is not explained by the natural history of their disease — the post-operative fever that is actually an infected retained sponge, the "pneumonia" that is actually aspiration from a feeding tube misplaced during insertion, the "sepsis" that is actually contaminated IV fluid.

The diagnostic challenge is **attribution**: distinguishing a safety event from a natural complication. A post-operative fever could be atelectasis (common, self-limited), pneumonia (clinical), wound infection (safety-relevant), or retained foreign body (safety-critical) — and the presentations overlap. The mechanism of diagnostic delay is the same as in any differential diagnosis: the most common explanation is assumed until the evidence forces reconsideration. The safety-specific version is that the *most dangerous* explanations (retained item, wrong-site surgery, medication error) are the rarest, so they are the last to be considered — a base-rate problem applied to iatrogenic harm.

#### 9.1.1 The tempo of harm: why timing is diagnostic

A clinically useful dimension of safety-event presentation is **tempo** — the interval between the causal event and the observable harm. Different mechanisms have characteristic tempos:

- **Immediate** (minutes to hours): wrong-site surgery, retained sharps, anaphylaxis to a medication, transfusion reaction, opioid-induced respiratory depression. The presentation is dramatic and temporally proximate to the error; attribution is usually easy.
- **Early** (hours to days): surgical site infection, medication interactions, pressure injury formation, falls with injury, early sepsis from a contaminated line. The presentation is delayed enough that the causal event is no longer obvious but recent enough that investigation can still reconstruct it.
- **Late** (days to weeks): warfarin-related bleeding, chemotherapy toxicity, C. difficile after antibiotics, SSI presenting after discharge, diagnostic delay culminating in advanced disease. The presentation is so delayed that the causal chain is often lost — the patient presents with "pneumonia" and nobody asks whether the diagnosis was delayed by six weeks.
- **Chronic** (months to years): cumulative radiation exposure, repeated contrast nephropathy, long-term opioid dependence after surgical prescribing, missed cancer diagnosed at an advanced stage. The presentation is indistinguishable from natural disease; the safety event is invisible unless someone reconstructs the history.

The tempo mechanism has a direct implication for surveillance: trigger tools and incident reporting are biased toward immediate and early presentations because they are the only ones the system can still see. The late and chronic presentations — which may represent the largest burden of harm — are systematically undercounted because the causal event is no longer reconstructable.

**Near misses** present as *caught errors* — the wrong dose that was questioned before administration, the abnormal lab that was rechecked before acting, the allergy that was caught at the pharmacy window. Near misses are clinically invisible (no patient harm occurred) but organizationally visible — they are the system's warning lights, and their presentation to the safety system depends entirely on reporting culture.

**Sentinel events** — the subset of adverse events causing death or permanent harm — present as *the events that trigger external review*. Their clinical presentation is no different from any other harm event; what distinguishes them is severity and the organizational response they demand.

**Medication error presentations** cluster into recognizable patterns: opioid-induced respiratory depression (the post-operative patient who stops breathing hours after the last PCA dose), anticoagulant bleeding (the patient whose INR creeps to 8 because the warfarin dose was never adjusted after antibiotics were stopped), insulin-related hypoglycemia (the patient who was NPO for a procedure but still received scheduled insulin), and concentrated-electrolyte errors (the arrest that follows an undiluted potassium push). Each has a characteristic *tempo* — the time between error and harm — that is itself diagnostic: heparin errors present within hours, chemotherapy errors within days, warfarin errors within weeks.

**Diagnostic delay presentations** are the most insidious: the patient who returns repeatedly with the same complaint and is repeatedly reassured; the "gastroenteritis" that is actually appendicitis; the "anxiety" that is actually a pulmonary embolism; the "UTI" that is actually pyelonephritis progressing to sepsis. The presentation is always *the same complaint, reframed* — the diagnostic error's signature is repetition without resolution.

**Infection presentations** are the most objectively identifiable: CLABSI presents as fever and positive blood cultures in a patient with a central line; CAUTI as fever and cloudy urine in a catheterized patient; SSI as wound erythema, drainage, or dehiscence; C. difficile as diarrhea after antibiotics. The diagnostic challenge is distinguishing *healthcare-associated* infection from *community-acquired* infection — the same organism, the same presentation, the different implication for whether the system failed.

**Patient complaints** are the most underutilized safety signal. The patient who says "they almost gave me the wrong medication" or "I don't think they listened when I told them I was allergic" is reporting a near miss or a latent error — and most organizations have no systematic mechanism to capture, classify, and act on these reports. The mechanism of complaint-safety is *the patient's unique position at the sharp end of their own care* — they experience the full workflow that clinicians only see in fragments.

**Staff-reported concerns** are the last presentation channel: the nurse who reports "the pump library doesn't have the right concentrations" or "the handoff is always chaotic at shift change" is reporting a latent condition — a pathogen incubating before it produces an active failure. These reports are the system's *prophylactic telemetry* — and they are systematically under-harvested because staff correctly perceive that reporting concerns produces more work than it prevents.

#### 9.1.2 The family as safety sensor

A presentation channel that is chronically under-recognized is the **family member**. Families observe the full workflow that clinicians see only in fragments: they notice the medication that "looks different," the nurse who "didn't come back after I told her," the doctor who "seemed rushed," the test that "was ordered but nobody told me the result." Families are the only observers who experience the care journey continuously, across every handoff and every shift change — and their reports are systematically dismissed as "anxiety" or "lack of medical understanding."

The mechanism of family-detected harm is **continuous observation**: the family member who is present for twelve hours of care sees the workflow that no single clinician sees. The countermeasure is **family engagement in safety** — structured mechanisms for families to report concerns, participate in handoffs, and serve as an additional verification layer. The evidence is observational but consistent: families who are engaged in safety processes report more concerns, and those concerns are more likely to identify real problems than clinician-only reporting.

#### 9.1.3 The autopsy and post-mortem presentation

The most definitive safety-event presentation is the **autopsy** — the post-mortem examination that reveals what actually happened versus what was believed to have happened. Autopsy rates have declined precipitously (from ~50% of deaths in the 1960s to <5% today in many hospitals), which means the diagnostic safety net that autopsies provided has largely disappeared. The mechanism of lost diagnostic safety is *the decline of the autopsy as a routine quality tool*: when autopsies were common, diagnostic errors were discovered and fed back into clinical education; now they are rare, and the diagnostic errors they would have revealed remain hidden.

The autopsy's safety function extends beyond diagnosis: it also reveals procedural complications (the retained sponge, the wrong-site surgery, the undiagnosed hemorrhage) that would otherwise be classified as "natural death." The decline of autopsy rates is therefore not just a diagnostic problem but a *measurement* problem — the system's most reliable source of ground-truth about what went wrong has been turned off.

### 9.2 The presentation-to-investigation pipeline

The clinical presentations above feed into the investigation methods of Part 002 and Part 004: trigger tools identify potential events retrospectively; voluntary reporting captures what clinicians choose to disclose; patient complaints capture what the system never knew; and external reporting (sentinel event databases, never-event registries, mandatory public reporting) captures what the law requires. The gap between these channels — the events that appear in none of them — is the domain's most important measurement problem and the subject of ongoing research (Part 004, §13.6).

#### 9.2.1 The reporting funnel and its attrition

The presentation-to-investigation pipeline can be modeled as a **funnel with severe attrition** at each stage:

1. **Harm occurs** (the event).
2. **Harm is recognized** (someone notices — often the patient or family, not the clinician).
3. **Harm is reported** (voluntary reporting, complaint, trigger tool, external mandate).
4. **Report is investigated** (RCA, FMEA, M&M, sentinel event review).
5. **Investigation produces action** (countermeasure implemented).
6. **Action is sustained** (the countermeasure becomes normal work).

The attrition at each stage is substantial and well-documented: most harm is never recognized as harm (the patient who dies of "pneumonia" that was actually a missed PE); most recognized harm is never reported (the nurse who knows about the workaround but doesn't file a report); most reports are never investigated (the event that goes into a database and never comes out); most investigations produce no action (the RCA that identifies "communication failure" and recommends "improve communication"); and most actions are not sustained (the intervention that works for six months and then reverts). The funnel is the domain's central measurement problem: **we cannot improve what we cannot see, and we cannot see most of what happens.**

#### 9.2.2 The dark figure of harm

The events that appear in *no* channel — the "dark figure" — are the most important and the least understood. They include:

- **Unrecognized harm**: the patient who dies of a complication that was never attributed to care (the "natural" death that was actually a medication error).
- **Unreported harm**: the event that was recognized but never disclosed (the nurse who knows about the wrong dose but doesn't report it because the reporting system is perceived as punitive).
- **Uninvestigated harm**: the report that was filed but never reviewed (the incident that sits in a database because the quality department is understaffed).
- **Unactioned harm**: the investigation that produced recommendations that were never implemented (the RCA that identified the problem but the organization lacked the resources or will to fix it).

The dark figure is not a measurement failure but a *system* failure — each stage of attrition is itself a safety mechanism that has failed. The reporting system is a defense; when it fails, the harm continues undetected. This is the deepest implication of the Swiss cheese model: the reporting system is not just a measurement tool but a *defense layer*, and its holes are as dangerous as the holes in any other layer.

### 9.3 Synthesis: the harm mechanism in one page

Every safety event, stripped to its mechanism, follows the same arc:

1. **A latent condition** exists in the system — a design flaw, a staffing gap, a normalization, a metric being gamed.
2. **A triggering circumstance** activates it — a complex case, a rushed shift, a new technology rollout, a sick colleague.
3. **An active failure** occurs at the sharp end — the slip, the lapse, the mistake, the violation, the workaround.
4. **A defense fails** — the checklist is skipped, the alert is overridden, the double-check is abbreviated, the monitoring loop is open.
5. **Harm materializes** — and presents clinically as the patterns of Chapter 9.
6. **The system learns or doesn't** — depending on whether the investigation reaches the latent condition or stops at the active failure.

The clinical presentations of Chapter 9 are the system's *output*; the mechanisms of Chapter 6 are the system's *process*; the organizational conditions of Part 003 and Part 004 are the system's *substrate*. Understanding any one requires the others.

Two observations frame what comes next. First, the harm mechanism is always *multi-factorial and staged* — no single intervention prevents all trajectories, which is why bundles (multiple overlapping defenses) outperform single interventions. Second, the clinical presentation is always *delayed and attenuated* — by the time harm is visible, the mechanism has already run its course; the safety system's challenge is to detect the trajectory earlier, at the stage where intervention is still possible. That is the subject of Chapter 12 (attribution), Chapter 16 (prognosis), and the synthesis of Chapter 23.

---

*End of Part 005. Cumulative domain progress: Parts 001–005 cover Chapters 0, 1, 5, 6, 7, 9–11, 13–16, 18, 20, 22 at survey or deep level. Remaining: Chapters 2–4 (history, system anatomy, workflows), 8 (design drivers), 12 (attribution), 17 (special populations), 19 (emerging — partially covered by Part 004 §13.6), 21 (interdisciplinary), 23 (synthesis).*





