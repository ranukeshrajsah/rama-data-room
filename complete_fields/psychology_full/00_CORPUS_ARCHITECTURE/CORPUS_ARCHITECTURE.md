---
domain_id: PSY-00-002
title: Corpus Architecture — Design Rationale for the Psychology Knowledge Corpus
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-architect
keywords: [corpus-design, information-architecture, psychology, directory-structure, documentation]
evidence_labels: [ESTABLISHED]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/00_CORPUS_ARCHITECTURE/CORPUS_ARCHITECTURE.md
document_type: document
last_reviewed: 2026-11-29
---

# Corpus Architecture — Design Rationale

## Abstract

This document explains the structural logic of the *Psychology Knowledge Corpus*. The discipline is partitioned into thirty-six core categories (A-AJ) following the master taxonomy specified in the corpus design. Each category maps to a numbered directory (02-37), creating a coherent structure that covers foundational concepts, historical development, research methods, biological foundations, cognitive processes, developmental psychology, social psychology, clinical psychology, applied psychology, and interdisciplinary connections. The architecture is designed to support RAG retrieval, enable cross-domain synthesis, and preserve Rama Schema 0 compatibility. Every category contains content at five knowledge levels (L1–L5), from foundational definitions to research-level analysis.

## Keywords

corpus design; information architecture; psychology; directory structure; documentation

## 1. Why This Structure?

### 1.1 The multi-level knowledge problem

Psychology cannot be mastered through definitions alone. A student asking "what is memory?" needs answers at multiple levels: (a) definitional — memory is the encoding, storage, and retrieval of information; (b) mechanistic — memory involves hippocampal consolidation, synaptic plasticity, and neural networks; (c) developmental — memory systems mature across the lifespan, with childhood amnesia followed by peak performance in early adulthood; (d) clinical — memory disorders include amnesia, dementia, and PTSD-related memory fragmentation; (e) applied — memory principles inform education, eyewitness testimony, and human-computer interface design. A corpus organized purely by topic would force readers to reconstruct this multi-layered answer. The 36-category structure instead makes the layers explicit, with each category containing L1–L5 coverage.

### 1.2 Interdisciplinary and cross-domain organization

Psychology is inherently interdisciplinary. Biological psychology connects to neuroscience and medicine; social psychology connects to sociology and anthropology; cognitive psychology connects to computer science and linguistics; clinical psychology connects to psychiatry and public health. The architecture includes dedicated categories for interdisciplinary connections (Section 6) and ensures that cross-domain relationships are preserved in the knowledge graph. This enables Rama to synthesize knowledge across categories rather than treating each as an isolated silo.

### 1.3 Progressive disclosure from foundations to applications

The categories are ordered so that each builds on the previous without requiring forward references for basic comprehension. A reader who stops after Category 11 (Memory) has a complete account of core cognitive processes. Categories 12–37 then supply the developmental, social, clinical, and applied content that makes those processes consequential. Clinical categories (19–20) come after foundational categories so that clinical concepts are grounded in basic psychological science.

## 2. The 36-Category Structure

| Category | Directory | Scope | Approx. word share |
|----------|-----------|-------|---------------------|
| A | 02_FOUNDATIONS_AND_GENERAL | Definition, scope, goals, levels of analysis | ~3% |
| B | 03_HISTORY_AND_SCHOOLS | Philosophical foundations, schools of thought, paradigm shifts | ~3% |
| C | 04_RESEARCH_METHODS | Scientific method, experimental designs, qualitative methods | ~4% |
| D | 05_STATISTICS_PSYCHOMETRICS | Statistics, measurement, reliability, validity | ~4% |
| E | 06_BIOLOGICAL_PSYCHOLOGY | Neurons, brain, hormones, genetics, evolution | ~4% |
| F | 07_SENSATION_PERCEPTION | Sensory systems, perception, attention | ~3% |
| G | 08_CONSCIOUSNESS_SLEEP | Consciousness, sleep, dreams, altered states | ~3% |
| H | 09_LEARNING_BEHAVIOURAL | Conditioning, social learning, behavior modification | ~3% |
| I | 10_COGNITIVE_PSYCHOLOGY | Attention, working memory, reasoning, decision-making | ~4% |
| J | 11_MEMORY_FORGETTING | Memory systems, encoding, retrieval, forgetting | ~3% |
| K | 12_LANGUAGE_THOUGHT_COMMUNICATION | Language acquisition, psycholinguistics, communication | ~3% |
| L | 13_INTELLIGENCE_CREATIVITY | Intelligence theories, creativity, expertise | ~3% |
| M | 14_DEVELOPMENTAL_PSYCHOLOGY | Lifespan development, attachment, social development | ~4% |
| N | 15_EMOTION_MOTIVATION | Emotion theories, motivation, self-determination | ~3% |
| O | 16_PERSONALITY_INDIVIDUAL_DIFFERENCES | Personality traits, assessment, individual differences | ~3% |
| P | 17_SOCIAL_PSYCHOLOGY | Social cognition, attitudes, group dynamics, prejudice | ~4% |
| Q | 18_CULTURAL_CROSS_CULTURAL | Cultural psychology, cross-cultural research, indigenous psychology | ~3% |
| R | 19_CLINICAL_PSYCHOPATHOLOGY | Mental health, psychopathology, diagnostic frameworks | ~5% |
| S | 20_PSYCHOTHERAPY_INTERVENTIONS | Therapy approaches, interventions, evidence-based practice | ~4% |
| T | 21_HEALTH_PSYCHOLOGY | Stress, coping, health behavior, behavioral medicine | ~3% |
| U | 22_EDUCATIONAL_SCHOOL | Learning in education, assessment, classroom psychology | ~3% |
| V | 23_ORGANIZATIONAL_OCCUPATIONAL | Workplace psychology, leadership, organizational behavior | ~3% |
| W | 24_FORENSIC_LEGAL | Eyewitness testimony, risk assessment, legal psychology | ~2% |
| X | 25_SPORT_EXERCISE | Sport psychology, exercise psychology, performance | ~2% |
| Y | 26_ENVIRONMENTAL_COMMUNITY | Environmental psychology, community psychology, place | ~2% |
| Z | 27_POSITIVE_PSYCHOLOGY | Wellbeing, flourishing, character strengths | ~2% |
| AA | 28_EVOLUTIONARY_COMPARATIVE | Evolutionary psychology, comparative psychology | ~2% |
| AB | 29_COGNITIVE_NEUROSCIENCE | Brain and cognition, neuroimaging, neuropsychology | ~3% |
| AC | 30_NEURODEVELOPMENTAL_LIFESPAN | Neurodevelopment, aging, lifespan clinical psychology | ~3% |
| AD | 31_HUMAN_FACTORS_TECHNOLOGY | Human-computer interaction, digital psychology, AI interaction | ~3% |
| AE | 32_CONSUMER_ECONOMIC_DECISION | Consumer psychology, behavioral economics, decision science | ~3% |
| AF | 33_RELATIONSHIPS_FAMILY | Interpersonal psychology, family systems, attachment | ~3% |
| AG | 34_IDENTITY_DIVERSITY | Gender, identity, intersectionality, diversity | ~2% |
| AH | 35_MORAL_POLITICAL_RELIGIOUS | Moral psychology, political psychology, religion | ~2% |
| AI | 36_ASSESSMENT_TESTING | Clinical assessment, psychological testing, measurement | ~3% |
| AJ | 37_ETHICS_PROFESSIONAL_GOVERNANCE | Professional ethics, governance, practice standards | ~2% |

The percentages are design targets for the ~1,000,000-word corpus budget. Clinical categories (R, S, AI) receive slightly higher weight due to their importance and complexity. Foundational categories (A-E) also receive higher weight to ensure strong grounding.

## 3. Directory Naming Convention

### 3.1 The `NN_UPPER_SNAKE` pattern

Every content directory is named `<part-number>_<CATEGORY_NAME_IN_UPPER_SNAKE>`, zero-padded to two digits. The numbering is contiguous from `02` (Category A) through `37` (Category AJ). `00_CORPUS_ARCHITECTURE/` is reserved for meta-documents and does not correspond to a numbered category.

**Why skip `01`?** The numbering anticipates a possible `01_ORIENTATION/` or `01_READ_ME/` directory for corpus-level introductory material that may be added in a future edition.

### 3.2 File naming

Within each directory, files are named `CH<NNN>_<SHORT_TITLE>.md` for chapters. The `CH` prefix ensures alphabetical sorting matches chapter order. Chapter numbers are contiguous across the entire corpus (001–XXX), not per-directory.

### 3.3 Category-to-directory mapping

The mapping between the specification's letter categories (A-AJ) and the numbered directories is:

| Letter | Category Name | Directory |
|--------|---------------|-----------|
| A | Foundations and General Psychology | 02_FOUNDATIONS_AND_GENERAL |
| B | History and Schools of Psychological Thought | 03_HISTORY_AND_SCHOOLS |
| C | Psychological Research and Scientific Methods | 04_RESEARCH_METHODS |
| D | Statistics, Psychometrics, and Measurement | 05_STATISTICS_PSYCHOMETRICS |
| E | Biological Psychology and Behavioural Neuroscience | 06_BIOLOGICAL_PSYCHOLOGY |
| F | Sensation and Perception | 07_SENSATION_PERCEPTION |
| G | Consciousness, Sleep, and Altered States | 08_CONSCIOUSNESS_SLEEP |
| H | Learning and Behavioural Psychology | 09_LEARNING_BEHAVIOURAL |
| I | Cognitive Psychology | 10_COGNITIVE_PSYCHOLOGY |
| J | Memory and Forgetting | 11_MEMORY_FORGETTING |
| K | Language, Thought, and Communication | 12_LANGUAGE_THOUGHT_COMMUNICATION |
| L | Intelligence, Creativity, and Cognitive Abilities | 13_INTELLIGENCE_CREATIVITY |
| M | Developmental Psychology | 14_DEVELOPMENTAL_PSYCHOLOGY |
| N | Emotion, Motivation, and Affect | 15_EMOTION_MOTIVATION |
| O | Personality Psychology and Individual Differences | 16_PERSONALITY_INDIVIDUAL_DIFFERENCES |
| P | Social Psychology | 17_SOCIAL_PSYCHOLOGY |
| Q | Cultural, Cross-Cultural, and Indigenous Psychology | 18_CULTURAL_CROSS_CULTURAL |
| R | Clinical Psychology and Psychopathology | 19_CLINICAL_PSYCHOPATHOLOGY |
| S | Psychotherapy, Counselling, and Psychological Interventions | 20_PSYCHOTHERAPY_INTERVENTIONS |
| T | Health Psychology and Behavioural Medicine | 21_HEALTH_PSYCHOLOGY |
| U | Educational and School Psychology | 22_EDUCATIONAL_SCHOOL |
| V | Industrial, Organizational, and Occupational Psychology | 23_ORGANIZATIONAL_OCCUPATIONAL |
| W | Forensic, Legal, and Criminal Psychology | 24_FORENSIC_LEGAL |
| X | Sport, Exercise, and Performance Psychology | 25_SPORT_EXERCISE |
| Y | Environmental and Community Psychology | 26_ENVIRONMENTAL_COMMUNITY |
| Z | Positive Psychology and Wellbeing Science | 27_POSITIVE_PSYCHOLOGY |
| AA | Evolutionary and Comparative Psychology | 28_EVOLUTIONARY_COMPARATIVE |
| AB | Cognitive Neuroscience and Neuropsychology | 29_COGNITIVE_NEUROSCIENCE |
| AC | Neurodevelopmental and Lifespan Clinical Psychology | 30_NEURODEVELOPMENTAL_LIFESPAN |
| AD | Human Factors, Technology, and Digital Psychology | 31_HUMAN_FACTORS_TECHNOLOGY |
| AE | Consumer, Economic, and Decision Psychology | 32_CONSUMER_ECONOMIC_DECISION |
| AF | Relationship, Family, and Interpersonal Psychology | 33_RELATIONSHIPS_FAMILY |
| AG | Gender, Identity, and Psychology of Diversity | 34_IDENTITY_DIVERSITY |
| AH | Moral, Political, and Religious Psychology | 35_MORAL_POLITICAL_RELIGIOUS |
| AI | Clinical Assessment and Psychological Testing | 36_ASSESSMENT_TESTING |
| AJ | Psychological Ethics, Professional Practice, and Governance | 37_ETHICS_PROFESSIONAL_GOVERNANCE |

## 4. File Conventions

### 4.1 YAML frontmatter

Every `.md` file begins with a YAML frontmatter block (see `METADATA_SCHEMA.md` for the complete specification). The minimal required fields are `domain_id`, `title`, `version`, `status`, `created`, `last_updated`, `author_agent`, `keywords`, and `evidence_labels`. The `domain_id` encodes the category and chapter (e.g., `PSY-02-001` for Chapter 1 in Category A).

### 4.2 Internal structure

Every chapter file follows this skeleton:

```
---
[frontmatter]
---

# <Chapter Title>

## Abstract
[150–250 words]

## Keywords
[one line]

## 1. <Section>
### 1.1 <Subsection>
...
```

Numbered sections (`## 1.`, `## 2.`, ...) provide stable anchors for cross-referencing. Subsections use `###` headings.

### 4.3 Length targets

Main chapters target 4,000–5,500 words. Case studies target 5,000–8,000 words. The ~1,000,000-word corpus total is the binding constraint. Each category contains approximately 3–8 chapters depending on complexity, with additional specialized chapters added during corpus expansion.

### 4.4 Evidence labeling

Every substantive claim carries an evidence label from the evidence classification system (see `EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md`). Labels appear inline as bracketed tags (e.g., `[ESTABLISHED]`, `[CONTESTED]`) or in dedicated "Evidence" subsections.

### 4.5 Knowledge levels

Every major topic includes coverage at five levels:
- **L1 — Foundational**: Definitions, basic concepts, terminology
- **L2 — Undergraduate**: Major theories, experiments, models, applications
- **L3 — Advanced**: Critical evaluation, competing explanations, methodological limitations
- **L4 — Specialist**: Advanced research, clinical frameworks, specialist applications
- **L5 — Research**: Primary literature, meta-analyses, unresolved questions, controversies

These levels are marked within chapters using `### L1`, `### L2`, etc., subsections where appropriate.

## 5. Cross-Referencing Strategy

### 5.1 Stable identifiers + semantic links

Every chapter has a `domain_id` (e.g., `PSY-06-015`) that is stable across editions. Cross-references use the format:

```
See Chapter 15 (Neural Communication; PSY-06-015) for details on synaptic transmission.
```

This gives readers both the human-readable chapter number/title and the machine-readable identifier.

### 5.2 Reference types

| Type | Format | Example |
|------|--------|---------|
| Chapter reference | `Chapter N (Title; PSY-XX-NNN)` | `Chapter 15 (Neural Communication; PSY-06-015)` |
| Internal section | `Section N.M` | `Section 3.2 of this chapter` |
| Glossary term | `Glossary: <term>` | `Glossary: working-memory` |

### 5.3 Bidirectional linking

Major cross-references are bidirectional where relevant. This is enforced during quality assurance, not automatically, because not every reference warrants a backlink.

## 6. Cross-Domain Collections

The specification calls for several cross-domain collections that connect categories rather than become isolated silos. These are distributed across the appropriate directories:

### 6.1 Major psychological theories and models
Dedicated chapters on major theories (psychoanalysis, behaviorism, cognitive theories, attachment theory, etc.) are placed in the most relevant category but include extensive cross-references to related categories.

### 6.2 Major psychological phenomena
Phenomena like attention, memory, motivation, and emotion are covered in their primary categories (e.g., memory in Category J) with cross-references to biological, clinical, and applied contexts.

### 6.3 Major experiments and research programmes
Historical experiments are covered in Category B (History) and Category C (Research Methods), with cross-references to the relevant phenomenon or theory chapters.

### 6.4 Psychological researchers and contributors
A dedicated collection of researcher profiles is distributed across relevant categories, with each researcher placed in the category most closely aligned with their primary contributions.

### 6.5 Clinical and mental health knowledge
Clinical conditions and interventions are concentrated in Categories R, S, and AI, with cross-references to biological, developmental, and social factors.

### 6.6 Interdisciplinary psychology
Connections to neuroscience, medicine, sociology, philosophy, economics, and other disciplines are made explicit through cross-references and the knowledge graph.

## 7. Quality Assurance Architecture

### 7.1 Multi-layered review

1. **Author self-review:** Authors check work against evidence-labeling rules and metadata schema.
2. **Automated consistency checking:** Tools validate frontmatter, cross-references, and evidence labels.
3. **Evidence verification:** Claims labeled `[ESTABLISHED]` must be supported by peer-reviewed research or consensus.
4. **Clinical safety review:** Clinical content is reviewed for accuracy, appropriate qualifications, and ethical boundaries.

### 7.2 Clinical accuracy rules

- Do not diagnose a person from a short description or isolated behavior.
- Do not treat a screening score as a diagnosis.
- Distinguish symptoms, syndromes, disorders, traits, and normal variations.
- Explain diagnostic uncertainty and differential considerations.
- Use current diagnostic references where available.
- Avoid stigmatizing descriptions of people with mental health conditions.

### 7.3 Replication and currency

The corpus distinguishes between historical significance and contemporary empirical validity. Historical theories are presented with their historical context and current status. Replication failures and methodological controversies are acknowledged.

## 8. Design Principles Summary

1. **Multi-level knowledge:** Every topic is presented at L1–L5 levels where applicable.
2. **Progressive disclosure:** Foundations before applications, consensus before controversy.
3. **Stable identifiers:** `domain_id` and chapter numbers are permanent.
4. **Evidence transparency:** Claims are labeled by kind of support.
5. **Cross-domain connectivity:** Relationships are preserved across categories.
6. **Clinical safety:** Mental health content includes appropriate qualifications and caveats.
7. **Cultural sensitivity:** Avoid treating populations as psychologically uniform; distinguish group-level findings from individual claims.
8. **Schema integrity:** Rama Schema 0 remains unchanged; no new fields are introduced without authorization.

## 9. The Knowledge Graph as Architectural Keystone

### 9.1 From documents to knowledge

The corpus's distinctive architectural feature is the knowledge graph (specified in `KNOWLEDGE_GRAPH_SPECIFICATION.md`). While traditional reference works are collections of documents, the knowledge graph transforms the corpus into a network of interconnected claims.

### 9.2 Graph-chapter correspondence

The knowledge graph is not a separate document; it is a formalization of relationships already implicit in the chapters. Each chapter contributes nodes and edges to the graph as it is written.

### 9.3 Implementation strategy

For the First Edition, the knowledge graph will be maintained as a structured JSON file that can be parsed by custom tooling. Each node and edge references the `domain_id` of the chapter(s) where it is discussed.

## 10. Content Authoring Guidelines

### 10.1 Writing style

All chapters are written in rigorous scientific prose. The target audience includes undergraduates, graduate students, and researchers. Technical terms are defined on first use.

**Style rules:**
- Use active voice where possible.
- Prefer concrete examples over abstract generalizations.
- Define technical terms on first use.
- Present contested topics fairly, with both sides represented.
- Use American English spelling and conventions.
- Do not add or remove comments unless asked.

### 10.2 Section structure

Within the skeleton, authors have latitude to organize content as needed. Recommended patterns:
- **Theoretical chapters:** Origin → assumptions → mechanisms → predictions → evidence → criticisms → contemporary status.
- **Mechanism chapters:** Definition → biological/cognitive basis → evidence → exceptions → applications.
- **Clinical chapters:** Definition → diagnostic features → epidemiology → mechanisms → assessment → treatment → prognosis.
- **Research chapters:** Question → method → findings → limitations → replication status → interpretation.

### 10.3 Citation practices

The corpus does not use formal bibliographic citations in the traditional sense. Claims are attributed to "the scientific literature" or to specific studies by name where helpful (e.g., "Milgram's obedience experiments"). This keeps the text readable while maintaining traceability.

## 11. Technology Stack

### 11.1 Authoring tools

- **Text editor:** Any text editor that supports Markdown.
- **Version control:** Git for tracking changes.
- **Frontmatter validation:** Custom scripts or YAML linters.
- **Link checking:** Automated tools to verify cross-references.

### 11.2 Rendering and publishing

- **Markdown:** The native format.
- **HTML:** For web publication, with cross-references as hyperlinks.
- **PDF:** For print publication.
- **JSON-LD:** For semantic web integration.

## 12. Extensibility for Later Editions

### 12.1 Adding new chapters

New chapters are assigned the next available number. The `domain_id` is assigned at creation and never changes.

### 12.2 Adding new categories

A new category would receive the next available directory number (e.g., `38_` for a hypothetical Category AK). The master index is updated to reflect the new structure.

### 12.3 Versioning

File-level `version` fields track minor updates. Corpus-level version is tracked in a `CORPUS_VERSION.md` file at the root (to be created in a future edition).

## 13. Final Acceptance Criteria

The Psychology Corpus is considered complete when it meets these conditions:

### Coverage
- All 36 categories have been represented.
- Each major category contains foundational and advanced content.
- Core theories and their major contributors are covered.
- Major psychological phenomena are explained.
- Research methods and psychometrics receive substantial coverage.
- Clinical, applied, and cultural psychology are represented.
- Interdisciplinary connections are present.

### Scientific quality
- Important claims have traceable sources.
- Research findings are not overstated.
- Historical and contemporary theories are distinguished.
- Evidence limitations are documented.
- Conflicting findings are represented.
- Cultural and sampling limitations are considered.
- Clinical content includes appropriate qualifications.

### Knowledge organization
- Concepts are consistently named.
- Duplicate and overlapping content is reviewed.
- Relationships are supported by actual content.
- Research documents are distinguishable from theoretical explanations.
- Retrieval can find related material across categories.
- Source provenance is retained wherever Schema 0 permits.

### RAG performance
- Representative questions retrieve the correct documents.
- Cross-domain questions retrieve multiple relevant areas.
- Clinical questions retrieve appropriate caveats and evidence.
- Comparisons retrieve both sides of the comparison.
- Research questions retrieve methodological context and limitations.

### Schema integrity
- Rama Schema 0 remains unchanged.
- Existing identifiers and data contracts remain compatible.
- Existing ingestion and retrieval systems remain compatible.
- No proposed taxonomy becomes a new database schema without authorization.
