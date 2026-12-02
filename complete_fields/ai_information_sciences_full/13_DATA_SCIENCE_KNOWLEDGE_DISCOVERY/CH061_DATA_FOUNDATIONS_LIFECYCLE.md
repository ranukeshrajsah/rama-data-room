---
domain_id: AIIS-13-061
title: Data Foundations and the Data Lifecycle
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: [data, information, knowledge, data types, structured data, unstructured data, metadata, provenance, data lineage, data quality, data lifecycle, FAIR principles]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/13_DATA_SCIENCE_KNOWLEDGE_DISCOVERY/CH061_DATA_FOUNDATIONS_LIFECYCLE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Data Foundations and the Data Lifecycle

## Abstract

Data science rests on a layered ontology of meaning: raw observations become measurements, measurements become information when organized and interpreted, and information becomes knowledge when embedded in context that supports reasoning and action. This chapter establishes the foundational vocabulary of the discipline — distinguishing data, information, and knowledge; cataloging the structural types of data (structured, semi-structured, unstructured; nominal, ordinal, interval, ratio); and examining the mechanisms by which data acquire meaning: metadata, provenance, lineage, and quality. It then describes the end-to-end data lifecycle from acquisition through creation, storage, processing, analysis, publication, and archival, alongside the governance frameworks (FAIR, DATA-STAR, governance models) that make data trustworthy. Formal definitions, dimension theory, and quality-metric formulas are provided where they carry analytical weight. The chapter closes by noting persistent open problems: the semantics gap between machine-readable records and human meaning, and the tension between openness and privacy in modern data infrastructures.

## Keywords

data, information, knowledge, structured data, unstructured data, metadata, provenance, lineage, data quality, data lifecycle, FAIR, governance

## 1. The Data–Information–Knowledge Hierarchy

### 1.1 Definitions and the DIKW model

The DIKW (Data–Information–Knowledge–Wisdom) hierarchy is the most widely used organizing frame for information science [ESTABLISHED]. Its core claims:

- **Data** are raw, unorganized facts or observations — symbols, measurements, or signals without inherent interpretive structure. A temperature reading "23.4" is data; it becomes meaningful only once we know it is a Celsius measurement of ambient air at a specific place and time.
- **Information** is data organized, processed, and placed in context such that it reduces uncertainty about some state of the world. Formally, information can be modeled as a reduction in entropy: observing outcome $X$ reduces uncertainty from $H(X)$ to $H(X \mid \text{context})$ (see Chapter 66 for the formal treatment of entropy).
- **Knowledge** is justified, structured information that supports inference, prediction, and action — typically encoded as rules, models, concepts, or procedures. Knowledge is information with *use* attached.
- **Wisdom** (often added as a fourth layer) denotes the judicious application of knowledge, including ethical and contextual judgment.

Critics note that DIKW is more pedagogical than rigorous: the transitions between layers are not mechanical operations, and the model underplays feedback (knowledge reshapes what data get collected) [CONTESTED]. Nevertheless, as a vocabulary it remains the shared lingua franca of the corpus [ESTABLISHED].

### 1.2 What "data" are, formally

In the relational tradition, a dataset is a set of tuples over a schema: $D = \{t_1, \dots, t_n\}$ where each $t_i \in \prod_{j=1}^{k} \text{dom}(A_j)$ for attributes $A_1..A_k$ with domains $\text{dom}(A_j)$. This formalization underlies relational databases, data warehouses, and most structured analytics [ESTABLISHED]. In the unstructured tradition, a dataset is a collection of documents, images, or signals indexed by metadata rather than schema — the schema-free view common in text corpora and object stores [ESTABLISHED].

### 1.3 Signals, measurements, and representation

Data are produced by measurement processes that map a physical or social phenomenon to symbols. Two properties matter downstream:

- **Fidelity and noise**: measurements are noisy realizations; every downstream inference inherits measurement error [ESTABLISHED].
- **Encoding**: the choice of units, precision, and format is itself a modeling decision. Storing money as integer cents versus float dollars changes rounding behavior — a subtle but consequential representational choice.

## 2. Types and Structures of Data

### 2.1 Structural classification

- **Structured data** conform to a predefined schema (relational tables, JSON with fixed fields). It supports SQL-style querying and typed analytics [ESTABLISHED].
- **Semi-structured data** have self-describing but variable structure (JSON, XML, NoSQL documents, CSV with irregular fields). Schemas are enforced loosely or discovered [ESTABLISHED].
- **Unstructured data** lack explicit structure: text, images, audio, video, sensor streams. They dominate modern corpora by volume (estimates put unstructured data at 80%+ of enterprise data) and are the primary input to deep learning pipelines [EMERGING — figures vary by source].

### 2.2 Measurement scales (Stevens' typology)

Stevens' four scales remain foundational for choosing valid statistics [ESTABLISHED]:

| Scale | Properties | Examples | Permissible statistics |
|---|---|---|---|
| Nominal | equality only | country, color, ID | mode, counts, entropy |
| Ordinal | order | rank, Likert, star rating | median, ranks, Spearman |
| Interval | order + equal spacing | temperature °C, dates | mean, std, Pearson (sometimes) |
| Ratio | all + true zero | mass, income, counts | all statistics, ratios, CV |

The classic error — computing means on Likert scales — illustrates why scale awareness matters. Modern ML often sidesteps scale distinctions by learning representations, but scale errors still corrupt preprocessing choices (e.g., normalizing nominal IDs as if ordinal) [ESTABLISHED].

### 2.3 Dimensions and the curse of dimensionality

High-dimensional data — genomics (10^4–10^5 features), images (10^6+ pixels), text embeddings (10^2–10^3) — trigger the **curse of dimensionality**: distance concentrates, neighborhoods become meaningless, and required sample sizes grow exponentially in the worst case [ESTABLISHED]. Mitigations include dimensionality reduction (PCA, t-SNE/UMAP for visualization, autoencoders), feature selection, and manifold-aware methods [ESTABLISHED].

### 2.4 Temporal, spatial, and relational structure

Data also differ by the structure imposed on entities: **time series** (ordered observations with autocorrelation), **spatial/geospatial** (coordinates, topology, adjacency), **graphs/relational** (entities and edges), and **panel/hierarchical** (nested units like students in schools) [ESTABLISHED]. Each demands specialized representations and models treated in Chapter 65 (specialized domains).

## 3. Metadata, Provenance, and Lineage

### 3.1 Metadata as data about data

Metadata is information that describes, locates, or manages data. Standard typology [ESTABLISHED]:

- **Descriptive**: title, author, subject, keywords — supports discovery.
- **Structural**: how data are organized (table schemas, chapter structure of files).
- **Administrative**: creation dates, versions, rights, retention.
- **Technical**: file formats, checksums, storage locations.
- **Preservation**: migration history, fixity information, emulation requirements.

Metadata is itself data with its own quality problems — incomplete or inconsistent metadata is the dominant cause of "dark data" and dataset discoverability failures [ESTABLISHED].

### 3.2 Provenance and lineage

**Provenance** records where data came from (source system, transformation history, responsible agents); **lineage** tracks data through processing steps, usually as a directed acyclic graph of operations. Formal lineage models (e.g., W3C PROV-O) represent entities, activities, and agents [ESTABLISHED]. Lineage is critical for reproducibility, regulatory compliance (GDPR Article 30 requires records of processing), and debugging data pipelines [ESTABLISHED]. In ML, lineage extends to model cards and dataset documentation (Datasheets for Datasets, Data Statements) [EMERGING].

### 3.3 Data semantics

The **semantics gap** — the distance between machine-readable representations and human meaning — is a recurring theme across this corpus. In Division 15 we treat formal knowledge organization structures that attempt to close it; in Division 14, semantic information theory. Here the practical point is that data without documented semantics are unusable: a column named `x1` of floats carries no operational meaning until a data dictionary exists [ESTABLISHED].

## 4. Data Quality

### 4.1 Dimensions of quality

Data quality is multidimensional. The canonical frameworks (DAMA-DMBOK, Wang & Strong's survey-based model) identify dimensions including accuracy, completeness, consistency, timeliness, validity, uniqueness, and integrity [ESTABLISHED]. A useful formalization expresses quality as fitness-for-use: quality is a predicate $Q(d \mid \text{task})$, not an intrinsic property of $d$ [ESTABLISHED — "fitness for use" definition].

### 4.2 Common defects and metrics

Typical defects: missing values, duplicates, outliers, format inconsistencies, schema drift, referential violations. Quantifiable checks include:

- **Completeness**: $1 - \frac{|\{\text{missing cells}\}|}{|D| \times k}$
- **Uniqueness**: $1 - \frac{|\text{duplicate keys}|}{n}$
- **Validity**: fraction of values in the allowed domain/range.
- **Consistency**: cross-field constraint satisfaction, e.g., $\text{end\_date} > \text{start\_date}$.

**Data profiling** — automated computation of these statistics — is a standard first step in data preparation (Chapter 62) [ESTABLISHED].

### 4.3 Quality as a lifecycle property

Quality degrades without maintenance: sources change, systems drift, definitions drift. "Data decay" means quality is not a one-time cleaning outcome but a continuous monitoring problem [EMERGING].

## 5. The Data Lifecycle

The data lifecycle describes stages from creation to destruction (models vary by framework — DAMA, TDWI, NIST):

1. **Plan/define**: requirements, governance, source selection.
2. **Acquire/collect**: surveys, sensors, transactions, APIs, scraping (Chapter 62).
3. **Prepare**: clean, transform, integrate, label, validate (Chapter 63).
4. **Store/manage**: databases, warehouses, lakes, catalogs.
5. **Analyze/model**: EDA, mining, ML pipelines (Chapters 64–65).
6. **Publish/share**: open data, repositories, APIs.
7. **Archive/preserve/destroy**: retention schedules, legal holds, secure deletion.

Lifecycle models emphasize that most cost and risk concentrate in preparation and governance, not in modeling — a finding repeatedly confirmed in industry surveys [ESTABLISHED].

## 6. Governance, Ethics, and Open Frameworks

**Data governance** assigns accountability: data owners, stewards, custodians, and consumers; policies for access, licensing, retention, and sharing; and audit mechanisms [ESTABLISHED]. Key frameworks:

- **FAIR principles** (Findable, Accessible, Interoperable, Reusable) guide scientific data publishing [ESTABLISHED].
- **CARE principles** add Collective benefit, Authority to control, Responsibility, Ethics for Indigenous data governance [ESTABLISHED].
- **GDPR/CCPA-style regulation** impose privacy, consent, and accountability constraints that shape data architecture directly.

**Ethical dimensions**: consent, surveillance, bias in collection, secondary use, and the power asymmetries in who controls data infrastructures [CONTESTED — normative, not settled]. The AIIS corpus treats governance as inseparable from AI ethics (Division 22) because data is the substrate on which models learn.

## 7. Specialized Data Domains (Overview)

Chapter 65 details domain-specific data. Anticipated here: scientific data (instrumentation, simulation outputs), geospatial (coordinates, raster/vector), time-series (sensor, finance, IoT), graph data, text corpora, image/video/audio, biomedical (omics, clinical), financial (transactions, tick data), and public-sector records — each with distinct structures, volumes, and failure modes [ESTABLISHED].

## 8. Open Problems

- **Semantic interoperability**: machine-actionable meaning remains unsolved at scale.
- **Provenance for AI pipelines**: tracking data influence through training is an active research area [EMERGING].
- **Data trusts and data spaces**: federated governance structures are emerging (e.g., EU Data Spaces) but immature [EMERGING].
- **Synthetic data**: its promise and the risks of model collapse/reinforcement of bias are contested [CONTESTED].

## 9. Worked Examples: From Symbols to Decisions

### 9.1 Information content of a concrete record

Take a single database record from a hospital admissions table: `(patient_id=4471, age=67, diagnosis="pneumonia", length_of_stay=4)`. Following the DIKW hierarchy (§1):

- As **data**, it is four symbols in prescribed slots — meaningless without schema.
- As **information**, it reduces uncertainty: before reading the record, our uncertainty about this patient's condition was high; after, we know age, diagnosis, and stay. Formally, if diagnosis were uniform over 20 categories, observing "pneumonia" delivers $\log_2 20 \approx 4.32$ bits of surprise-reduction under the uniform prior — though real priors are non-uniform, so the actual information is $-\log_2 p(\text{pneumonia})$, which exceeds 4.32 bits if pneumonia is rarer than uniform [ESTABLISHED — this is exactly the $H$/$I$ formalism of Chapter 67].
- As **knowledge**, the record becomes actionable only when embedded in context: pneumonia in a 67-year-old with comorbidities implies different treatment than in a healthy 30-year-old — the *same data* yields different knowledge depending on the interpretive frame [ESTABLISHED].

This illustrates the hierarchy's key claim: the transformation from data to knowledge is not mechanical — it requires context, models, and purposes that the record itself does not contain.

### 9.2 Stevens' scales in practice

A worked classification exercise on hospital data columns [ESTABLISHED]:

| Column | Scale | Valid operations |
|---|---|---|
| `patient_id` | Nominal | equality, counting distinct |
| `pain_score` (0–10) | Ordinal* | ranks, medians — *interval properties contested; treating as interval is common practice but technically dubious* |
| `temperature_c` | Interval | differences meaningful; ratios are not (20°C is not "twice as hot" as 10°C) |
| `length_of_stay` | Ratio | all operations incl. ratios (4-day stay is twice 2-day) |
| `admission_year` | Interval | year differences meaningful; no true zero |

The common errors this prevents: averaging `patient_id` (nonsense), computing mean pain scores (technically ordinal, practically accepted), and taking ratios of temperatures (interval data). Modern ML pipelines often ignore these distinctions — embeddings treat all features uniformly — but preprocessing choices (normalization, encoding, distance metrics) silently encode scale assumptions that propagate into model behavior [ESTABLISHED].

### 9.3 Data quality metrics on a small table

Consider a patient table with 1,000 rows and 8 columns [ESTABLISHED]:

- **Completeness**: suppose 40 cells missing → $1 - 40/8000 = 99.5\%$.
- **Uniqueness**: suppose `patient_id` has 15 duplicates → uniqueness $= 1 - 15/1000 = 98.5\%$.
- **Validity**: suppose `age` has 3 negative values and `los` has 2 values > 365 → validity per column varies; aggregate validity $= 1 - 5/1000$ on those columns.
- **Consistency**: cross-field check `discharge_date > admission_date` fails on 7 rows → consistency $= 99.3\%$.

These metrics are necessary but not sufficient: a dataset can score 99% on all dimensions yet be useless because the missing 1% is systematically the sicker patients (MNAR, Chapter 63 §3) or because the schema doesn't match the analysis question. Quality is *fitness for use* (§4.1) — the metrics quantify defects, not adequacy [ESTABLISHED].

### 9.4 Lineage in a miniature pipeline

A typical hospital ETL: EHR exports → staging table → cleaning rules → analytics mart. Lineage (§3.2) records each transformation: `staging.patients` derived from `ehr.patients` via rule set v3.2 (drop null IDs, standardize dates); `mart.daily_admissions` aggregates staging with a 24-hour window. When an analyst finds impossible values in the mart, lineage identifies which rule introduced them — without it, debugging requires re-deriving the entire pipeline mentally. This is why PROV-O-style provenance graphs (§3.2) are increasingly mandated in regulated domains: lineage is the audit trail that makes data trustworthy [ESTABLISHED].

### 9.5 FAIR assessment of a real dataset

Apply the FAIR principles (§6) to a concrete case: a genomics dataset deposited in a public repository [ESTABLISHED]:

- **Findable**: persistent identifier (DOI), rich metadata (organism, assay type, experimental design), indexed in domain repositories (ArrayExpress, GEO). *Pass* — but only if metadata fields are complete; many deposits fail here.
- **Accessible**: standard protocol (HTTPS/FTP), open license (CC0/CC-BY), metadata accessible even when data are restricted. *Pass* — but controlled-access datasets (human genomics) require DAC approval, trading accessibility for ethics.
- **Interoperable**: standard formats (FASTQ, VCF), ontology terms (EFO, Uberon), community vocabularies. *Partial* — format standardization is good, but semantic harmonization across studies remains hard (§9 open problem).
- **Reusable**: detailed provenance (which pipeline, which parameters), usage license clarity, citation information. *Partial* — provenance is often thin; "reusable" requires enough context to reproduce or extend, which many deposits lack.

The assessment reveals FAIR's practical insight: *findability and accessibility are solved problems; interoperability and reusability are the frontier* — the same semantics gap (§3.3) that plagues data science generally [ESTABLISHED].

### 9.6 The DIKW hierarchy stress-tested

The hierarchy (§1) works for routine analytics but strains at the boundaries [CONTESTED]: (a) *AI training data*: a billion-image dataset is "data" by volume but functions as "knowledge" for a trained model — the hierarchy's linearity breaks when data are consumed by learners rather than analysts; (b) *real-time streams*: sensor data are "information" the moment they're processed, skipping the "data" stage — the pipeline metaphor assumes batch accumulation; (c) *implicit knowledge*: an experienced nurse's intuition is "knowledge" without ever being "data" — the hierarchy privileges explicit representations. These edge cases don't refute DIKW but show it's a *pedagogical scaffold*, not a ontology — consistent with §1.1's note that critics find it "more pedagogical than rigorous" [CONTESTED].

### 9.7 Data lifecycle cost distribution

Where do lifecycle costs actually concentrate? Industry surveys and case studies consistently find [ESTABLISHED]: preparation/cleaning consumes 50–80% of analytics effort (Chapter 63); storage costs are declining but *governance* costs (compliance, audit, access control) are rising; and the *analysis* stage — the part most associated with "data science" — is often the smallest fraction of total effort. This inverts the naive expectation that "the interesting work is the modeling": the unglamorous stages — acquisition design, cleaning, validation, documentation — dominate cost and determine whether downstream analysis is even possible. The lifecycle model (§5) is therefore not just descriptive but *prescriptive*: investments in upstream quality (better acquisition, cleaner pipelines, richer metadata) pay compound returns downstream [ESTABLISHED].

## 10. Conclusion / Synthesis

Data science begins with representational choices — what counts as a record, how it is encoded, what metadata accompanies it, and who is accountable for its quality. The DIKW hierarchy, Stevens' scales, metadata/provenance standards, quality dimensions, and the lifecycle model together form the discipline's operating system. Everything downstream — acquisition, preparation, mining, visualization, and governance — is an elaboration of these foundations. Chapters 62–65 proceed through the pipeline; Chapter 66–70 formalize the information-theoretic substrate; Chapters 71–75 address the organization of knowledge that gives data meaning.

## Cross-References

- Chapter 62 (Data Acquisition; AIIS-13-062) — the second stage of the lifecycle defined here.
- Chapter 63 (Data Preparation, Integration, and Quality; AIIS-13-063) — operationalizes the quality framework of §4.
- Chapter 65 (EDA, Visualization, and Specialized Domains; AIIS-13-065) — analysis and domain-specific data structures.
- Chapter 66 (Foundations of Information; AIIS-14-066) — formal theory underlying the data–information–knowledge hierarchy.
- Chapter 71 (KOS Theory; AIIS-15-071) — semantic structures that close the semantics gap noted in §3.3.

## References / Further Reading

- Ackoff, R. L. (1989). "From Data to Wisdom." *Journal of Applied Systems Analysis*, 16, 3–9.
- Wang, R. Y., & Strong, D. M. (1996). "Beyond Accuracy: What Data Quality Means to Data Consumers." *Journal of Management Information Systems*, 12(4), 5–33.
- DAMA International (2020). *DAMA-DMBOK: Data Management Body of Knowledge*, 2nd ed.
- Wilkinson, M. D., et al. (2016). "The FAIR Guiding Principles for scientific data management and stewardship." *Scientific Data*, 3, 160018.
- W3C (2013). "PROV-DM: The PROV Data Model." W3C Recommendation.
- Gebru, T., et al. (2021). "Datasheets for Datasets." *Communications of the ACM*, 64(12), 86–92.
- Stevens, S. S. (1946). "On the Theory of Scales of Measurement." *Science*, 103(2684), 677–680.
