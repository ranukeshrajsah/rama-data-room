---
domain_id: PSY-00-005
title: Knowledge Graph Specification — Schema and Relationship Types
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-architect
keywords: [knowledge-graph, schema, relationships, nodes, edges, semantic-structure]
evidence_labels: [ESTABLISHED]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/00_CORPUS_ARCHITECTURE/KNOWLEDGE_GRAPH_SPECIFICATION.md
document_type: document
last_reviewed: 2026-11-29
---

# Knowledge Graph Specification

## Abstract

This document specifies the knowledge graph schema for the Psychology Knowledge Corpus. The knowledge graph transforms the corpus from a collection of documents into a network of interconnected claims, concepts, theories, researchers, and evidence. This enables RAG retrieval to find related material across categories, supports cross-domain synthesis, and provides a machine-readable backbone for automated reasoning. The specification defines node types, edge types, provenance requirements, and implementation strategy for the First Edition.

## Keywords

knowledge graph; schema; relationships; nodes; edges; semantic structure

## 1. Design Principles

### 1.1 Graph as semantic layer

The knowledge graph is not a separate document; it is a formalization of relationships already implicit in the chapters. Each chapter contributes nodes and edges to the graph as it is written. The graph provides a semantic layer on top of the textual content.

### 1.2 Provenance grounding

Every node and edge in the graph references the `domain_id` of the chapter(s) where it is discussed. This ensures the graph remains grounded in the corpus's textual content and enables tracing claims back to their source.

### 1.3 Evidence-aware

The graph incorporates evidence labels from the evidence classification system. Claims have an `evidence_category` property, enabling evidence-aware querying and filtering.

### 1.4 Schema 0 compliance

The knowledge graph is implemented using Rama Schema 0's existing relationship mechanisms. No new database schema fields are introduced without authorization.

## 2. Node Types

### 2.1 Concept

**Description:** A psychological concept, phenomenon, or construct.

**Properties:**
- `id`: Unique identifier (e.g., `concept:working-memory`)
- `name`: Human-readable name (e.g., "Working Memory")
- `definition`: Brief definition
- `category`: One of the 36 corpus categories
- `evidence_category`: Evidence label for the concept's validity (optional)
- `source_chapter`: `domain_id` of chapter(s) where the concept is defined

**Examples:**
- Working memory
- Classical conditioning
- Attachment
- Cognitive bias
- Personality trait

### 2.2 Theory

**Description:** A psychological theory, model, or framework.

**Properties:**
- `id`: Unique identifier (e.g., `theory:attachment-theory`)
- `name`: Human-readable name (e.g., "Attachment Theory")
- `originator`: Primary researcher(s) who developed the theory
- `year`: Year of origin (approximate)
- `category`: One of the 36 corpus categories
- `evidence_category`: Evidence label for the theory's current status
- `source_chapter`: `domain_id` of chapter(s) where the theory is discussed

**Examples:**
- Attachment theory
- Cognitive behavioral theory
- Social learning theory
- Big Five personality model
- Self-determination theory

### 2.3 Claim

**Description:** A specific factual or theoretical claim made in the corpus.

**Properties:**
- `id`: Unique identifier (e.g., `claim:wm-capacity-limit`)
- `statement`: The claim statement
- `evidence_category`: One of the five evidence categories
- `source_chapter`: `domain_id` of chapter where the claim is made
- `context`: Section or context within the chapter (optional)

**Examples:**
- "Working memory capacity is limited to approximately 7±2 items."
- "Exposure therapy reduces fear responses."
- "Attachment styles influence adult relationship patterns."

### 2.4 Researcher

**Description:** A psychologist, researcher, or theorist.

**Properties:**
- `id`: Unique identifier (e.g., `researcher:bowlby`)
- `name`: Full name (e.g., "John Bowlby")
- `birth_year`: Year of birth (optional)
- `death_year`: Year of death (optional)
- `primary_contribution`: Main area of contribution
- `source_chapter`: `domain_id` of chapter(s) where the researcher is discussed

**Examples:**
- Sigmund Freud
- B.F. Skinner
- Jean Piaget
- John Bowlby
- Aaron Beck

### 2.5 Study

**Description:** A specific research study, experiment, or research program.

**Properties:**
- `id`: Unique identifier (e.g., `study:milgram-obedience`)
- `name`: Study name or description (e.g., "Milgram obedience experiments")
- `researcher`: Primary researcher(s)
- `year`: Year of study
- `method`: Brief method description
- `finding`: Primary finding
- `replication_status`: Well-replicated, unreplicated, failed replications
- `evidence_category`: Evidence label for the study's findings
- `source_chapter`: `domain_id` of chapter where the study is discussed

**Examples:**
- Milgram obedience experiments
- Asch conformity experiments
- Stanford Prison Experiment
- Loftus misinformation effect studies
- Harlow attachment studies

### 2.6 Condition

**Description:** A clinical condition, disorder, or diagnostic category.

**Properties:**
- `id`: Unique identifier (e.g., `condition:generalized-anxiety-disorder`)
- `name`: Condition name (e.g., "Generalized Anxiety Disorder")
- `classification_system`: DSM, ICD, or other (optional)
- `evidence_category`: Evidence label for the condition's validity as a construct
- `source_chapter`: `domain_id` of chapter where the condition is discussed

**Examples:**
- Generalized anxiety disorder
- Major depressive disorder
- Schizophrenia
- PTSD
- ADHD

### 2.7 Intervention

**Description:** A therapeutic intervention, treatment, or technique.

**Properties:**
- `id`: Unique identifier (e.g., `intervention:exposure-therapy`)
- `name`: Intervention name (e.g., "Exposure Therapy")
- `type`: Therapy type (e.g., CBT, psychodynamic, behavioral)
- `evidence_category`: Evidence label for efficacy
- `source_chapter`: `domain_id` of chapter where the intervention is discussed

**Examples:**
- Cognitive behavioral therapy
- Exposure therapy
- Psychodynamic therapy
- Mindfulness-based interventions
- Motivational interviewing

### 2.8 Method

**Description:** A research method, assessment technique, or measurement tool.

**Properties:**
- `id`: Unique identifier (e.g., `method:randomized-controlled-trial`)
- `name`: Method name (e.g., "Randomized Controlled Trial")
- `category`: Research method category
- `source_chapter`: `domain_id` of chapter where the method is discussed

**Examples:**
- Randomized controlled trial
- Longitudinal study
- Factor analysis
- Psychometric validation
- Neuroimaging

### 2.9 Category

**Description:** One of the 36 corpus categories (A-AJ).

**Properties:**
- `id`: Unique identifier (e.g., `category:biological-psychology`)
- `name`: Category name (e.g., "Biological Psychology")
- `directory`: Directory name (e.g., "06_BIOLOGICAL_PSYCHOLOGY")
- `letter`: Letter identifier (e.g., "E")

## 3. Edge Types

### 3.1 is_a

**Description:** Taxonomic relationship (type-of).

**Direction:** Subtype → Supertype

**Examples:**
- Classical conditioning → Learning
- Anxiety disorder → Mental disorder
- CBT → Psychotherapy

### 3.2 is_part_of

**Description:** Part-whole relationship.

**Direction:** Part → Whole

**Examples:**
- Hippocampus → Brain
- Working memory → Cognitive system
- Assessment → Clinical practice

### 3.3 is_associated_with

**Description:** General association without specifying causal direction.

**Direction:** Bidirectional

**Examples:**
- Stress ↔ Depression
- Sleep ↔ Memory consolidation
- Personality ↔ Work performance

### 3.4 influences

**Description:** Causal or presumed causal influence.

**Direction:** Cause → Effect

**Examples:**
- Childhood trauma → Adult psychopathology
- Sleep deprivation → Cognitive impairment
- Parenting style → Child development

### 3.5 may_contribute_to

**Description:** Possible contribution, weaker than `influences`.

**Direction:** Contributing factor → Outcome

**Examples:**
- Genetic factors → Schizophrenia risk
- Cultural context → Emotion expression
- Neurotransmitter imbalance → Mood disorders

### 3.6 is_measured_by

**Description:** Measurement relationship.

**Direction:** Construct → Measure

**Examples:**
- Intelligence → IQ test
- Depression → PHQ-9
- Personality → Big Five inventory

### 3.7 is_explained_by

**Description:** Explanatory relationship.

**Direction:** Phenomenon → Theory

**Examples:**
- Conformity → Social identity theory
- Attachment patterns → Attachment theory
- Cognitive biases → Dual-process theory

### 3.8 is_contrasted_with

**Description:** Comparison or contrast relationship.

**Direction:** Bidirectional

**Examples:**
- Classical conditioning ↔ Operant conditioning
- Piaget ↔ Vygotsky
- CBT ↔ Psychodynamic therapy

### 3.9 is_supported_by

**Description:** Evidential support.

**Direction:** Claim → Evidence

**Examples:**
- Working memory limit claim → Digit span studies
- Exposure therapy efficacy claim → Meta-analyses
- Attachment theory claim → Longitudinal studies

### 3.10 is_challenged_by

**Description:** Evidential challenge or contradiction.

**Direction:** Claim → Contradictory evidence

**Examples:**
- Strong situationism claim → Personality stability research
- Ego depletion claim → Replication failures
- Repressed memory claim → False memory research

### 3.11 was_developed_by

**Description:** Theory or concept development.

**Direction:** Theory/Concept → Researcher

**Examples:**
- Attachment theory → John Bowlby
- Operant conditioning → B.F. Skinner
- Cognitive behavioral therapy → Aaron Beck

### 3.12 was_studied_by

**Description:** Research investigation.

**Direction:** Phenomenon → Researcher/Study

**Examples:**
- Obedience → Stanley Milgram
- Conformity → Solomon Asch
- Memory → Elizabeth Loftus

### 3.13 is_applied_in

**Description:** Application relationship.

**Direction:** Theory/Concept → Domain

**Examples:**
- Learning principles → Education
- Social psychology → Organizational behavior
- Neuroscience → Clinical assessment

### 3.14 is_risk_factor_for

**Description:** Risk relationship.

**Direction:** Factor → Condition

**Examples:**
- Childhood trauma → Depression
- Genetic predisposition → Schizophrenia
- Chronic stress → Cardiovascular disease

### 3.15 is_protective_factor_for

**Description:** Protective relationship.

**Direction:** Factor → Condition

**Examples:**
- Social support → Depression recovery
- Resilience → PTSD prevention
- Physical activity → Cognitive decline

### 3.16 shares_mechanisms_with

**Description:** Shared underlying mechanisms.

**Direction:** Bidirectional

**Examples:**
- Anxiety ↔ Depression (shared neural circuits)
- Addiction ↔ Impulse control (shared reward pathways)
- Memory ↔ Attention (shared cognitive resources)

### 3.17 is_distinguished_from

**Description:** Distinction relationship (stronger than contrast).

**Direction:** Bidirectional

**Examples:**
- Symptom ↔ Syndrome
- Screening ↔ Diagnosis
- Correlation ↔ Causation

## 4. Provenance Requirements

### 4.1 Source chapter reference

Every node and edge must include a `source_chapter` property that references the `domain_id` of the chapter where the relationship is discussed. This enables tracing graph content back to textual sources.

### 4.2 Multiple sources

A node or edge may have multiple source chapters if it is discussed in multiple places. In this case, `source_chapter` is a list of `domain_id`s.

### 4.3 Temporal provenance

For historical content, nodes may include `historical_period` or `time_period` properties to indicate when the concept or theory was current.

## 5. Implementation Strategy

### 5.1 JSON file format

For the First Edition, the knowledge graph is maintained as a structured JSON file with the following structure:

```json
{
  "nodes": [
    {
      "id": "concept:working-memory",
      "type": "Concept",
      "name": "Working Memory",
      "definition": "A cognitive system that temporarily holds and manipulates information.",
      "category": "cognitive-psychology",
      "source_chapter": "PSY-10-015"
    }
  ],
  "edges": [
    {
      "id": "edge:wm-limit-digit-span",
      "type": "is_supported_by",
      "source": "claim:wm-capacity-limit",
      "target": "study:digit-span",
      "source_chapter": "PSY-10-015"
    }
  ]
}
```

### 5.2 Incremental construction

The graph is constructed incrementally as chapters are written. Each chapter contributes:
- Nodes for concepts, theories, claims, researchers, and studies discussed in the chapter.
- Edges for relationships described in the chapter.

### 5.3 Automated validation

Tools periodically validate the graph against the chapter files:
- All `source_chapter` references correspond to existing `domain_id`s.
- Node IDs are unique.
- Edge `source` and `target` references correspond to existing node IDs.
- Evidence categories match the controlled vocabulary.

### 5.4 Cross-reference consistency

The graph enables automated consistency checking:
- If Chapter A references Chapter B, Chapter B should reference back to Chapter A where relevant.
- If a claim is labeled `[ESTABLISHED]` in one chapter but `[CONTESTED]` in another, this is flagged for review.

## 6. Query Examples

### 6.1 Concept retrieval

**Query:** What is working memory?

**Graph operation:** Find node `concept:working-memory`, retrieve definition and related nodes.

**Expected result:** Definition, related concepts (attention, executive function), theories (working memory model), evidence category.

### 6.2 Theory comparison

**Query:** Compare classical and operant conditioning.

**Graph operation:** Find nodes for both theories, retrieve `is_contrasted_with` edge, retrieve associated claims and evidence.

**Expected result:** Side-by-side comparison of mechanisms, evidence status, applications.

### 6.3 Cross-domain synthesis

**Query:** How does sleep affect memory?

**Graph operation:** Find nodes for sleep and memory, retrieve `is_associated_with` or `influences` edges, traverse to related categories (biological, cognitive, clinical).

**Expected result:** Multi-domain explanation including biological mechanisms, cognitive processes, and clinical implications.

### 6.4 Evidence-aware retrieval

**Query:** What are the well-established findings about anxiety?

**Graph operation:** Find nodes related to anxiety with `evidence_category: ESTABLISHED`.

**Expected result:** List of established claims about anxiety, excluding contested or hypothetical claims.

### 6.5 Researcher contribution

**Query:** What did John Bowlby contribute to psychology?

**Graph operation:** Find node `researcher:bowlby`, retrieve `was_developed_by` edges to theories, retrieve `was_studied_by` edges to phenomena.

**Expected result:** List of Bowlby's theories (attachment theory), phenomena studied (attachment patterns), and source chapters.

## 7. Graph Visualization

### 7.1 Visualization principles

The graph can be visualized using tools like Gephi, Cytoscape, or custom D3.js visualizations. Visualization should:
- Color nodes by type (concept, theory, claim, researcher, etc.)
- Color edges by relationship type
- Size nodes by centrality or importance
- Provide interactive exploration

### 7.2 Subgraph extraction

For specific queries, relevant subgraphs can be extracted:
- All nodes and edges within a certain distance of a target node.
- All nodes of a specific type with their connections.
- All nodes with a specific evidence category.

## 8. Integration with RAG

### 8.1 Graph-enhanced retrieval

The knowledge graph enhances RAG retrieval by:
- Providing semantic relationships between documents.
- Enabling cross-category retrieval (e.g., finding biological foundations of cognitive concepts).
- Supporting evidence-aware filtering (e.g., retrieve only established claims).
- Enabling query expansion (e.g., expanding "anxiety" to related concepts like "fear", "stress", "worry").

### 8.2 Graph-grounded answers

When Rama answers a question, it can:
- Trace the claim back to its source chapter.
- Provide evidence category information.
- Show related concepts and theories.
- Present alternative interpretations if the claim is contested.

## 9. Future Extensions

### 9.1 Graph database

Future editions may migrate the JSON representation to a graph database (e.g., Neo4j, Amazon Neptune) for efficient querying and traversal.

### 9.2 Automated extraction

Future editions may include automated extraction of nodes and edges from chapter text using natural language processing. Human review would remain essential for accuracy.

### 9.3 External knowledge integration

Future editions may integrate with external knowledge bases (e.g., Wikidata, PubMed) to enrich the graph with additional relationships and provenance.

### 9.4 Temporal evolution

Future editions may track the temporal evolution of theories and claims, showing how evidence categories change over time as research progresses.

## 10. Maintenance and Updates

### 10.1 Update triggers

The knowledge graph is updated when:
- A new chapter is added.
- An existing chapter is revised with new content.
- Evidence categories are updated based on new research.
- New relationships are discovered or old relationships are refined.

### 10.2 Versioning

The knowledge graph has its own version number, tracked in the graph file. Changes are documented in a changelog.

### 10.3 Quality assurance

Quality assurance for the graph includes:
- Validation of all references to source chapters.
- Consistency checking of evidence categories.
- Review of edge types and directionality.
- Verification that important relationships are represented.
