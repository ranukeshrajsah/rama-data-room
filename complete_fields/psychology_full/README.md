---
title: Psychology Knowledge Corpus
corpus_id: psychology
corpus_path: complete_fields/psychology_full/README.md
document_type: index_stub
last_reviewed: 2026-11-30
target_word_count: "~1,000,000 words"
categories: "36 (A-AJ)"
chapters: "270+ generated chapters across the category directories"
knowledge_levels: "L1 (Foundational) through L5 (Research)"
evidence_system: "Five-category evidence classification (ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL)"
---
# Psychology Knowledge Corpus

Psychology Knowledge Corpus — part of the Rama platform.

## Overview

The Psychology Knowledge Corpus is a comprehensive, structured knowledge base covering the full breadth of psychology and behavioural science. It provides Rama with deep, interconnected understanding of human behaviour, mental processes, cognition, emotion, development, social interaction, clinical psychology, and applied psychology. The corpus is designed to support RAG retrieval, cross-domain synthesis, and evidence-aware explanations at multiple knowledge levels.

## Corpus Design

**Target word count:** ~1,000,000 words
**Categories:** 36 (A-AJ)
**Chapters:** 270+ generated chapters across the category directories
**Knowledge levels:** L1 (Foundational) through L5 (Research)
**Evidence system:** Five-category evidence classification (ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL)

## Structure

### 00_CORPUS_ARCHITECTURE
Meta-documentation defining the corpus structure, metadata schema, evidence classification system, knowledge graph specification, and master index.

### 02-37: Content Categories
Numbered directories corresponding to the 36 master categories (A-AJ):

- **02_FOUNDATIONS_AND_GENERAL** (A): Definition, scope, goals, levels of analysis
- **03_HISTORY_AND_SCHOOLS** (B): Philosophical foundations, schools of thought, paradigm shifts
- **04_RESEARCH_METHODS** (C): Scientific method, experimental designs, qualitative methods
- **05_STATISTICS_PSYCHOMETRICS** (D): Statistics, measurement, reliability, validity
- **06_BIOLOGICAL_PSYCHOLOGY** (E): Neurons, brain, hormones, genetics, evolution
- **07_SENSATION_PERCEPTION** (F): Sensory systems, perception, attention
- **08_CONSCIOUSNESS_SLEEP** (G): Consciousness, sleep, dreams, altered states
- **09_LEARNING_BEHAVIOURAL** (H): Conditioning, social learning, behavior modification
- **10_COGNITIVE_PSYCHOLOGY** (I): Attention, working memory, reasoning, decision-making
- **11_MEMORY_FORGETTING** (J): Memory systems, encoding, retrieval, forgetting
- **12_LANGUAGE_THOUGHT_COMMUNICATION** (K): Language acquisition, psycholinguistics, communication
- **13_INTELLIGENCE_CREATIVITY** (L): Intelligence theories, creativity, expertise
- **14_DEVELOPMENTAL_PSYCHOLOGY** (M): Lifespan development, attachment, social development
- **15_EMOTION_MOTIVATION** (N): Emotion theories, motivation, self-determination
- **16_PERSONALITY_INDIVIDUAL_DIFFERENCES** (O): Personality traits, assessment, individual differences
- **17_SOCIAL_PSYCHOLOGY** (P): Social cognition, attitudes, group dynamics, prejudice
- **18_CULTURAL_CROSS_CULTURAL** (Q): Cultural psychology, cross-cultural research, indigenous psychology
- **19_CLINICAL_PSYCHOPATHOLOGY** (R): Mental health, psychopathology, diagnostic frameworks
- **20_PSYCHOTHERAPY_INTERVENTIONS** (S): Therapy approaches, interventions, evidence-based practice
- **21_HEALTH_PSYCHOLOGY** (T): Stress, coping, health behavior, behavioral medicine
- **22_EDUCATIONAL_SCHOOL** (U): Learning in education, assessment, classroom psychology
- **23_ORGANIZATIONAL_OCCUPATIONAL** (V): Workplace psychology, leadership, organizational behavior
- **24_FORENSIC_LEGAL** (W): Eyewitness testimony, risk assessment, legal psychology
- **25_SPORT_EXERCISE** (X): Sport psychology, exercise psychology, performance
- **26_ENVIRONMENTAL_COMMUNITY** (Y): Environmental psychology, community psychology, place
- **27_POSITIVE_PSYCHOLOGY** (Z): Wellbeing, flourishing, character strengths
- **28_EVOLUTIONARY_COMPARATIVE** (AA): Evolutionary psychology, comparative psychology
- **29_COGNITIVE_NEUROSCIENCE** (AB): Brain and cognition, neuroimaging, neuropsychology
- **30_NEURODEVELOPMENTAL_LIFESPAN** (AC): Neurodevelopment, aging, lifespan clinical psychology
- **31_HUMAN_FACTORS_TECHNOLOGY** (AD): Human-computer interaction, digital psychology, AI interaction
- **32_CONSUMER_ECONOMIC_DECISION** (AE): Consumer psychology, behavioral economics, decision science
- **33_RELATIONSHIPS_FAMILY** (AF): Interpersonal psychology, family systems, attachment
- **34_IDENTITY_DIVERSITY** (AG): Gender, identity, intersectionality, diversity
- **35_MORAL_POLITICAL_RELIGIOUS** (AH): Moral psychology, political psychology, religion
- **36_ASSESSMENT_TESTING** (AI): Clinical assessment, psychological testing, measurement
- **37_ETHICS_PROFESSIONAL_GOVERNANCE** (AJ): Professional ethics, governance, practice standards

### assets
Images, diagrams, and visual assets referenced in the corpus.

### generated
Generated content, auxiliary files, and derived outputs.

## Key Features

### Multi-Level Knowledge Coverage
Every major topic includes coverage at five levels:
- **L1 — Foundational:** Definitions, basic concepts, terminology
- **L2 — Undergraduate:** Major theories, experiments, models, applications
- **L3 — Advanced:** Critical evaluation, competing explanations, methodological limitations
- **L4 — Specialist:** Advanced research, clinical frameworks, specialist applications
- **L5 — Research:** Primary literature, meta-analyses, unresolved questions, controversies

### Evidence Classification System
All substantive claims are labeled with evidence categories:
- **ESTABLISHED:** Well-supported by multiple replications and consensus
- **EMERGING:** Preliminary evidence, active research area
- **HYPOTHESIS:** Active research hypothesis with limited evidence
- **CONTESTED:** Significant disagreement in the field
- **HISTORICAL:** Historical theories or practices no longer current

### Knowledge Graph
A semantic network representing relationships between concepts, theories, claims, researchers, studies, conditions, interventions, and methods. The knowledge graph enables cross-domain retrieval, evidence-aware querying, and automated reasoning.

### Cross-Domain Collections
- Major psychological theories and models
- Major psychological phenomena
- Major experiments and research programmes
- Psychological researchers and contributors
- Clinical and mental health knowledge
- Interdisciplinary psychology collections

### Clinical Safety
Clinical content includes appropriate qualifications:
- Distinguishes symptoms, syndromes, disorders, and normal variations
- Explains diagnostic uncertainty and differential considerations
- Does not diagnose from short descriptions or isolated behavior
- Uses current diagnostic references where available
- Avoids stigmatizing descriptions

### Cultural Sensitivity
- Distinguishes group-level findings from claims about individuals
- Acknowledges WEIRD-sample limitations
- Includes cross-cultural and indigenous psychology
- Avoids treating populations as psychologically uniform

## Version

First Edition (v0.1, DRAFT)

## Schema Compliance

This corpus preserves Rama Schema 0 without modification. No new schema fields are introduced without authorization.

## Documentation

See `00_CORPUS_ARCHITECTURE/` for:
- **CORPUS_ARCHITECTURE.md** — Design rationale and structural logic
- **METADATA_SCHEMA.md** — YAML frontmatter specification
- **EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md** — Evidence classification system
- **KNOWLEDGE_GRAPH_SPECIFICATION.md** — Knowledge graph schema
- **MASTER_INDEX.md** — Complete chapter and category mapping

## Usage

This corpus is designed for RAG retrieval and knowledge synthesis. Each chapter includes:
- YAML frontmatter with metadata (domain_id, title, version, status, author_agent, keywords, evidence_labels)
- Structured content with numbered sections
- Evidence labels for substantive claims
- Cross-references to related chapters
- Knowledge-level markers (L1-L5) where appropriate

## License

Part of the Rama platform. See main project license for details.
