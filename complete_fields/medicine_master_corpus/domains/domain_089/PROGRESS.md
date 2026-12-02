---
title: "DOMAIN 089 — PROGRESS RECORD"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_089/PROGRESS.md
document_type: meta
last_reviewed: 2026-11-30
domain: "Telemedicine, Remote Monitoring and Connected Healthcare"
department: "XVIII — Medical Technology and Digital Health"
target: "~75,000 words"
status: IN PROGRESS
---
# DOMAIN 089 — PROGRESS RECORD

**Domain:** Telemedicine, Remote Monitoring and Connected Healthcare
**Department:** XVIII — Medical Technology and Digital Health
**Target:** ~75,000 words
**Status:** IN PROGRESS

## Installments

| Part | File | Chapters covered | Words (approx) | Status |
|------|------|------------------|----------------|--------|
| 001 | treatise_part001.md | Ch 0–5 (charter, definitions/modalities, legal/regulatory, clinical applications, RPM technologies) | ~5,120 | complete |
| 002 | treatise_part002.md | Ch 6–19 (condition-specific RPM, EHR integration, AI-enhanced RPM, specialty telemedicine, DTx/mHealth/connected devices, engagement, digital divide, reimbursement, quality/evidence, implementation, special populations, future, synthesis) | ~5,850 | complete |
| 003 | treatise_part003.md | Ch 2 deep dive (history: radio medicine, NASA, Alaska, policy scaffolding, COVID natural experiment) + Ch 4 deep dive (physiology of remotely monitored parameters: pre-analytics, glucose, cardiac signals, respiratory/activity/sleep, signal quality/missingness, interpretation principles) | ~6,195 | complete |
| 004 | treatise_part004.md | CG-05 technology stack deep dive (five-layer architecture, video-visit engineering, async/store-and-forward, RPM sensor→platform→protocol stack, connectivity protocols, cloud vs edge, FHIR/HL7/IEEE 11073 interoperability, alerting/notification engineering, security/privacy, device lifecycle) + CG-06 failure modes (diagnostic error/missed exam, technology failures, alert fatigue, data gaps/MNAR, digital divide as adverse event, telemedicine-specific adverse events, documentation failure, program-level failures) | ~6,850 | complete |
| 005 | treatise_part005.md | CG-11 evaluation methodology (efficacy vs effectiveness vs implementation vs economic questions, diagnostic accuracy, outcomes measurement, comparative effectiveness/counterfactual, satisfaction, cost-effectiveness, health equity, study-design typology) + CG-12 differential triage (telemedicine-appropriate/possible/inappropriate presentations, escalation criteria, specialty-specific examples, triage as clinical skill) + CG-13 clinical management (remote visit structure, RPM enrollment→monitoring→escalation→discharge, e-consults, condition-specific RPM protocols, follow-up/continuity, documentation/billing, remote-exam skill set, RPM workforce model) | ~6,800 | complete |

## Completed sections (through Part 005)
- Domain charter, scope and method (incl. evidence standards: counterfactual problem, adoption-confounded evidence base)
- Ch 1: Definitions and modality taxonomy (telemedicine vs telehealth vs connected healthcare; synchronous video/audio vs asynchronous store-and-forward/messaging; device-mediated RPM; encounter anatomy — what remote exam gains/loses)
- Ch 2: Legal/regulatory frameworks (licensure & interstate compact, reimbursement, HIPAA, DEA prescribing, malpractice, informed consent)
- Ch 3: Clinical applications (tele-primary care, specialty consults/e-consults, telepsychiatry/telepsychology, chronic disease tele-visits, triage/urgent care, encounter workflow)
- Ch 5: RPM technologies (sensor layer: wearables/patches/implantables/home devices/ambient sensing; platform layer: aggregation/alerting; interpretation layer: context/signal-to-noise/missing data; program design principles; evidence status)
- Ch 6: RPM for chronic conditions (diabetes/CGM metrics & closed-loop, hypertension/HBPM protocol, heart failure/weight+symptom monitoring; cross-cutting lessons)
- Ch 7: RPM data integration with EHR (data-flow problem, derived-metrics requirement, workflow vs chart, interoperability standards)
- Ch 8: AI-enhanced remote monitoring (signal processing, alert triage, predictive deterioration, risk profile, ambient intelligence/hospital-at-home)
- Ch 9: Specialty telemedicine (tele-ICU/eICU, telestroke drip-and-ship, teledermatology S/F, telepsychiatry, tele-education/Project ECHO)
- Ch 10: Digital therapeutics (FDA SaMD/DTx landscape) and mHealth taxonomy; connected devices beyond RPM (smart inhalers, adherence devices, ingestible sensors)
- Ch 11–12: Patient engagement (behavioral/technical/clinical dimensions; strategies; clinician engagement)
- Ch 13: Digital divide and health equity (connectivity/device/literacy/language dimensions; equity paradox; mitigations)
- Ch 14: Reimbursement models (Medicare/Medicaid/private, RPM CPT codes 99453–99458, payment design incentives)
- Ch 15: Quality, safety and outcomes evidence (strong vs weak evidence areas, evidence-quality problems, adverse events)
- Ch 16–17: Implementation science (workflow-first, champion model, phased rollout, hybrid care model) and special populations
- Ch 18: Future directions (continuous care, async growth, prediction, ecosystem, unresolved tensions)
- Ch 19: Synthesis + preliminary reference archive
- Ch 2 deep dive (Part 003): precursors (radio medicine, telephone, teletype consults), space medicine/biotelemetry, Alaska rural laboratory, 1990s–2019 policy scaffolding, COVID-19 natural experiment, historical lessons
- Ch 4 deep dive (Part 003): pre-analytics at a distance, glucose/CGM physiology, ECG/HRV/pulse oximetry, respiratory/activity/sleep/implants, signal quality & MNAR missingness, five interpretation principles
- CG-05 deep dive (Part 004): five-layer technology stack, WebRTC video-visit engineering, store-and-forward modalities, RPM connectivity protocols (BLE/cellular/Wi-Fi/NB-IoT), cloud vs edge/hybrid, FHIR/HL7/IEEE 11073/LOINC interoperability, alert tiering & acknowledgment gap, security/privacy engineering, device lifecycle management
- CG-06 deep dive (Part 004): missed-exam diagnostic error, diagnostic overshadowing, device/network/platform/human-interface failures, alert fatigue mechanism, data gaps & MNAR bias, digital divide as adverse event, telemedicine-specific adverse-event catalog, documentation failure mode, program-level failures (enrollment/discharge/staffing)
- CG-11 deep dive (Part 005): evaluation question typology, diagnostic-accuracy & triage-accuracy methodology, outcomes measurement & surrogate-endpoint problem, counterfactual/comparative-effectiveness methods, satisfaction measurement, cost-effectiveness, health-equity evaluation, study-design typology & evidence gaps
- CG-12 deep dive (Part 005): triage categories (appropriate/possible/inappropriate), escalation criteria at patient/clinician/system levels, specialty-specific triage examples, triage as clinical and system skill
- CG-13 deep dive (Part 005): remote visit structure & conduct, RPM enrollment→monitoring→escalation→discharge protocol, e-consult workflow, condition-specific RPM protocols (HF/DM/HTN/COPD), follow-up & continuity planning, documentation/billing, remote-examination skill set, RPM workforce tiers

## Remaining
- Deepening pass continues: ~39,800 words written of ~75,000 target (~35,000 more needed)
- Ch 3 (care-delivery anatomy / workflow anatomy) still needs a standalone deep-dive section (CG-03)
- Remaining blueprint chapter groups to deepen: CG-07 classification/taxonomy tables, CG-08 design drivers, CG-09 encounter presentation, CG-10 readiness assessment, CG-14 tele-prescribing/pharmacology interface, CG-15 surgical/procedural (telesurgery, perioperative remote monitoring), CG-16 prognosis/adoption trajectories, CG-17 prevention/screening programs, CG-18 special populations expansion, CG-19 research methodology, CG-20 emerging paradigms (VR, 5G, hospital-at-home), CG-21 ethics/law deep dive, CG-22 interdisciplinary connections, CG-23 synthesis + full reference archive
- Expanded case material, technology-stack detail, regulatory tables (reimbursement codes, state compact status), device comparison tables
- Full bibliography with verified citations
- Quality audit before domain completion

## Unresolved questions carried forward
- Permanent post-PHE telehealth flexibilities (Congressional extensions pending)
- FDA classification of AI-RPM components (device vs platform)
- Controlled-substance tele-prescribing rules (DEA special registration)
- Long-term outcomes evidence for hospital-at-home and ambient monitoring

## Continuity instructions for next installment
- Continue chapter numbering and CG-group deep dives; next logical work is CG-03 (care-delivery anatomy: sites of care, remote workflow anatomy, care-team topology, home as care setting, virtual clinic design) and CG-07/CG-08 (modality & service taxonomy tables; clinical need/regulatory/technology/reimbursement drivers)
- Then CG-09/CG-10 (encounter presentation issues; readiness & needs assessment methodology), CG-14 (tele-prescribing: e-prescribing, DEA flexibilities, RPM-guided medication adjustment), CG-15 (telesurgery/telerobotics, perioperative remote monitoring, wound care), CG-16 (adoption trajectories), CG-17 (remote screening programs), CG-18 expansion, CG-19/CG-20 (research methods; VR/5G/hospital-at-home/ambient documentation), CG-21 (ethics/law: licensure, prescribing, consent, privacy, malpractice, equity), CG-22 (interdisciplinary), CG-23 (synthesis + full reference archive with verified citations)
