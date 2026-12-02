---
title: "15_SAFETY_AND_TOXICOLOGY — safety_hazard_classification.md"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/15_SAFETY_AND_TOXICOLOGY/safety_hazard_classification.md
document_type: document
last_reviewed: 2026-11-24
---
# 15_SAFETY_AND_TOXICOLOGY — safety_hazard_classification.md

- Archive ID: SAFE-ARCHIVE-01
- Domain cross-references: D085 (Molecular Toxicology), D093 (Laboratory Safety and Risk Management), D094 (Chemical Regulation and Governance), D049 (Green Chemistry)
- Version: 0.1
- Created: 2026-11-24
- Authoring agent: AA
- Status: draft
- Authoritative sources: GHS (UN ST/SG/AC.10, "Globally Harmonized System of Classification and Labelling of Chemicals", current revision — UN Transport documents; see also UNECE GHS sub-committee); OSHA Hazard Communication Standard 29 CFR 1910.1200; NIOSH Pocket Guide to Chemical Hazards; EPA RCRA; EU CLP Regulation (EC) 1272/2008; WHO IPCS hazard characterization.

Scope note: this file describes classification systems and hazard categories only. It intentionally contains no synthesis, handling, preparation, or misuse instructions for hazardous substances, and it does not reproduce substance-specific classification tables — consult the authoritative source (GHS, vendor SDS, national inventory) for any specific substance.


## 1. GHS hazard classes and categories

The GHS organizes hazards into physical, health, and environmental hazard classes. Physical hazard classes (corresponding to the UN Manual of Tests and Criteria "Orange Book" criteria) include: explosives (Division 1.1–1.6), flammable gases (Cat. 1–2), flammable aerosols (Cat. 1–2), oxidizing gases/liquids/solids, gases under pressure, flammable liquids (Cat. 1–4), flammable solids, self-reactive substances, pyrophorics, self-heating, water-reactive substances, oxidizing substances, corrosive to metals, and explosives desensitized. Health hazard classes include acute toxicity (oral/dermal/inhalation), skin corrosion/irritation (Cat. 1A/1B/1C/2), serious eye damage/eye irritation (Cat. 1/2), respiratory or skin sensitization, germ cell mutagenicity (Cat. 1A/1B/2), carcinogenicity (Cat. 1A/1B/2), reproductive toxicity (Cat. 1A/1B/1C/2), specific target organ toxicity — single and repeated exposure (Cat. 1–3), and aspiration hazard (Cat. 1–2).

GHS categories are severity-ordered: Category 1 is generally the most severe, with Category 1A/1B/1C subdivisions for sub-acute distinctions (e.g., corrosivity). Exact cut-off values for acute toxicity categories (LD50/LC50-based) are defined in the GHS text and are not reproduced here in full; see GHS Part 3.

## 2. Hazard statements (H-statements)

H-statements are standardized phrases assigned per hazard class/category under GHS (UN) and CLP (EU). Examples of the phrase *families* (illustrative — the complete list and exact wording are in the GHS/CLP source documents):

- H200-series: physical hazards (e.g., "explosive; mass explosion hazard" — illustrative family).
- H300-series: health hazards (e.g., "fatal if swallowed" family — illustrative family).
- H400-series: environmental hazards ("very toxic to aquatic life" family).

Rule: exact H-codes and their wording MUST be taken from the current GHS/CLP text or a compliant SDS; do not paraphrase or transcribe codes from memory. Some jurisdictions apply supplemental hazard statements (EUH-codes under CLP).

## 3. Precautionary statements (P-statements)

GHS precautionary statements fall into five families: prevention (e.g., "keep away from heat" family), response (first-aid-style guidance in general terms, e.g., "if swallowed: call a poison center" family), storage, disposal, and general instructions (read label/instructions before use). As with H-statements, use only statements copied verbatim from an authoritative source for a classified substance.

## 4. Signal words and pictograms

- Signal words: "Danger" (severe hazards) vs "Warning" (less severe). Assigned per the most severe classified hazard.
- Pictograms: GHS pictogram set (GHS01 exploding bomb; GHS02 flame; GHS03 flame over circle; GHS04 gas cylinder; GHS05 corrosion; GHS06 skull and crossbones; GHS07 exclamation mark; GHS08 health hazard; GHS09 environment — environment pictogram is optional/reduced under some jurisdictions). CLP/GHS pictograms are standardized images; do not redraw from memory for compliance purposes.

## 5. Jurisdictional layering

GHS is harmonized but not a law by itself. Binding implementations include: EU CLP (EC) 1272/2008 (legal classification for substances and mixtures on the EU market), OSHA HazCom 29 CFR 1910.1200 (US workplace, GHS-aligned since 2012 with later revisions), Transport regulations (ADR/RID/IMDG/IATA — separate transport classification for dangerous goods), and national schemes (e.g., TSCA inventory in the US; REACH in the EU — see safety_regulatory_sds.md). Classification duties, mixture rules (e.g., CLP additivity/summation rules for specific target organ toxicity and acute toxicity), and labelling geometry differ by jurisdiction; classification must always be performed under the applicable legal text, not from this file.

## 6. Classification workflow (principles)

1. Identify hazard data for the substance/mixture (test data, read-across, literature, or (Q)SAR predictions per authoritative guidance).
2. Apply the classification criteria in the applicable regulation (GHS Part 3 for substance; mixture rules per CLP/GHS Chapters for mixtures).
3. Assign hazard class(es) and category(ies); derive H- and P-statements from the current source list.
4. Label and SDS per the applicable regulation; document rationale.
5. Re-evaluate on new data or formulation change.

This workflow is descriptive; performing classification for a real substance requires the primary regulatory text and usually qualified expertise.

## 7. SAFE records

### SAFE-000001 — GHS classification framework record
- Record type: regulatory framework / classification system
- Authority: UN ST/SG/AC.10 (GHS)
- Content: physical/health/environmental hazard classes; H-statements; P-statements; signal words; pictograms (Sections 1–5 above)
- Status: established; verify against current GHS revision

### SAFE-000002 — EU CLP classification framework record
- Record type: regulatory framework
- Authority: EU Regulation (EC) No 1272/2008 (CLP), as amended
- Content: legally binding classification and labelling for substances/mixtures placed on the EU/EEA market; harmonized classification list; mixture rules; EUH supplemental statements
- Status: established; amendments occur — check consolidated text

### SAFE-000003 — US OSHA HazCom framework record
- Record type: regulatory framework
- Authority: 29 CFR 1910.1200 (OSHA Hazard Communication Standard)
- Content: GHS-aligned workplace hazard communication; SDS, labels, training
- Status: established

### SAFE-000004 — Transport classification framework record
- Record type: regulatory framework
- Authority: ADR, RID, IMDG Code, IATA DGR (UN Model Regulations)
- Content: separate classification for dangerous goods transport; UN numbers; packing groups
- Status: established; periodic amendments

## 8. Glossary

- GHS: Globally Harmonized System of Classification and Labelling of Chemicals.
- CLP: Classification, Labelling and Packaging Regulation (EU).
- SDS: Safety Data Sheet (see safety_regulatory_sds.md).
- HazCom: US OSHA Hazard Communication Standard.
- UN number: four-digit identifier for substances/articles in transport.
- (Q)SAR: quantitative structure–activity relationship.
- Signal word: "Danger"/"Warning" indicating severity on a label.

## 9. Bibliography

- UN ST/SG/AC.10, Globally Harmonized System of Classification and Labelling of Chemicals, current revision (UNECE, Geneva). https://unece.org/transport/dangerous-goods/guidelines-gli
- Regulation (EC) No 1272/2008 (CLP), consolidated text (EUR-Lex).
- 29 CFR 1910.1200, OSHA Hazard Communication Standard (eCFR).
- UN Recommendations on the Transport of Dangerous Goods — Model Regulations (Orange Book).
- ADR/RID/IMDG Code/IATA DGR current editions.
