---
title: "15_SAFETY_AND_TOXICOLOGY — safety_lab_industrial_practice.md"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/15_SAFETY_AND_TOXICOLOGY/safety_lab_industrial_practice.md
document_type: document
last_reviewed: 2026-11-24
---
# 15_SAFETY_AND_TOXICOLOGY — safety_lab_industrial_practice.md

- Archive ID: SAFE-ARCHIVE-03
- Domain cross-references: D036 (Industrial Chemistry), D049 (Green/Sustainable Chemistry), D071 (Reaction Engineering), D093 (Laboratory Safety and Risk Management), D094 (Chemical Regulation and Governance), D097 (Flow Chemistry)
- Version: 0.1
- Created: 2026-11-24
- Authoring agent: AA
- Status: draft
- Authoritative sources: OSHA 29 CFR 1910 Subpart Z (toxic and hazardous substances), 29 CFR 1910.1200 (HazCom), 29 CFR 1910.132–138 (PPE general requirements); NIOSH Manual of Analytical Methods and Pocket Guide; ANSI/AIHA Z10 (occupational health & safety management systems); ISO 45001; EPA RCRA (40 CFR Parts 260–279) and EPA hazardous waste rules; UNEP Basel Convention; CDC/NIH Biosafety in Microbiological and Biomedical Laboratories (BMBL); Prudent Practices in the Laboratory (National Research Council).

Scope note: this file records the PRINCIPLES and framework of exposure control and waste management. It does not provide procedure-specific handling instructions for any particular hazardous substance, does not reproduce exposure limit tables, and does not describe synthesis or use of dangerous materials. All numeric limits, concentrations, and thresholds must be taken from the primary authoritative source cited for the specific substance and jurisdiction.






## 1. Risk assessment (RA) fundamentals

Risk assessment is the structured process for identifying hazards, estimating exposure, characterizing risk, and deciding controls. Standard frameworks:

- OSHA PSM (Process Safety Management, 29 CFR 1910.119): applies to processes involving listed highly hazardous chemicals above threshold quantities (thresholds are listed in the regulation — substance-specific and legally binding; never quote from memory).
- OSHA HazCom (1910.1200): hazard communication, SDS access, labels, training.
- ISO 45001 / ANSI/AIHA Z10: occupational health & safety management system frameworks (plan-do-check-act).
- Hierarchy of controls (below).
- Job hazard analysis / task-based risk assessment: decompose work into steps, identify hazards per step, evaluate existing controls, implement and verify.
- Risk matrices: consequence × likelihood — qualitative tools only; they do not replace quantitative exposure data.
- ALARP principle (as low as reasonably practicable) — used in several jurisdictions' regulation (e.g., UK HSE COMAH regime).

## 2. Exposure limits — framework only

Exposure limits are substance-, jurisdiction-, and limit-type-specific. Key categories:

- OSHA PELs (Permissible Exposure Limits): legally enforceable US workplace limits; found in 29 CFR 1910.1000 Table Z-1/Z-2/Z-3 (air contaminants), Subpart Z substance-specific standards (e.g., lead, benzene, asbestos, formaldehyde), and substance-specific standards carry action levels and monitoring requirements.
- NIOSH RELs (Recommended Exposure Limits): non-binding US recommendations; RELs may be 8-h TWA or STEL/Ceiling. NIOSH Pocket Guide lists RELs, OSHA PELs, IDLH, and physical properties per substance.
- ACGIH TLVs: threshold limit values (TWA, STEL, ceiling) published annually by the American Conference of Governmental Industrial Hygienists; adopted as guidance or incorporated by reference in many jurisdictions — verify currency.
- EU IOELVs (Indicative Occupational Exposure Limit Values): binding-limit guidance under REACH/Chemical Agents Directive; member states set binding national limits.
- German MAK, UK EH40 WELs, Japan administrative control levels, China GBZ occupational exposure limits: national schemes with their own legal status.
- IDLH (NIOSH): immediately dangerous to life or health — escape-only reference; requires supplied-air respirator for entry.

RULE: never cite a numeric exposure limit for a specific substance from this file. Obtain the value from the current authoritative document for the applicable jurisdiction (OSHA eTools, NIOSH Pocket Guide, ECHA SCOEL/EU IOELV, national standard). Limits change; editions matter.

## 3. Hierarchy of controls

Controls are applied in order of preference — eliminate/substitute first, engineering controls second, administrative controls third, PPE last:

1. Elimination/substitution: remove the hazard or replace with a less hazardous substance/process.
2. Engineering controls: process enclosure (glove boxes), local exhaust ventilation (fume hoods, canopy hoods), general dilution ventilation, isolation/segregation of incompatible materials, closed-system transfer.
3. Administrative controls: SOPs, work scheduling, restricted access, training, signage, spill-response plans.
4. PPE: respirators (assigned protection factors defined by NIOSH/OSHA), chemical-resistant gloves (breakthrough-time data in permeation test standards, e.g., ASTM F739 / EN 374 — consult manufacturer data and standard test conditions), eye/face protection, body protection, hearing protection.

PPE principles: PPE is the LAST line of defense and must be matched to the hazard after exposure assessment; selection requires knowing breakthrough/permeation data for the specific chemical, degradation data, fit testing for respirators (OSHA 29 CFR 1910.134 requires a respiratory protection program including medical evaluation and fit testing), and training. No PPE specification belongs in this file without substance-specific data.

![Solar-type absorption spectrum (Fraunhofer lines)](assets/absorption_spectrum.png) <!-- asset:chemistry_master_corpus-absorption_spectrum.png -->

## 4. Ventilation and laboratory infrastructure principles

- Fume hoods: face velocity requirements are institution/standard-dependent (commonly ~0.4–0.6 m·s⁻¹ sash-open face velocity as a benchmark in US practice per ANSI/AIHA Z9.5 guidance; verify institutional standard). Annual certification per applicable standard.
- Glove boxes for highly toxic/air-sensitive materials: negative/positive pressure configurations per use case; pass-through antechambers.
- Local exhaust vs dilution: capture at source is preferred; dilution is a fallback for low-toxicity volatiles only.
- Gas cabinets for compressed toxic gases; cylinder restraint per fire code.
- Never defeat or disable safety devices (sash alarms, airflow monitors); report malfunctions.

## 5. Storage, segregation, and incompatibility

- Segregate incompatible chemicals (oxidizers vs organics/reductibles, acids vs bases, cyanides/sulfides vs acids — classic incompatibility classes; consult SDS Section 10 "Stability and reactivity" and institutional chemical hygiene plan for the authoritative incompatibility list per substance).
- Flammables cabinet requirements per NFPA 30 / fire code; quantities limited by code.
- Corrosives: secondary containment; acid storage cabinets vented per code.
- Compressed gases: chain/cap restraint, separate by hazard class, oxidizers separated from flammables.
- SDS Section 7 (handling and storage) is the primary authoritative source for substance-specific storage guidance.

## 6. Waste management frameworks

- US EPA RCRA (40 CFR Parts 260–279): hazardous waste determination via characteristic (ignitability, corrosivity, reactivity, toxicity — characteristic codes D001–D043) or listing (F/K/P/U lists); generator categories (VSQG/SQG/LQG) drive requirements; manifests, accumulation limits, disposal via permitted Treatment, Storage, and Disposal Facilities (TSDFs).
- Universal waste (40 CFR Part 273): batteries, pesticides, mercury-containing equipment — streamlined management.
- US EPA CWA/CAA: aqueous discharges and air emissions regulated separately; laboratory chemical waste is NOT sewer-disposable unless specifically permitted.
- EU: Waste Framework Directive; REACH SVHC (Substances of Very High Concern) candidate list; POPs Regulation (EU) 2019/1021 implements Stockholm Convention; Basel Convention controls transboundary movement of hazardous wastes.
- Stockholm Convention on Persistent Organic Pollutants: global treaty listing POPs for phase-out/restriction; Annex D screening criteria (persistence, bioaccumulation, toxicity, long-range transport potential) — see env_cycles_pollutants.md.
- NIH/CDC biosafety levels BSL-1 through BSL-4 (BMBL): containment levels for biological work — cited here as the analogous containment framework for biohazards.
- Laboratory chemical waste best practice (Prudent Practices in the Laboratory, NRC; ACS Division of Chemical Health and Safety guidance): segregation at source, labeling, satellite accumulation limits, periodic pickup, spill kits appropriate to anticipated hazards.

## 7. Emergency preparedness

- Eyewash stations and safety showers: ANSI Z358.1 performance standard; weekly activation checks per institutional EHS.
- Spill response: spill kits matched to hazard class; never attempt cleanup beyond training level.
- First aid: SDS Section 4 gives first-aid measures; institutions must have trained responders.
- Incident reporting and near-miss systems; occupational exposure surveillance where required by regulation.
- Fire: extinguisher classes (A/B/C/D/K per US classification) — use only if trained and fire is incipient.

## 8. SAFE records

### SAFE-000010 — Risk assessment framework record
- Record type: framework / methodology
- Authority: OSHA PSM 29 CFR 1910.119; OSHA HazCom 1910.1200; ISO 45001; ANSI/AIHA Z10
- Content: hazard identification, exposure estimation, risk characterization, hierarchy of controls (Sections 1–3)
- Status: established

### SAFE-000011 — Occupational exposure limit framework record
- Record type: exposure limits (framework only — no numeric values)
- Authority: OSHA PELs (29 CFR 1910 Subpart Z + Z-tables); NIOSH RELs/IDLH (Pocket Guide); ACGIH TLVs; EU IOELVs; national schemes
- Content: limit types (TWA, STEL, ceiling, IDLH), jurisdictional hierarchy, mandatory source lookup
- Status: established; values must be pulled from primary sources per substance

### SAFE-000012 — Engineering controls and PPE framework record
- Record type: control methodology
- Authority: ANSI/AIHA Z9.5 (ventilation), OSHA 1910.132–138 (PPE), 1910.134 (respiratory protection), ASTM F739/EN 374 (glove permeation testing)
- Content: fume hood principles, glove box containment, PPE selection logic, fit testing
- Status: established

### SAFE-000013 — Hazardous waste management record
- Record type: regulatory framework
- Authority: EPA RCRA 40 CFR Parts 260–279; Basel Convention; EU Waste Framework Directive & POPs Regulation 2019/1021; Stockholm Convention
- Content: waste determination (characteristic/listed), generator categories, manifests, international movement controls (Sections 6)
- Status: established

### SAFE-000014 — Laboratory safety practice record
- Record type: practice standard
- Authority: NRC Prudent Practices in the Laboratory (current edition); CDC/NIH BMBL (biological); institutional Chemical Hygiene Plans
- Content: general lab safety culture, CHP requirements under OSHA Lab Standard 29 CFR 1910.1450
- Status: established

## 9. Glossary

- ACGIH TLV: Threshold Limit Value (occupational hygiene guidance).
- BSL: biosafety level (1–4).
- CHP: Chemical Hygiene Plan (OSHA Lab Standard requirement).
- IDLH: immediately dangerous to life or health.
- IOELV: indicative occupational exposure limit value (EU).
- PEL: permissible exposure limit (OSHA, legally enforceable).
- PSM: process safety management.
- REL: recommended exposure limit (NIOSH).
- RCRA: Resource Conservation and Recovery Act (US hazardous waste).
- SDS: safety data sheet.
- STEL: short-term exposure limit.
- TWA: time-weighted average.
- WEL: workplace exposure limit (UK HSE).

## 10. Bibliography

- OSHA 29 CFR 1910 Subparts Z, 1910.1200, 1910.132–138, 1910.1450 (eCFR).
- NIOSH Pocket Guide to Chemical Hazards (current edition, CDC/NIOSH).
- ANSI/AIHA Z9.5, ANSI/AIHA Z10, ANSI Z358.1.
- ISO 45001:2018.
- EPA RCRA regulations 40 CFR Parts 260–279; EPA universal waste 40 CFR Part 273.
- NRC, Prudent Practices in the Laboratory (current edition, National Academies Press).
- CDC/NIH, Biosafety in Microbiological and Biomedical Laboratories (BMBL), current edition.
- UNEP, Stockholm Convention on Persistent Organic Pollutants; Basel Convention on Transboundary Movements of Hazardous Wastes.
