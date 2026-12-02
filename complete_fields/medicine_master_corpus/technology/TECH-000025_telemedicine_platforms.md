---
title: "TECH-000025 — Telemedicine and Telehealth Platforms"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000025_telemedicine_platforms.md
document_type: reference
last_reviewed: 2026-11-30
synchronous_real_time_telemedicine: "live video/audio visits replicating the clinic encounter. Platforms include commercial solutions (Doxy.me, Zoom for Healthcare, Teladoc, Amwell), EHR-integrated modules (Epic Telehealth, Cerner/Oracle Health), and health-system-built platforms. Technical requirements: sufficient bandwidth (≥1 Mbps up/down for acceptable video), HIPAA-compliant encryption, and backup audio-only pathways for connectivity failure."
asynchronous_store_and_forward: "clinicians review images, messages, or recorded data on their own schedule — dermatology (photo-based lesion evaluation), radiology (teleradiology — established since the 1960s for remote reads), pathology (whole-slide imaging), and chronic disease management. Lower bandwidth requirements; effective for non-urgent conditions."
remote_patient_monitoring_rpm: "devices transmit physiologic data (blood pressure, glucose, weight, SpO₂, ECG) to care teams — CPT codes 99453–99458 reimburse RPM; programs reduce heart failure readmissions and improve hypertension control."
e_consults: "primary care providers query specialists asynchronously for guidance without formal referral — reduces unnecessary referrals and wait times."
tele_icu_and_tele_stroke: "centralized intensivists monitor ICU patients across multiple hospitals via continuous video/physiologic data — extends specialist expertise to underserved hospitals."
---
# TECH-000025 — Telemedicine and Telehealth Platforms

- **Archive:** technology
- **Category:** digital health — remote care delivery
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000008 (telemedicine overview), TECH-000024 (interoperability), GUIDE-000019 (HIV DHHS guidelines)

## Overview

TECH-000008 surveys telemedicine as a clinical modality; this record examines the platform technology and delivery models: synchronous video visits, asynchronous store-and-forward, remote patient monitoring (RPM), e-consults, and AI-enabled triage. The COVID-19 pandemic catalyzed massive adoption — telehealth visits surged from ~1% to ~40% of outpatient encounters at peak — and the infrastructure, regulatory frameworks, and reimbursement models have since partially retreated but stabilized at elevated levels.

## Delivery modalities

**Synchronous (real-time) telemedicine:** live video/audio visits replicating the clinic encounter. Platforms include commercial solutions (Doxy.me, Zoom for Healthcare, Teladoc, Amwell), EHR-integrated modules (Epic Telehealth, Cerner/Oracle Health), and health-system-built platforms. Technical requirements: sufficient bandwidth (≥1 Mbps up/down for acceptable video), HIPAA-compliant encryption, and backup audio-only pathways for connectivity failure.

**Asynchronous (store-and-forward):** clinicians review images, messages, or recorded data on their own schedule — dermatology (photo-based lesion evaluation), radiology (teleradiology — established since the 1960s for remote reads), pathology (whole-slide imaging), and chronic disease management. Lower bandwidth requirements; effective for non-urgent conditions.

**Remote patient monitoring (RPM):** devices transmit physiologic data (blood pressure, glucose, weight, SpO₂, ECG) to care teams — CPT codes 99453–99458 reimburse RPM; programs reduce heart failure readmissions and improve hypertension control.

**E-consults:** primary care providers query specialists asynchronously for guidance without formal referral — reduces unnecessary referrals and wait times.

**Tele-ICU and tele-stroke:** centralized intensivists monitor ICU patients across multiple hospitals via continuous video/physiologic data — extends specialist expertise to underserved hospitals.

## Platform architecture

Modern telemedicine platforms integrate several layers:

- **Video infrastructure:** WebRTC (real-time browser-based communication) or proprietary protocols with adaptive bitrate; virtual backgrounds, screen sharing for reviewing results, and multi-party support for interpreters or family members.
- **EHR integration:** bidirectional data flow — scheduling, encounter documentation, e-prescribing, and results return through FHIR/HL7 interfaces (TECH-000024).
- **Peripheral devices:** digital stethoscopes, otoscopes, dermascopes, and handheld ultrasound connected to tablets enable remote physical examination — a key limitation of video-only visits.
- **AI triage:** symptom checkers and chatbots route patients to appropriate care levels; FDA-cleared AI triage tools assist with urgency classification.
- **Remote monitoring integration:** RPM devices feed data into the same platform for longitudinal review.

## Clinical applications and evidence

**Established applications:** follow-up visits (chronic disease, medication management), mental/behavioral health (highest telehealth utilization — therapy and psychiatry are ideal for video), dermatology (store-and-forward), urgent care (low-acuity complaints), rural specialty access (tele-ophthalmology, tele-dermatology), and post-operative monitoring.

**Limitations:** the physical exam is restricted — palpation, percussion, auscultation (without peripherals), and precise maneuvers are limited. Diagnostic accuracy for conditions requiring hands-on assessment is reduced. Broadband access disparities limit reach for elderly, low-income, and rural populations.

**Evidence:** telehealth for chronic disease management, mental health, and post-discharge follow-up shows outcomes comparable to in-person care for many conditions. Evidence for acute diagnosis and first-contact telemedicine is weaker — most studies are observational or underpowered.

## Regulatory and reimbursement

US policy evolved rapidly: COVID-19 waivers expanded Medicare/Medicaid telehealth coverage and relaxed prescribing rules (Ryan Haight Act exceptions for controlled substances). Post-pandemic, coverage varies by state, payer, and modality — audio-only visits, RPM, and store-and-forward have different reimbursement rules. Interstate licensing compacts (Interstate Medical Licensure Compact) facilitate cross-state practice. DEA prescribing flexibilities for controlled substances via telehealth remain contested.

Internationally, telemedicine regulations vary widely — the EU's cross-border healthcare directive, GDPR consent requirements, and national medical council rules govern practice.

## Hybrid care models

The dominant model emerging is **hybrid care**: telehealth for appropriate visits, in-person for those requiring examination or procedures. Health systems use telehealth as a triage layer (virtual-first primary care), reducing unnecessary ED visits and improving access. Store-and-forward plus RPM creates continuous-care models for chronic disease that extend beyond episodic visits.

## Technology infrastructure and connectivity

Telemedicine platforms depend on robust connectivity infrastructure: broadband access (fiber, cable, LTE/5G), redundant connectivity for rural areas, and low-bandwidth optimization for resource-limited settings. Health systems deploy telehealth kiosks in pharmacies, schools, and community centers to extend reach. The "digital divide" remains a critical barrier — elderly, low-income, and rural populations have lower broadband adoption and device access. Platform security requires HIPAA-compliant encryption (TLS 1.2+, AES-256), business associate agreements with vendors, audit logging, and penetration testing. Telehealth-specific malpractice considerations — standard of care applies regardless of modality, but examination limitations and documentation requirements differ from in-person encounters.

## Sources

AMA telehealth policy; ATA (American Telemedicine Association) practice guidelines; CMS telehealth coverage rules; NEJM Catalyst telemedicine analyses; Khozin S et al., "The digital health revolution" (NEJM); CDC telehealth best practices.
