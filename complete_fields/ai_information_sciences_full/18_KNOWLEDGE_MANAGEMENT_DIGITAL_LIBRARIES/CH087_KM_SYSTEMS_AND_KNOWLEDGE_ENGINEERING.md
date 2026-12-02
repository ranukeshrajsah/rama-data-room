---
domain_id: AIIS-18-087
title: "Knowledge Management Systems and Knowledge Engineering"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [KM systems, knowledge base, expert system, lessons learned, communities of practice platforms, expertise directories, knowledge engineering, knowledge acquisition, knowledge elicitation, ontology engineering]
evidence_labels: [ESTABLISHED, HISTORICAL, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/18_KNOWLEDGE_MANAGEMENT_DIGITAL_LIBRARIES/CH087_KM_SYSTEMS_AND_KNOWLEDGE_ENGINEERING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Knowledge Management Systems and Knowledge Engineering

## Abstract

This chapter covers the technical infrastructure and engineering methods of knowledge management. KM systems provide the platforms — knowledge bases, portals, document management, expertise directories, lessons-learned systems, wikis, and collaboration tools — that operationalize the KM processes defined in Chapter 86 (AIIS-18-086). Knowledge engineering is the older, more formal discipline of acquiring, modeling, validating, and maintaining knowledge for computational systems — from expert systems of the 1980s through ontologies and knowledge graphs to modern LLM-based knowledge extraction. We examine the architecture of KM systems, the knowledge engineering lifecycle, the relationship between KM and AI (expert systems as precursors to modern AI, knowledge graphs as bridges), and the persistent challenge of keeping knowledge current and trustworthy.

## Keywords

KM system, knowledge base, expert system, knowledge portal, lessons learned system, expertise directory, knowledge engineering, knowledge acquisition, knowledge elicitation, ontology, knowledge graph, decision support

## 1. Knowledge Management Systems

KM systems are socio-technical platforms that support the KM processes of creation, storage, sharing, and application [ESTABLISHED]. They range from simple repositories to integrated platforms.

### 1.1 Types of KM Systems

- **Knowledge repositories:** centralized stores of documents, best practices, procedures, FAQs — searchable databases of explicit knowledge [ESTABLISHED].
- **Knowledge portals:** enterprise intranet front-ends aggregating content, tools, and communities; often the visible face of KM [ESTABLISHED].
- **Expertise directories / yellow pages:** searchable profiles of who knows what — "find an expert" systems; crucial for tacit knowledge [ESTABLISHED].
- **Lessons-learned systems:** capture project experiences, failures, and successes for reuse; common in defense, consulting, and engineering [ESTABLISHED].
- **Communities of practice platforms:** discussion forums, wikis, social features supporting CoPs (Chapter 86) [ESTABLISHED].
- **Collaborative platforms:** wikis, shared workspaces, Slack/Teams integrations enabling knowledge co-creation [ESTABLISHED].
- **Decision support systems:** integrate knowledge with data to support decisions (what-if analysis, rules, models) [ESTABLISHED].

### 1.2 Architecture Patterns

KM systems typically combine: content management (documents, metadata), search and retrieval (Chapter 16's domain), collaboration tools, expert profiling, and integration with enterprise systems (HR for expertise, projects for lessons learned) [ESTABLISHED]. Modern KM platforms integrate LLMs for semantic search, summarization, and question answering over organizational knowledge (RAG over internal corpora, Chapter 80; AIIS-16-080) [EMERGING].

### 1.3 Adoption and Failure Modes

KM systems frequently fail for non-technical reasons: content isn't contributed (no incentive), it's outdated (no maintenance), or it's hard to find (poor organization) [ESTABLISHED]. Success factors: executive sponsorship, integration into workflows, contribution incentives, and treating KM as a socio-technical change process rather than a software deployment [ESTABLISHED]. Usage analytics (searches, contributions, reuse) measure activity but not necessarily value [ESTABLISHED].

## 2. Knowledge Engineering

Knowledge engineering (KE) is the discipline of building knowledge-based systems — acquiring, modeling, formalizing, validating, and maintaining knowledge for computational use [ESTABLISHED]. It predates and enables AI: expert systems of the 1980s were knowledge-engineered products; modern knowledge graphs and ontologies continue the tradition [HISTORICAL→ESTABLISHED].

### 2.1 The Knowledge Engineering Lifecycle

1. **Knowledge identification:** what knowledge is needed, from whom, for what purpose [ESTABLISHED].
2. **Knowledge acquisition/elicitation:** extracting knowledge from experts, documents, and data — interviews, protocol analysis, concept sorting, machine learning from data [ESTABLISHED].
3. **Knowledge modeling:** representing knowledge in formal structures — rules, frames, ontologies, graphs, probabilistic models [ESTABLISHED].
4. **Formalization:** translating models into computable representations (logic, graphs, databases) [ESTABLISHED].
5. **Validation:** checking correctness, completeness, consistency — with experts and through testing [ESTABLISHED].
6. **Implementation:** embedding knowledge in systems (rule engines, knowledge bases, ontologies) [ESTABLISHED].
7. **Maintenance:** updating as domain knowledge evolves — a perpetual cost [ESTABLISHED].

### 2.2 Knowledge Acquisition and Elicitation

The bottleneck of KE is acquisition — experts can't always articulate their knowledge, and interviews are slow and biased [ESTABLISHED]. Methods: structured interviews, critical incident technique, protocol analysis (thinking aloud), repertory grid, concept mapping, and increasingly automated extraction from documents using NLP/LLMs [ESTABLISHED]. The "knowledge acquisition bottleneck" motivated the shift from hand-crafted knowledge to machine-learned knowledge in the 1990s–2000s [HISTORICAL].

### 2.3 Knowledge Representation for KE

KE uses diverse representations [ESTABLISHED]:

- **Rules:** IF-THEN production rules (expert systems); transparent but brittle.
- **Frames/semantic networks:** object-oriented knowledge structures with slots and inheritance.
- **Ontologies:** formal concept specifications with logic (OWL, description logics) — Chapter 47's domain (AIIS-09-047).
- **Knowledge graphs:** entity-relationship networks at scale — Chapter 48's domain (AIIS-09-048).
- **Probabilistic representations:** Bayesian networks, Markov models for uncertain knowledge.
- **Neural embeddings:** learned vector representations (Chapter 78; AIIS-16-078).

### 2.4 Expert Systems: Historical Lesson

Expert systems (MYCIN, DENDRAL, XCON/R1) demonstrated that narrow-domain expertise could be codified and deployed, achieving commercial success in the 1980s [HISTORICAL]. Their decline — brittle knowledge bases, high maintenance costs, inability to handle uncertainty and novelty — taught that hand-crafted knowledge doesn't scale; this lesson directly shaped the statistical ML revolution (Chapter 4's domain, AIIS-04-*) and modern hybrid approaches [ESTABLISHED]. Modern expert systems persist in narrow, high-stakes domains (medical diagnosis support, configuration) where interpretability is paramount [ESTABLISHED].

### 2.5 Modern Knowledge Engineering

The LLM era has revived KE: LLMs can extract structured knowledge from unstructured text (relation extraction, entity linking), generate ontologies from corpora, and serve as knowledge interfaces [EMERGING]. Knowledge graphs provide structured grounding; LLMs provide fluent access; the combination — graph RAG, ontology-guided generation — is an active research area (Chapter 80; AIIS-16-080) [EMERGING].

## 3. KM and AI: Convergence and Divergence

KM and AI share goals — capturing, organizing, and applying knowledge — but differ in emphasis [ESTABLISHED]:

- **KM** focuses on organizational knowledge, human expertise, social processes, and tacit dimensions.
- **AI/KE** focuses on formal, computable knowledge for machine reasoning.

Convergence: AI systems are becoming KM tools (semantic search, expertise matching, knowledge extraction); KM provides the organizational context and governance that AI systems need [EMERGING]. Divergence: AI may commoditize explicit knowledge (anyone can query the LLM) while tacit knowledge and judgment remain human domains [HYPOTHESIS]. The risk: organizations that over-invest in AI knowledge capture while neglecting the social processes of knowledge sharing (Chapter 86) may have searchable but unused knowledge [HYPOTHESIS].

## 4. Validation, Trust, and Knowledge Quality

Knowledge quality dimensions: accuracy, completeness, consistency, currency, relevance, and provenance [ESTABLISHED]. Validation methods: expert review, cross-checking against data, testing system outputs, and user feedback [ESTABLISHED]. Knowledge decay — obsolescence as conditions change — requires versioning, review cycles, and retirement policies [ESTABLISHED]. Trust calibration: users must know when knowledge is authoritative vs. tentative; provenance and confidence metadata support this [ESTABLISHED].

## 5. Case Patterns

- **Aerospace/defense:** lessons-learned systems capturing engineering failures; mandatory post-project reviews; knowledge repositories for decades-old programs [ESTABLISHED].
- **Consulting:** methodology libraries, expert directories, engagement debriefs; leverage depends on partner incentives [ESTABLISHED].
- **Healthcare:** clinical knowledge bases, decision support, morbidity/mortality conferences as tacit knowledge sharing [ESTABLISHED].
- **Software engineering:** documentation, wikis, code as knowledge, communities of practice (meetups, guilds), AI coding assistants as knowledge intermediaries [EMERGING].

## 6. Knowledge Engineering Methods in Depth

### 6.1 Elicitation Techniques

Knowledge elicitation extracts expert knowledge systematically [ESTABLISHED]:

- **Structured interviews:** predefined questions; efficient but may miss tacit knowledge.
- **Critical incident technique:** experts describe specific past cases; reveals decision patterns.
- **Protocol analysis:** experts think aloud while solving problems; captures reasoning process.
- **Concept sorting and repertory grid:** experts group concepts or rate similarities; reveals mental models.
- **Card sorts and concept maps:** externalize knowledge structure.
- **Observation and apprenticeship:** watching experts work; captures tacit skills.
- **Machine learning from data:** inducing rules/models from historical decisions (XAI's inverse problem).

Modern elicitation increasingly uses LLMs: AI conducts adaptive interviews, analyzes documents, and drafts knowledge representations for expert review — accelerating but not replacing human validation [EMERGING].

### 6.2 Formalization and Validation

Formalization translates elicited knowledge into computable form: rules, ontologies, graphs, probabilistic models [ESTABLISHED]. Validation checks: syntactic correctness (does it parse?), semantic correctness (does it match expert understanding?), completeness (does it cover cases?), consistency (are there contradictions?), and utility (does it produce correct outputs?) [ESTABLISHED]. Techniques: expert review panels, test cases, sensitivity analysis, and comparative evaluation against human decisions [ESTABLISHED].

### 6.3 Maintenance as a First-Class Concern

Knowledge bases decay: domain knowledge changes, experts leave, edge cases emerge. Maintenance requires: versioning, change tracking, review cycles, ownership assignment, and deprecation policies [ESTABLISHED]. The expert-systems era showed maintenance costs often exceed development costs — a key reason hand-crafted systems lost to learned systems [ESTABLISHED].

## 7. Case Studies and Lessons

### 7.1 MYCIN (1970s)

Stanford's MYCIN diagnosed blood infections using ~600 hand-crafted rules with certainty factors; it outperformed junior physicians in trials but was never deployed — brittleness, maintenance burden, and liability concerns outweighed accuracy [HISTORICAL]. Lesson: narrow-domain expertise can be codified, but deployment requires more than accuracy [ESTABLISHED].

### 7.2 XCON/R1 (1980s)

DEC's XCON configured VAX computer orders automatically, saving millions annually; it demonstrated commercial viability of expert systems at scale [HISTORICAL]. Its ~10,000 rules required constant maintenance as products changed — illustrating the maintenance burden [HISTORICAL].

### 7.3 Cyc (1984–present)

Lenat's Cyc project attempted to encode all common-sense knowledge (~millions of assertions) for AI reasoning; it demonstrated the scale of the knowledge acquisition problem and the difficulty of commonsense formalization [HISTORICAL]. Cyc persists as a niche commercial/AI resource; its lessons informed modern knowledge graphs [ESTABLISHED].

### 7.4 Modern Knowledge Graphs

Google Knowledge Graph (2012), Wikidata, and enterprise KGs demonstrate that structured knowledge at scale is feasible — but they rely on automated extraction, crowdsourcing, and continuous updating rather than manual elicitation [ESTABLISHED]. The shift from hand-crafted to machine-assisted knowledge engineering is the field's central evolution [ESTABLISHED].

## 8. The KM Technology Stack and Modern Tools

### 8.1 The KM Technology Landscape

Modern KM technology spans several layers [ESTABLISHED]:

- **Content layer:** document management (SharePoint, Confluence, Notion), wikis, blogs, file shares.
- **Search/discovery:** enterprise search (Elasticsearch, Coveo, Glean), semantic search, AI-powered discovery.
- **Collaboration:** Slack/Teams, video conferencing, shared workspaces, project management tools.
- **Expertise location:** people directories, skill taxonomies, "find an expert" systems.
- **Learning:** LMS, training platforms, mentorship programs.
- **Analytics:** usage tracking, knowledge gap analysis, sentiment analysis.
- **AI layer:** LLM assistants, RAG over organizational knowledge, automated summarization, knowledge extraction.

The challenge is integration: knowledge is scattered across dozens of tools; users don't know where to look; context is lost in translation between systems [ESTABLISHED].

### 8.2 AI-Powered KM

LLMs are transforming KM capabilities [EMERGING]:

- **Semantic search:** natural-language queries over organizational documents.
- **RAG assistants:** chatbots answering questions from internal knowledge bases (Chapter 80; AIIS-16-080).
- **Knowledge extraction:** automated mining of documents, emails, meetings for insights.
- **Expertise matching:** AI connects people with relevant expertise.
- **Summarization:** condensing long documents, meeting notes, email threads.
- **Knowledge graph construction:** extracting entities and relationships from text.

Risks: hallucination (AI-generated "knowledge" that isn't accurate), privacy (employee monitoring), over-reliance (atrophying human expertise), and the need for human validation of AI-generated knowledge [EMERGING].

### 8.3 Integration with Enterprise Systems

KM systems must integrate with: HR systems (expertise data), project management (lessons learned context), CRM (customer knowledge), document systems (content), and communication tools (conversations) [ESTABLISHED]. Integration determines whether knowledge flows naturally through work or requires deliberate effort [ESTABLISHED].

## 9. Knowledge Engineering for Specific Domains

### 9.1 Medical Knowledge Engineering

Medical KE supports clinical decision support: drug interactions, diagnostic criteria, treatment protocols [ESTABLISHED]. Challenges: rapidly evolving evidence, individual patient variability, regulatory requirements (FDA approval for CDS), and the need for explainability [ESTABLISHED]. Systems like UpToDate, IBM Watson Health (mixed results), and clinical practice guidelines demonstrate both potential and pitfalls [ESTABLISHED].

### 9.2 Legal Knowledge Engineering

Legal KE codifies statutes, regulations, case law, and legal reasoning [ESTABLISHED]. Applications: legal research, contract analysis, compliance checking, e-discovery [ESTABLISHED]. Challenges: jurisdictional variation, precedent interpretation, ambiguity in legal language, and the need for citation accuracy [ESTABLISHED]. Expert systems for legal reasoning date to the 1970s (e.g., TAXMAN, HYPO) with mixed success [HISTORICAL].

### 9.3 Engineering Knowledge Engineering

Engineering KE captures design knowledge, failure modes, standards, and best practices [ESTABLISHED]. Applications: configuration management, failure analysis, design-for-manufacturability, standards compliance [ESTABLISHED]. Challenges: domain complexity, tacit expertise, evolving technologies, and safety-critical requirements [ESTABLISHED]. Knowledge graphs are increasingly used for engineering knowledge (e.g., NASA's lessons learned, automotive design) [EMERGING].

### 9.4 Financial Knowledge Engineering

Financial KE supports: fraud detection, credit scoring, risk assessment, regulatory compliance, trading strategies [ESTABLISHED]. Challenges: data quality, regulatory scrutiny, model explainability requirements, and rapidly changing market conditions [ESTABLISHED]. Knowledge graphs link entities (companies, people, transactions) for fraud detection and compliance [EMERGING].

### 9.5 Scientific Knowledge Engineering

Scientific KE organizes domain knowledge: ontologies for biological entities (Gene Ontology, SNOMED CT), chemical structures, physical constants, experimental protocols [ESTABLISHED]. Applications: literature mining, hypothesis generation, data integration, reproducibility [ESTABLISHED]. Challenges: domain complexity, evolving knowledge, interdisciplinary boundaries, and the need for community consensus on ontologies [ESTABLISHED].

## 10. Ontology Engineering in Practice

### 10.1 The Ontology Engineering Lifecycle

Building ontologies follows a structured process [ESTABLISHED]:

1. **Specification:** define scope, purpose, intended users, competency questions.
2. **Conceptualization:** identify concepts, relations, attributes; build conceptual model.
3. **Formalization:** translate to formal representation (OWL, RDF, description logics).
4. **Implementation:** encode in ontology languages/tools (Protégé, TopBraid).
5. **Evaluation:** test against competency questions, expert review.
6. **Documentation and maintenance:** versioning, change management, community governance.

### 10.2 Ontology Design Patterns

Reusable patterns accelerate ontology development: content patterns (documented solutions for common modeling problems), ontology design patterns (ODPs), and upper ontologies (DOLCE, BFO, SUMO) providing foundational categories [ESTABLISHED]. The OBO Foundry coordinates biomedical ontologies with shared principles [ESTABLISHED].

### 10.3 Ontology Quality and Evaluation

Ontology quality dimensions: completeness (covers domain), consistency (no contradictions), conciseness (no redundancy), expandability (can accommodate growth), reusability (applicable across contexts) [ESTABLISHED]. Evaluation methods: competency question testing, expert review, automated metrics (depth, breadth, relation richness), and application testing [ESTABLISHED].

## 11. Knowledge Engineering Tools and Platforms

### 11.1 Modeling and Editing Tools

- **Protégé:** open-source ontology editor; the standard tool for OWL ontology development [ESTABLISHED].
- **TopBraid Composer:** commercial ontology IDE with SPARQL, SHACL, and rule support [ESTABLISHED].
- **WebProtégé:** collaborative ontology editing [ESTABLISHED].
- **KG construction platforms:** Diffbot, Amazon Neptune, Stardog, GraphDB — automated extraction and management [ESTABLISHED].
- **Rule engines:** Drools, IBM ODM — production rule execution for expert-system-like applications [ESTABLISHED].

### 11.2 Validation and Testing

Knowledge bases require validation: consistency checking (description logic reasoners like HermiT, Pellet), constraint validation (SHACL), competency question testing, and regression testing on updates [ESTABLISHED]. Tools automate parts of this; expert review remains essential [ESTABLISHED].

## 12. KM Metrics and Success Measurement

### 12.1 Measurement Challenges

KM measurement is notoriously difficult because benefits are diffuse, delayed, and confounded [ESTABLISHED]. Knowledge contribution doesn't correlate linearly with performance; repositories may be heavily used without improving outcomes; and causal attribution is nearly impossible in complex organizations [ESTABLISHED].

### 12.2 Practical Metrics

Despite measurement challenges, organizations track: usage metrics (repository searches, document views, contribution rates), process metrics (time-to-find-information, expertise location success, onboarding time), and outcome metrics (defect rates, customer satisfaction, innovation rates, decision quality) [ESTABLISHED]. Leading indicators (activity) predict lagging indicators (outcomes); balanced scorecards combine both [CONTESTED].

### 12.3 ROI and Value Demonstration

Demonstrating KM ROI requires connecting knowledge activities to business outcomes: reduced training time, faster problem resolution, fewer repeated mistakes, better decisions [ESTABLISHED]. Case studies and pilot projects provide evidence; rigorous measurement is rare [ESTABLISHED]. The business case for KM often rests on risk mitigation (preserving critical knowledge) rather than measurable returns [ESTABLISHED].

## 13. A Worked Example: An Ontology-Engineering Sprint for a Clinical Trials Unit

Sections 6 and 10 described knowledge engineering methods; this section runs one end-to-end: a pharmaceutical clinical-operations unit spends six weeks building a lightweight ontology to unify protocol-amendment tracking across three legacy systems [ESTABLISHED].

### 13.1 Scope control — the hardest part

The unit's need sounds unbounded: "connect everything about trials." The engineering discipline is scope reduction, and the method is competency questions: before modeling anything, the team writes 20–30 questions the ontology must answer, phrased as a domain expert would ask them — "Which amendments affect the primary endpoint of trial X?", "Which sites are non-compliant with the current protocol version?" [ESTABLISHED]. Anything not required to answer a competency question is out of scope; this single discipline typically cuts proposed scope by half and is the difference between a six-week sprint and a failed two-year project [ESTABLISHED].

The resulting scope is deliberately modest: ~60 classes (Trial, ProtocolVersion, Amendment, Endpoint, Site, PatientCohort, Milestone), ~90 properties, and ~15 relationships — an ontology small enough to review in a meeting, which is a feature, not a limitation [ESTABLISHED].

### 13.2 Method: modular, iterative, expert-driven

The team uses a lightweight ontology-development method (METHONTOLOGY-inspired but stripped to essentials): (1) enumerate terms from the competency questions and existing system glossaries; (2) build a starter TBox in an editor (Protégé or a simpler tool for mixed-expertise teams); (3) populate a small ABox — 10–15 real trials with their actual amendment histories — because ontologies validated only against toy examples fail on real data [ESTABLISHED].

The key social engineering: two clinical operations experts and one data engineer co-edit the ontology in weekly 90-minute sessions. Experts own semantics ("this amendment type supersedes, not modifies"), engineers own formalization; the editor's reasoner (HermiT or a lighter consistency checker) is run after every session to catch unsatisfiable classes and missing domain/range declarations early [ESTABLISHED]. Versioning is handled with simple dated exports plus a changelog — ontology governance at this scale does not need OWL API machinery [EMERGING].

### 13.3 Integration: ontology as contract, not as database

The critical architectural decision: the ontology is *not* the system of record. Trial data stays in the legacy systems; the ontology provides a shared semantic layer — a canonical vocabulary and relationship model — that integration code and queries map onto [ESTABLISHED]. Concretely, each legacy system gets a mapping layer (R2RML-style or hand-coded ETL) translating its schema to ontology terms; the payoff is that cross-system queries are written once against the ontology instead of once per pair of systems (with *n* systems, pairwise mappings grow quadratically, ontology-mediated mappings grow linearly) [ESTABLISHED].

A competency question becomes a test: "list endpoints affected by amendments ratified after the last protocol version at each site" is encoded as a SPARQL query over the mapped data; the team maintains a suite of ~15 such queries as regression tests, so ontology changes that break real questions are caught [ESTABLISHED].

### 13.4 Results, costs, and lessons

After six weeks the unit can answer the competency questions across all three systems in minutes rather than days of manual reconciliation; two integrations that were previously "impossible" (a vendor system with no API, reconciled via CSV) became tractable because CSV columns map to ontology terms as easily as database fields [ESTABLISHED]. Costs were real: roughly 240 expert-hours plus engineering time, and the ontology demands maintenance — every new amendment type or system field requires a mapping review; governance assigns a part-time ontology steward [ESTABLISHED].

Lessons generalize: ontology engineering succeeds when treated as a *bounded translation project* — competency questions define scope, mappings define integration, and the ontology is infrastructure for interoperability rather than an end in itself. Chapter 86 covers the organizational KM context; Chapter 104 treats how such knowledge artifacts feed AI systems that must not hallucinate over them [ESTABLISHED].

### 13.5 Generalizing: when ontology engineering fails, and cheaper alternatives

The sprint succeeded because the scope was small and the experts were available; the same method fails predictably elsewhere. **Ontology inflation**: teams model the organization rather than the question — hundreds of classes describing reporting lines and org charts that no competency question requires; the competency-question discipline exists precisely because unbounded modeling is the field's dominant failure mode [ESTABLISHED]. **Expert bottleneck**: the method requires sustained expert time; where experts are scarce or disengaged, the ontology encodes the engineers' guesses about domain semantics — technically valid OWL that is semantically wrong, worse than no ontology because it launders guesses as structure [ESTABLISHED]. **Maintenance neglect**: ontologies decay as domains evolve; without a steward and a change process, the semantic layer becomes a second legacy system that integration code depends on and nobody dares modify [ESTABLISHED].

The pragmatic middle path, increasingly common, skips formal ontology entirely: a **controlled vocabulary plus property graph** (or even well-governed relational schema) captures most interoperability value at a fraction of the cost — the quadratic-to-linear mapping argument of §13.3 holds for any shared canonical model, formal or not [EMERGING]. Formal OWL semantics earn their complexity when automated reasoning is genuinely needed (consistency checking, inference over constraints); for most enterprise integration, SKOS vocabularies and simple typed relationships suffice [CONTESTED boundary]. The example's durable lesson: knowledge engineering is a *translation discipline* — its value is in forcing explicit agreement about what things mean across systems, and that value is largely independent of the formalism chosen [ESTABLISHED].

### 13.6 A pragmatic adoption ladder for knowledge engineering

Organizations should climb this ladder deliberately rather than attempting the top rung first. **Rung 1 — shared vocabulary**: a controlled glossary of domain terms with definitions, owned by a steward, used in documentation and metadata — captures agreement about *words* without any formal machinery [ESTABLISHED]. **Rung 2 — typed relationships**: a property graph or well-designed relational schema expressing the key relationships (trial–amendment–endpoint–site) — captures structure sufficient for integration queries without OWL semantics [ESTABLISHED]. **Rung 3 — competency-question queries**: the ~15 test queries written against the model, maintained as regression tests — this is where the engineering payoff materializes regardless of formalism [ESTABLISHED]. **Rung 4 — formal ontology**: OWL semantics, reasoners, inference — justified only when automated reasoning (consistency checking, constraint inference, complex query answering) is genuinely required, which is rarer than ontology vendors suggest [CONTESTED].

The sprint's deepest lesson is that knowledge engineering's bottleneck is never the tooling — Protégé and successors are mature — but the *organizational capacity for semantic agreement*: getting three teams to accept a shared definition of "protocol version" or "amendment type" is a political and cognitive problem that no editor solves [ESTABLISHED]. Teams that buy ontology software expecting it to produce semantic agreement are purchasing the illusion of progress; the competency-question method works because it forces the agreement conversations to happen in concrete, answerable terms [ESTABLISHED]. This is why Chapter 86's KM foundations — culture, communities, incentives — are prerequisites, not complements, to the engineering described here [ESTABLISHED].

### 13.7 Closing note: the sprint as a repeatable pattern

The clinical-trials sprint is deliberately modest — 60 classes, six weeks, three legacy systems — because knowledge engineering's failure mode is ambition, not incapacity. The repeatable pattern for any organization is: write competency questions before modeling, build the smallest ontology that answers them, integrate via mappings rather than migration, test with the questions as regression suite, and staff a part-time steward before launch rather than after decay sets in [ESTABLISHED]. Teams that follow this pattern consistently report that the ontology's value is not the formal artifact but the *shared understanding it forces into the open* — disagreements about what "amendment" or "endpoint" means surface during modeling and get resolved, which is worth more than the query capability alone [ESTABLISHED]. The chapter's earlier sections on KM metrics (§12) supply the measurement layer; this example supplies the method; together they describe knowledge engineering as what it actually is — applied epistemology with a project plan [ESTABLISHED].

## 14. Limitations and Open Problems

1. **Tacit knowledge capture** remains unsolved; technology helps but doesn't replace apprenticeship [ESTABLISHED].
2. **Knowledge maintenance** is chronically underfunded; repositories decay [ESTABLISHED].
3. **Incentive misalignment:** contributors don't benefit from others' reuse; hoarding persists [ESTABLISHED].
4. **AI hallucination risk:** LLM-generated "knowledge" may be plausible but wrong; verification infrastructure is immature [EMERGING].
5. **Privacy and surveillance:** KM systems can enable monitoring of employee knowledge work, chilling contribution [EMERGING].
6. **Cross-organizational sharing:** competitive dynamics and IP concerns limit inter-firm KM; consortia and pre-competitive collaboration are partial solutions [CONTESTED].

## 15. Conclusion and Synthesis

KM systems provide the technical infrastructure for organizational knowledge; knowledge engineering provides the methods for formalizing knowledge for computation. The expert-systems era taught that hand-crafted knowledge doesn't scale; the LLM era offers new tools for extraction and access but faces the same fundamental challenge: knowledge is only valuable if it's accurate, current, trusted, and actually used. The social and cultural dimensions (Chapter 86) remain as important as the technical ones — a theme developed in the knowledge lifecycle (Chapter 90; AIIS-18-090).

## Cross-References

- Chapter 86 (KM Foundations; AIIS-18-086) — explicit/tacit knowledge, SECI model
- Chapter 88 (Digital Libraries; AIIS-18-088) — repositories and preservation
- Chapter 89 (Archives, Records, Scientific Info Infra; AIIS-18-089) — records and scientific knowledge infrastructure
- Chapter 90 (Knowledge Lifecycle; AIIS-18-090) — lifecycle synthesis
- Chapter 47 (Ontologies and Semantic Web; AIIS-09-047) — formal knowledge representation
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — structured organizational knowledge
- Chapter 80 (Conversational and Generative Search; AIIS-16-080) — AI-mediated knowledge access
- Division 3 (Classical and Symbolic AI; AIIS-03-*) — expert systems and rule-based systems
- Division 4 (Machine Learning; AIIS-04-*) — learned knowledge acquisition

## References / Further Reading

- Feigenbaum, E. A. (1981). Knowledge engineering for medical applications. *Annals of the New York Academy of Sciences*, 376.
- Buchanan, B. G., & Shortliffe, E. H. (Eds.). (1984). *Rule-Based Expert Systems: The MYCIN Experiments*. Addison-Wesley.
- Barr, A., & Feigenbaum, E. A. (Eds.). *The Handbook of Artificial Intelligence* (multiple volumes). HeurisTech/William Kaufmann.
- Studer, R., Benjamins, V. R., & Fensel, D. (1998). Knowledge engineering: Principles and methods. *Data & Knowledge Engineering*, 25(1–2).
- Uschold, M., & Gruninger, M. (1996). Ontologies: Principles, methods and applications. *Knowledge Engineering Review*, 11(2).
- McGuinness, D. L., & van Harmelen, F. (2004). OWL web ontology language overview. W3C Recommendation.
- Noy, N. F., & McGuinness, D. L. (2001). *Ontology Development 101*. Stanford Knowledge Systems Lab.
- Lenat, D., & Guha, R. V. (1990). *Building Large Knowledge-Based Systems*. Addison-Wesley — Cyc.
- Hislop, D. (2018). *Knowledge Management in Organizations* (4th ed.). Oxford University Press.
- Marquardt, M. J. (1996). *Building the Learning Organization*. McGraw-Hill.
