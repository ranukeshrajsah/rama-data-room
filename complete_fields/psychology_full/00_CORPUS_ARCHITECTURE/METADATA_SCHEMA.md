---
domain_id: PSY-00-004
title: Metadata Schema — YAML Frontmatter Specification for the Psychology Knowledge Corpus
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-architect
keywords: [metadata, YAML frontmatter, schema, domain_id, versioning, controlled-vocabulary]
evidence_labels: [ESTABLISHED]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/00_CORPUS_ARCHITECTURE/METADATA_SCHEMA.md
document_type: document
last_reviewed: 2026-11-29
---

# Metadata Schema — YAML Frontmatter Specification

## Abstract

This document specifies the complete YAML frontmatter schema for every file in the Psychology Knowledge Corpus. The frontmatter is the machine-readable contract between content files and the corpus's tooling: it encodes identity (`domain_id`), provenance (`author_agent`, `created`, `last_updated`), versioning (`version`, `status`), discovery (`keywords`), and epistemic status (`evidence_labels`). The schema is deliberately minimal — every field must earn its place — but sufficient to support automated indexing, cross-referencing, quality auditing, and future editions. This specification covers field definitions, value formats, controlled vocabularies, assignment rules for `domain_id` across the 36 categories, keyword normalization, and versioning conventions.

## Keywords

metadata; YAML frontmatter; schema; domain_id; versioning; controlled vocabulary

## 1. Design Principles

### 1.1 Minimal but sufficient

The schema contains nine fields. Each field serves at least one of four functions:

- **Identity:** `domain_id` uniquely identifies the file.
- **Discovery:** `title`, `keywords` enable search and retrieval.
- **Provenance:** `author_agent`, `created`, `last_updated` track authorship and history.
- **Status:** `version`, `status`, `evidence_labels` communicate the file's maturity and epistemic character.

Fields that do not serve these functions (e.g., `word_count`, `reading_level`) are excluded to keep the schema stable and easy to validate.

### 1.2 Human-readable and machine-readable

The frontmatter is YAML, which is both human-readable and parseable by standard tools. Values are simple scalars or lists; no nested structures are permitted. This keeps validation trivial and prevents schema drift.

### 1.3 Forward-compatible

Unknown fields are ignored by current tooling but preserved in the file. This allows future editions to add fields (e.g., `reviewed_by`, `supersedes`) without breaking existing files.

## 2. Field Specifications

### 2.1 `domain_id`

**Format:** `PSY-<PART>-<NNN>`

**Description:** Unique identifier for the file. The `<PART>` component is the two-digit directory number (e.g., `02` for Category A, `19` for Category R). The `<NNN>` component is the three-digit chapter number (e.g., `001` for Chapter 1, `033` for Chapter 33). For files that do not correspond to a numbered chapter (e.g., the master index, corpus architecture docs), the `<NNN>` component is a three-digit sequence number within the `00` part (e.g., `PSY-00-001` for MASTER_INDEX, `PSY-00-002` for CORPUS_ARCHITECTURE).

**Examples:**
- `PSY-02-001` — Chapter 1, Introduction to Psychology (Category A, directory `02_FOUNDATIONS_AND_GENERAL`)
- `PSY-06-015` — Chapter 15, Neural Communication (Category E, directory `06_BIOLOGICAL_PSYCHOLOGY`)
- `PSY-19-050` — Chapter 50, Anxiety Disorders (Category R, directory `19_CLINICAL_PSYCHOPATHOLOGY`)
- `PSY-00-001` — MASTER_INDEX (architecture file, directory `00_CORPUS_ARCHITECTURE`)

**Rules:**
- `domain_id` is assigned at file creation and **never changes**, even if the file is moved or renamed.
- The `<PART>` component matches the leading digits of the directory name.
- The `<NNN>` component matches the chapter number for chapters; for non-chapter files, it is a sequential identifier within the part.
- `domain_id` values are unique across the entire corpus.

### 2.2 `title`

**Format:** String, title case.

**Description:** Human-readable title of the file. For chapters, this is the chapter title (e.g., "Neural Communication"). For meta-documents, it is the document title (e.g., "Corpus Architecture — Design Rationale").

**Rules:**
- Use title case (capitalize major words).
- Do not include the chapter number in the title; the number is implicit in `domain_id` and the `#` heading.
- Titles may be refined in future editions, but the `domain_id` remains stable.

### 2.3 `version`

**Format:** Semantic version string (`MAJOR.MINOR`).

**Description:** Version of the file. The initial version is `0.1` for all files in the First Edition. Minor updates (typo fixes, clarifications, minor content additions) increment the minor version (`0.1` → `0.2`). Major structural changes (rewriting sections, changing scope) increment the major version (`0.1` → `1.0`).

**Rules:**
- Version `0.x` indicates draft or pre-release status.
- Version `1.x` and above indicates published status.
- Version numbers are monotonically increasing; they never decrease.
- The corpus-level version is tracked separately in `CORPUS_VERSION.md` (to be created in a future edition).

### 2.4 `status`

**Format:** Enum: `DRAFT`, `REVIEW`, `PUBLISHED`.

**Description:** Lifecycle status of the file.

**Values:**
- `DRAFT` — File is being written or revised; not yet ready for review.
- `REVIEW` — File is under peer review; may receive feedback.
- `PUBLISHED` — File has been reviewed and approved; considered stable.

**Rules:**
- All files in the First Edition are `DRAFT`.
- Status transitions are `DRAFT` → `REVIEW` → `PUBLISHED`. A file may be returned to `DRAFT` or `REVIEW` if major revisions are needed.
- `PUBLISHED` files may still receive minor updates (version increments) without changing status.

### 2.5 `created`

**Format:** ISO 8601 date (`YYYY-MM-DD`).

**Description:** Date the file was first created.

**Rules:**
- Use the date of first write, not the date of last modification.
- Dates are in UTC.
- The `created` date never changes, even if the file is substantially rewritten.

### 2.6 `last_updated`

**Format:** ISO 8601 date (`YYYY-MM-DD`).

**Description:** Date the file was last modified.

**Rules:**
- Update this field whenever the file content changes, including typo fixes.
- Dates are in UTC.
- This field is used by tooling to identify stale files and prioritize review.

### 2.7 `author_agent`

**Format:** String, lowercase with hyphens.

**Description:** Identifier of the agent or human who authored the file.

**Examples:**
- `psych-architect` — Architecture agent
- `psych-agent-ch15` — Chapter 15 author
- `human-reviewer-01` — Human reviewer

**Rules:**
- Use a consistent naming convention: `psych-agent-<role>` for agents, `human-<role>` for humans.
- The `author_agent` field records the *primary* author; co-authors may be listed in a separate field if needed (not currently required).
- This field does not change when the file is edited by a different agent; it records original authorship.

### 2.8 `keywords`

**Format:** YAML list of strings, lowercase, hyphenated.

**Description:** Search keywords for the file. Used for indexing and retrieval.

**Rules:**
- Use lowercase, hyphenated terms (e.g., `working-memory`, not `Working Memory` or `working_memory`).
- Limit to 5–10 keywords per file.
- Keywords should be specific enough to distinguish the file from others (e.g., `cognitive-load` rather than `cognition`).
- Use a controlled vocabulary where possible (see Section 4).

**Examples:**
```yaml
keywords: [working-memory, attention, cognitive-load, executive-function, dual-task]
```

### 2.9 `evidence_labels`

**Format:** YAML list of strings from the controlled vocabulary.

**Description:** Evidence categories used in the file. See `EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md` for the full specification.

**Controlled vocabulary:**
- `ESTABLISHED` — Well-supported by peer-reviewed research, consensus, or established historical reconstruction.
- `EMERGING` — Preliminary evidence, active research area, not yet consensus.
- `HYPOTHESIS` — Active research hypothesis, limited or conflicting evidence.
- `CONTESTED` — Significant disagreement in the field, alternative interpretations exist.
- `HISTORICAL` — Historical reconstruction, past theories no longer current.

**Rules:**
- List only the labels actually used in the file.
- A file may have multiple labels (e.g., `[ESTABLISHED, CONTESTED]`).
- The `evidence_labels` field does not label individual claims; it signals which categories appear in the chapter.
- Individual claims are labeled inline using the full category names (e.g., `[ESTABLISHED]`, `[CONTESTED]`).

## 3. Complete Frontmatter Template

```yaml
---
domain_id: PSY-<PART>-<NNN>
title: <Title>
version: 0.1
status: DRAFT
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
author_agent: psych-agent-<role>
keywords: [k1, k2, k3]
evidence_labels: [ESTABLISHED]
---
```

## 4. Keyword Normalization

### 4.1 Controlled vocabulary

The corpus maintains a controlled vocabulary of keywords to ensure consistency. The vocabulary is organized by domain:

**Core concepts:** `psychology`, `behavior`, `mental-processes`, `cognition`, `emotion`, `motivation`, `personality`, `development`, `social-psychology`, `clinical-psychology`, `research-methods`, `statistics`, `psychometrics`, `assessment`, `therapy`, `intervention`, `neuroscience`, `biological-psychology`, `learning`, `memory`, `perception`, `consciousness`, `language`, `intelligence`, `creativity`, `wellbeing`, `evidence-classification`, `knowledge-graph`, `metadata`, `corpus-architecture`.

**Cognitive processes:** `attention`, `working-memory`, `long-term-memory`, `encoding`, `retrieval`, `forgetting`, `reasoning`, `decision-making`, `problem-solving`, `cognitive-bias`, `metacognition`, `executive-function`, `cognitive-load`, `information-processing`.

**Biological processes:** `neurons`, `synaptic-transmission`, `neurotransmitters`, `brain-anatomy`, `neural-networks`, `neuroplasticity`, `hormones`, `genetics`, `evolution`, `psychophysiology`, `neuroimaging`.

**Learning and conditioning:** `classical-conditioning`, `operant-conditioning`, `reinforcement`, `social-learning`, `observational-learning`, `habit-formation`, `behavior-modification`.

**Developmental concepts:** `lifespan-development`, `attachment`, `cognitive-development`, `social-development`, `moral-development`, `identity-development`, `temperament`, `parenting`.

**Personality constructs:** `personality-traits`, `big-five`, `self-concept`, `self-esteem`, `self-efficacy`, `individual-differences`, `temperament`.

**Social psychological concepts:** `social-cognition`, `attitudes`, `social-influence`, `conformity`, `obedience`, `group-dynamics`, `prejudice`, `stereotypes`, `interpersonal-attraction`, `prosocial-behavior`.

**Emotional and motivational concepts:** `emotion`, `emotion-regulation`, `motivation`, `intrinsic-motivation`, `extrinsic-motivation`, `self-determination`, `goal-setting`, `stress`, `coping`, `resilience`.

**Clinical terminology:** `psychopathology`, `mental-health`, `diagnosis`, `therapy`, `psychotherapy`, `cognitive-behavioral-therapy`, `psychodynamic-therapy`, `assessment`, `risk-assessment`, `treatment`, `recovery`.

**Psychometric concepts:** `reliability`, `validity`, `measurement-error`, `construct-validity`, `criterion-validity`, `psychometrics`, `scale-development`, `standardization`.

**Research methodology:** `experimental-design`, `correlational-research`, `longitudinal-research`, `qualitative-research`, `quantitative-research`, `sampling`, `statistical-inference`, `effect-size`, `meta-analysis`, `replication`.

**Cultural and identity concepts:** `cultural-psychology`, `cross-cultural`, `indigenous-psychology`, `identity`, `gender`, `intersectionality`, `diversity`, `acculturation`.

**Therapeutic terminology:** `therapeutic-alliance`, `cognitive-behavioral-therapy`, `exposure-therapy`, `motivational-interviewing`, `mindfulness`, `dialectical-behavior-therapy`.

### 4.2 Normalization rules

- **Case:** All keywords are lowercase.
- **Separators:** Use hyphens (`-`), not underscores or spaces.
- **Singular vs. plural:** Use singular form (e.g., `neuron`, not `neurons`).
- **Abbreviations:** Avoid unless universally recognized (e.g., `cbt` for cognitive-behavioral therapy is acceptable; `ai` for artificial intelligence is acceptable).
- **Synonyms:** Use the controlled vocabulary term, not synonyms (e.g., use `classical-conditioning`, not `pavlovian-conditioning`).

### 4.3 Adding new keywords

New keywords may be proposed when a chapter introduces a concept not covered by the existing vocabulary. Proposals are reviewed and added to the controlled vocabulary if approved. Until approval, authors may use descriptive keywords.

## 5. `domain_id` Assignment Rules

### 5.1 Chapter files

For a chapter file, `domain_id` is `PSY-<PART>-<NNN>` where:
- `<PART>` is the two-digit directory number (e.g., `02` for Category A).
- `<NNN>` is the three-digit chapter number (e.g., `001` for Chapter 1, `033` for Chapter 33).

**Examples:**
- Chapter 1 (Category A, directory `02_FOUNDATIONS_AND_GENERAL`): `PSY-02-001`
- Chapter 15 (Category E, directory `06_BIOLOGICAL_PSYCHOLOGY`): `PSY-06-015`
- Chapter 50 (Category R, directory `19_CLINICAL_PSYCHOPATHOLOGY`): `PSY-19-050`

### 5.2 Non-chapter files

For files that do not correspond to a numbered chapter (e.g., architecture docs, the master index), `domain_id` is `PSY-00-<NNN>` where `<NNN>` is a three-digit sequence number within the `00_CORPUS_ARCHITECTURE` directory.

**Examples:**
- `MASTER_INDEX.md`: `PSY-00-001`
- `CORPUS_ARCHITECTURE.md`: `PSY-00-002`
- `EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md`: `PSY-00-003`
- `METADATA_SCHEMA.md`: `PSY-00-004`
- `KNOWLEDGE_GRAPH_SPECIFICATION.md`: `PSY-00-005`

### 5.3 Category mapping

The `<PART>` component maps to the 36 categories as follows:

| Part | Category | Directory |
|------|----------|-----------|
| 02 | A (Foundations) | 02_FOUNDATIONS_AND_GENERAL |
| 03 | B (History) | 03_HISTORY_AND_SCHOOLS |
| 04 | C (Research Methods) | 04_RESEARCH_METHODS |
| 05 | D (Statistics) | 05_STATISTICS_PSYCHOMETRICS |
| 06 | E (Biological) | 06_BIOLOGICAL_PSYCHOLOGY |
| 07 | F (Sensation/Perception) | 07_SENSATION_PERCEPTION |
| 08 | G (Consciousness) | 08_CONSCIOUSNESS_SLEEP |
| 09 | H (Learning) | 09_LEARNING_BEHAVIOURAL |
| 10 | I (Cognitive) | 10_COGNITIVE_PSYCHOLOGY |
| 11 | J (Memory) | 11_MEMORY_FORGETTING |
| 12 | K (Language) | 12_LANGUAGE_THOUGHT_COMMUNICATION |
| 13 | L (Intelligence) | 13_INTELLIGENCE_CREATIVITY |
| 14 | M (Developmental) | 14_DEVELOPMENTAL_PSYCHOLOGY |
| 15 | N (Emotion/Motivation) | 15_EMOTION_MOTIVATION |
| 16 | O (Personality) | 16_PERSONALITY_INDIVIDUAL_DIFFERENCES |
| 17 | P (Social) | 17_SOCIAL_PSYCHOLOGY |
| 18 | Q (Cultural) | 18_CULTURAL_CROSS_CULTURAL |
| 19 | R (Clinical) | 19_CLINICAL_PSYCHOPATHOLOGY |
| 20 | S (Therapy) | 20_PSYCHOTHERAPY_INTERVENTIONS |
| 21 | T (Health) | 21_HEALTH_PSYCHOLOGY |
| 22 | U (Educational) | 22_EDUCATIONAL_SCHOOL |
| 23 | V (Organizational) | 23_ORGANIZATIONAL_OCCUPATIONAL |
| 24 | W (Forensic) | 24_FORENSIC_LEGAL |
| 25 | X (Sport) | 25_SPORT_EXERCISE |
| 26 | Y (Environmental) | 26_ENVIRONMENTAL_COMMUNITY |
| 27 | Z (Positive) | 27_POSITIVE_PSYCHOLOGY |
| 28 | AA (Evolutionary) | 28_EVOLUTIONARY_COMPARATIVE |
| 29 | AB (Cognitive Neuroscience) | 29_COGNITIVE_NEUROSCIENCE |
| 30 | AC (Neurodevelopmental) | 30_NEURODEVELOPMENTAL_LIFESPAN |
| 31 | AD (Human Factors) | 31_HUMAN_FACTORS_TECHNOLOGY |
| 32 | AE (Consumer/Economic) | 32_CONSUMER_ECONOMIC_DECISION |
| 33 | AF (Relationships) | 33_RELATIONSHIPS_FAMILY |
| 34 | AG (Identity/Diversity) | 34_IDENTITY_DIVERSITY |
| 35 | AH (Moral/Political) | 35_MORAL_POLITICAL_RELIGIOUS |
| 36 | AI (Assessment) | 36_ASSESSMENT_TESTING |
| 37 | AJ (Ethics) | 37_ETHICS_PROFESSIONAL_GOVERNANCE |

## 6. Versioning for Future Editions

### 6.1 File-level versioning

Each file's `version` field tracks its own revision history. When a file is updated:

- **Minor update** (typo fix, clarification, minor content addition): increment minor version (`0.1` → `0.2`).
- **Major update** (rewriting sections, changing scope, new evidence): increment major version (`0.1` → `1.0`).

The `last_updated` field is updated to the current date. The `created` field never changes.

### 6.2 Corpus-level versioning

The corpus as a whole has a version number, tracked in `CORPUS_VERSION.md` (to be created in a future edition). The corpus version follows semantic versioning:

- **Major version** (e.g., `1.0` → `2.0`): structural changes, new categories, reorganized chapters.
- **Minor version** (e.g., `1.0` → `1.1`): new chapters, significant content additions.
- **Patch version** (e.g., `1.0` → `1.0.1`): typo fixes, minor corrections.

The First Edition is corpus version `1.0.0` (when published). All files are version `0.1` during drafting.

### 6.3 Cross-referencing stability

`domain_id` values are stable across editions. If a chapter is renumbered (e.g., due to insertion of a new chapter), the `domain_id` remains unchanged. Cross-references use `domain_id` as the canonical identifier, with chapter numbers provided for human readability.

## 7. Validation Rules

### 7.1 Required fields

All nine fields (`domain_id`, `title`, `version`, `status`, `created`, `last_updated`, `author_agent`, `keywords`, `evidence_labels`) are required. Missing fields are validation errors.

### 7.2 Format validation

- `domain_id` must match the pattern `PSY-\d{2}-\d{3}`.
- `version` must match the pattern `\d+\.\d+(\.\d+)?`.
- `status` must be one of `DRAFT`, `REVIEW`, `PUBLISHED`.
- `created` and `last_updated` must be valid ISO 8601 dates.
- `keywords` must be a list of lowercase, hyphenated strings.
- `evidence_labels` must be a list of strings from the controlled vocabulary.

### 7.3 Uniqueness

`domain_id` values must be unique across the corpus. Duplicate `domain_id`s are validation errors.

### 7.4 Consistency

- The `<PART>` component of `domain_id` must match the leading digits of the directory name.
- The `<NNN>` component must match the chapter number for chapter files.
- The `title` should match the `#` heading in the file body (allowing for minor formatting differences).

## 8. Examples

### Example 1: Chapter file

```yaml
---
domain_id: PSY-06-015
title: Neural Communication
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-agent-ch15
keywords: [neurons, synaptic-transmission, neurotransmitters, neural-networks, action-potential]
evidence_labels: [ESTABLISHED]
---
```

### Example 2: Architecture file

```yaml
---
domain_id: PSY-00-004
title: Metadata Schema — YAML Frontmatter Specification
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-architect
keywords: [metadata, YAML, frontmatter, schema, domain_id, versioning, controlled-vocabulary]
evidence_labels: [ESTABLISHED]
---
```

## 9. Schema Integrity

### 9.1 Rama Schema 0 compliance

This metadata schema is designed to work within Rama Schema 0. No new fields are introduced that would require schema changes. All fields are optional additions to the existing schema's frontmatter support.

### 9.2 Future schema changes

If Rama Schema 0 is updated in the future, this metadata schema will be revised to align with the new specification. Until then, the current schema serves as the contract for the Psychology Corpus.
