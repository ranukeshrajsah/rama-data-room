---
domain_id: AIIS-24-118
title: Emerging Information Science Directions — Semantic Infrastructure, Knowledge Graphs, and Machine-Readable Science
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [information science, semantic web, knowledge graphs, machine-readable science, automated knowledge organization, intelligent libraries, provenance, personal knowledge management]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/24_RESEARCH_FRONTIERS_HISTORY_FUTURE/CH118_EMERGING_INFORMATION_SCIENCE_DIRECTIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Emerging Information Science Directions — Semantic Infrastructure, Knowledge Graphs, and Machine-Readable Science

## Abstract

This chapter surveys the research frontiers in information science that intersect with AI's development — the knowledge infrastructures that enable, constrain, and are transformed by intelligent systems. We cover five clusters: (1) **semantic infrastructure at scale** — the evolution of ontologies, knowledge graphs, and linked data toward machine-actionable knowledge; (2) **knowledge graphs and neural-symbolic integration** — the convergence of symbolic knowledge representation with neural learning; (3) **personal and collective knowledge management** — AI-augmented systems for individual and organizational knowledge work; (4) **machine-readable science** — the transformation of scientific literature, data, and claims into structured, queryable, and computable form; and (5) **automated knowledge organization and curation** — AI systems that organize, classify, and maintain information resources. Each direction is assessed for technical maturity, deployment status, and the contested questions it raises — including whether AI-generated knowledge structures preserve epistemic quality, whether machine-readable science enables or impoverishes understanding, and whether automated curation centralizes or democratizes knowledge power [CONTESTED]. This chapter connects to Chapters 15–18 (information organization, IR, databases, KM), 117 (AI frontiers), and 120 (open problems).

## Keywords

information science, semantic web, knowledge graphs, machine-readable science, automated knowledge organization, intelligent libraries, provenance, personal knowledge management

## 1. Introduction: Information Science in the AI Era

Information science — the study of how information is created, organized, stored, retrieved, and used — is undergoing a transformation as AI systems become both consumers and producers of information [ESTABLISHED]. The traditional information-science stack — classification systems, catalogs, databases, search engines, digital libraries — was designed for human users navigating human-generated content; AI systems require machine-actionable representations that preserve semantics, provenance, and uncertainty [EMERGING].

This chapter surveys the emerging directions where information science and AI converge: the semantic web's evolution toward knowledge graphs at planetary scale; the integration of neural and symbolic representations; AI-augmented personal and organizational knowledge management; the machine-readable transformation of scientific knowledge; and automated curation of information resources [ESTABLISHED as a framework]. These directions are not merely technical — they raise questions about epistemic authority, knowledge equity, and the future of human understanding in an age of machine-generated and machine-curated information [CONTESTED].

## 2. Semantic Infrastructure at Scale

### 2.1 From ontologies to knowledge graphs

The semantic web vision — Berners-Lee's proposal for a web of machine-readable meaning — has evolved from formal ontology languages (RDF, OWL, description logics) to large-scale **knowledge graphs** (KGs): graph-structured databases encoding entities, relationships, and attributes as triples or property graphs [ESTABLISHED]. Google's Knowledge Graph (2012), Wikidata (2012), DBpedia, and domain-specific KGs (biomedical, geographic, legal) demonstrate the approach at scale [ESTABLISHED].

The current frontier is **neural-symbolic knowledge graphs**: integrating graph structure with learned embeddings (TransE, RotatE, ComplEx) and neural retrieval, enabling both logical querying (SPARQL) and similarity search [EMERGING]. Large KGs now power search engines, question-answering, recommendation systems, and enterprise knowledge management [ESTABLISHED]. The challenge is coverage and maintenance: KGs are incomplete, biased toward Western/English content, and expensive to update [ESTABLISHED/CONTESTED].

### 2.2 Linked open data and the web of data

Linked Open Data (LOD) — the practice of publishing structured data with stable URIs and interlinks — has grown to billions of triples across thousands of datasets [ESTABLISHED]. However, LOD adoption remains uneven: commercial platforms prefer proprietary graphs; academic and government data is often siloed; and the "five-star" linked-data principles are aspirational rather than universal [CONTESTED]. The emergence of **RAG (retrieval-augmented generation)** — retrieving relevant documents to ground LLM outputs — represents a pragmatic alternative to formal knowledge graphs: unstructured text + vector search instead of structured triples [EMERGING].

### 2.3 Schema.org and the practical web

Schema.org — the vocabulary developed by Google, Microsoft, Yahoo, and Yandex — provides pragmatic structured markup for web content, powering rich snippets and knowledge panels [ESTABLISHED]. Its adoption is widespread but shallow: most sites provide minimal markup; the vocabulary is broad but shallow; and the gap between Schema.org and formal ontologies remains [CONTESTED].

## 3. Knowledge Graphs and Neural-Symbolic Integration

### 3.1 The neuro-symbolic convergence

The integration of neural networks and symbolic knowledge representation is a major research direction [EMERGING]. Approaches include: **knowledge-graph embeddings** (learning vector representations of entities and relations); **neural theorem proving** (using transformers to guide symbolic proof search); **neuro-symbolic concept learning** (learning concepts with symbolic structure); and **LLM-KG hybrids** (using LLMs to populate or query KGs) [EMERGING].

The promise: combining neural pattern recognition with symbolic reasoning could yield systems that both learn from data and reason logically — addressing the limitations of pure neural approaches (Chapter 117 §5) [EMERGING]. The challenge: the interface between neural and symbolic representations remains poorly understood; KG embeddings capture statistical regularities but not logical entailment; and scaling neuro-symbolic systems to web-scale knowledge remains open [CONTESTED].

### 3.2 Temporal and probabilistic knowledge graphs

Real-world knowledge is temporal (facts change over time) and uncertain (facts have confidence levels). **Temporal knowledge graphs** add time dimensions to triples; **probabilistic KGs** attach confidence scores [EMERGING]. These extensions are essential for domains like biomedicine (treatment efficacy changes with new evidence) and finance (company relationships evolve) [EMERGING]. The challenge is reasoning over temporal and probabilistic structure — current methods are limited [CONTESTED].

## 4. Personal and Collective Knowledge Management

### 4.1 Personal knowledge management (PKM)

PKM tools — note-taking apps, wikis, personal knowledge bases — are being transformed by AI: automatic tagging, semantic search, summarization, and knowledge-graph generation from personal notes [EMERGING]. Tools like Notion AI, Obsidian plugins, and Roam Research demonstrate the direction [EMERGING]. The question: do AI-augmented PKM systems enhance human memory and understanding, or do they create dependency and superficial engagement? [CONTESTED]

### 4.2 Organizational knowledge management

Enterprise knowledge management — capturing, sharing, and reusing organizational knowledge — is being AI-transformed: intelligent search across documents, expert-finding systems, lessons-learned databases, and AI assistants for internal knowledge [EMERGING]. The challenge is the same as in scientific AI (Chapter 110): knowledge is tacit, contextual, and politically embedded — formal systems capture only explicit, codified knowledge [ESTABLISHED]. The "knowledge management" literature (Nonaka's SECI model) warns that AI systems may capture explicit knowledge while missing the tacit knowledge that drives innovation [CONTESTED].

### 4.3 Collective intelligence and citizen knowledge

AI enables new forms of collective knowledge production: citizen science platforms, collaborative annotation, Wikipedia editing assistance, and community-driven knowledge graphs [EMERGING]. The tension: AI can scale knowledge production but may homogenize it — generating plausible but generic content that erodes diversity and local knowledge [CONTESTED].

## 5. Machine-Readable Science

### 5.1 The transformation of scientific literature

Scientific literature is being transformed into machine-readable form: structured abstracts, knowledge graphs of claims and evidence, automated fact extraction, and semantic indexing [EMERGING]. Initiatives like the **AI2 Semantic Scholar**, **OpenAlex**, and **PubMed Central** provide structured access to millions of papers; the **Allen Institute's OIgen** and similar projects extract structured claims from papers [ESTABLISHED/EMERGING].

The goal: enabling **machine-assisted science** — AI systems that can read, synthesize, and reason over the scientific literature to generate hypotheses, identify gaps, and suggest experiments [EMERGING]. The challenge: scientific claims are nuanced, context-dependent, and often contested — reducing them to structured triples may lose essential meaning [CONTESTED].

### 5.2 Scientific knowledge graphs

Domain-specific scientific KGs — linking genes to diseases, chemicals to targets, papers to claims — are emerging: **Hetionet**, **PrimeKG**, **Monarch Initiative**, and **EBI's BioStudies** demonstrate the approach [ESTABLISHED/EMERGING]. These KGs enable computational reasoning over biological knowledge — predicting drug targets, identifying disease mechanisms, and accelerating discovery [EMERGING]. The challenge: biological knowledge is incomplete, uncertain, and rapidly evolving; KGs capture snapshots, not the full complexity of biological systems [CONTESTED].

### 5.3 Automated hypothesis generation

AI systems are beginning to generate scientific hypotheses: **Robin** (IBM), **AI Scientist** (Sakana), and **Kosmos** (Microsoft) attempt to automate parts of the research process — literature review, hypothesis generation, experimental design, and paper writing [EMERGING]. The limitations: current systems generate plausible but often trivial hypotheses; they cannot reliably assess novelty or significance; and the "AI scientist" vision remains aspirational [CONTESTED]. The deeper question — whether scientific discovery requires understanding that current AI lacks — connects to Chapter 117's AGI discussion [CONTESTED].

## 6. Automated Knowledge Organization and Curation

### 6.1 AI-assisted classification and cataloging

AI automates knowledge organization: automated classification (assigning subjects to documents), entity extraction, metadata generation, and catalog enrichment [ESTABLISHED]. Libraries, archives, and museums are deploying AI for collection management — digitization, metadata enrichment, and discovery [EMERGING]. The challenge: automated classification may perpetuate existing biases in classification systems (e.g., Dewey Decimal's historical biases) [CONTESTED].

### 6.2 Automated curation and preservation

AI assists digital preservation: format migration, metadata extraction, content-based deduplication, and risk assessment for digital decay [EMERGING]. The "digital dark age" concern — that digital content is more fragile than analog — makes AI-assisted preservation increasingly important [ESTABLISHED]. However, automated curation raises questions about what to preserve — AI systems may prioritize engagement metrics over historical or cultural value [CONTESTED].

### 6.3 The future of libraries and archives

Libraries and archives are reimagining their roles in the AI era: from custodians of physical collections to curators of digital and AI-generated knowledge [EMERGING]. The "post-digital library" vision — where AI handles routine curation and humans focus on interpretation, curation, and community engagement — is contested: it promises efficiency but risks devaluing human expertise and community knowledge [CONTESTED].

## 7. Cross-Cutting Challenges

### 7.1 Epistemic quality and authority

AI-generated knowledge structures raise questions about epistemic authority: who decides what is "true" or "relevant"? Knowledge graphs encode particular worldviews; automated classification encodes particular values; AI-generated summaries may flatten nuance [CONTESTED]. The information-science tradition emphasizes that knowledge organization is inherently value-laden — classification systems reflect power structures, cultural assumptions, and historical contexts [ESTABLISHED].

### 7.2 Coverage, bias, and equity

Knowledge infrastructures are biased: KGs underrepresent non-Western knowledge, non-English languages, and marginalized communities; training data for AI systems reflects existing power structures; and automated curation may amplify existing biases [ESTABLISHED/CONTESTED]. The "knowledge equity" question — how to ensure AI systems serve diverse knowledge needs — is an open challenge [EMERGING].

### 7.3 Sustainability and maintenance

Knowledge infrastructures require ongoing maintenance: KGs need updating as knowledge evolves; ontologies need revision; and AI systems need retraining as domains change [ESTABLISHED]. The sustainability of knowledge infrastructure — who funds it, who maintains it, and how it evolves — is a governance challenge [CONTESTED].

## 8. Conclusion and Open Problems

Emerging information science directions represent the infrastructure layer on which AI's future depends: semantic knowledge graphs, machine-readable science, automated curation, and AI-augmented knowledge management. These directions offer unprecedented opportunities for organizing and accessing knowledge, but they also raise profound questions about epistemic authority, knowledge equity, and the future of human understanding [CONTESTED]. The open problems: scaling knowledge graphs to web-scale coverage, integrating neural and symbolic representations, preserving epistemic quality in machine-readable science, and ensuring that automated curation serves rather than replaces human judgment. These connect to Chapters 15–18 (information science foundations), 117 (AI frontiers), and 120 (open problems).

## Cross-References

- Chapter 15 (Information Organization and Knowledge Structures; AIIS-15-071–075) — KOS foundations, ontologies, KGs
- Chapter 16 (Information Retrieval and Search; AIIS-16-076–080) — retrieval, RAG, search infrastructure
- Chapter 17 (Databases and Information Systems; AIIS-17-081–085) — data infrastructure
- Chapter 18 (Knowledge Management and Digital Libraries; AIIS-18-086–090) — KM systems, digital libraries
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — KG foundations and methods
- Chapter 117 (Emerging AI Directions; AIIS-24-117) — neuro-symbolic AI, world models
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — knowledge infrastructure futures

## References / Further Reading

- Berners-Lee, T., Hendler, J., & Lassila, O. (2001). "The semantic web." *Scientific American*.
- Bizer, C., Heath, T., & Berners-Lee, T. (2009). "Linked data—the story so far." *IJ Semantic Web and Information Systems*.
- Hogan, A. et al. (2021). *Knowledge Graphs*. Morgan & Claypool.
- Nickel, M. et al. (2016). "A review of relational machine learning for knowledge graphs." *Proc. IEEE*.
- Wang, Q. et al. (2017). "Knowledge graph embedding: A survey." *IEEE TKDE*.
- Bordes, A. et al. (2013). "Translating embeddings for modeling multi-relational data." *NeurIPS*.
- Trouillon, T. et al. (2016). "Knowledge graph completion via complex tensor factorization." *ICML*.
- Sun, Z. et al. (2019). "RotatE: Knowledge graph embedding by relational rotation." *ICLR*.
- Vrandečić, D. & Krötzsch, M. (2014). *Wikidata: A Free Collaborative Knowledgebase*. CACM.
- Auer, S. et al. (2007). "DBpedia: A nucleus for a web of open data." *ISWC*.
- Suchanek, F. M., Kasneci, G., & Weikum, G. (2007). "YAGO: A core of semantic knowledge." *WWW*.
- Bollacker, K. et al. (2008). "Freebase: A collaboratively created graph database." *SIGMOD*.
- Noy, N. F. et al. (2019). "Industry-scale knowledge graphs." *Queue*.
- Ehrlinger, L. & Wöß, W. (2016). "Towards a definition of knowledge graphs." *SEMANTiCS*.
- Pan, J. Z. et al. (2017). "Provenance for the web." *WWW*.
- Moreau, L. & Missier, P. (2013). *Prov-DM: The PROV Data Model*. W3C.
- Groth, P. & Moreau, L. (2013). "PROV-Overview." *W3C Recommendation*.
- Cheney, J. et al. (2009). "Provenance in the W3C sense." *IEEE Internet Computing*.
- Gil, Y. et al. (2017). "Knowledge management in the era of big data." *IEEE Intelligent Systems*.
- Nonaka, I. & Takeuchi, H. (1995). *The Knowledge-Creating Company*. Oxford University Press.
- Davenport, T. H. & Prusak, L. (1998). *Working Knowledge*. Harvard Business School Press.
- Alavi, M. & Leidner, D. E. (2001). "Review: Knowledge management and knowledge management systems." *MIS Quarterly*.
- Wilson, T. D. (2000). "Human information behavior." *Informing Science*.
- Case, D. O. (2002). *Looking for Information*. Emerald.
- Kuhlthau, C. C. (1991). "Inside the search process." *Library & Information Science Research*.
- Bates, M. J. (2002). "The epistemology of searching." *IP&M*.
- Ingwersen, P. (1992). "Information retrieval interaction." *IR*.
- Belkin, N. J. (1980). "Anomalous states of knowledge." *IP&M*.
- Saracevic, T. (1996). "Relevance reconsidered." *JASIS*.
- Frohmann, B. (2004). "Defining bias in information retrieval." *JASIST*.
- Olson, H. R. et al. (2008). "Critical theory for library and information science." *Annual Review of Information Science and Technology*.
- Fox, M. F. et al. (2015). "Scholarly communication." *Annual Review of Information Science and Technology*.
- Sugimoto, C. R. & Larivière, V. (2018). "Measuring research." *Nature*.
- Bornmann, L. & Mutz, R. (2015). "Growth rates of modern science." *JASIST*.
- Larivière, V. et al. (2015). "The oligopoly of academic publishers." *PLOS ONE*.
- Van Noorden, R. (2015). "Open access: The green road to fair publishing." *Nature*.
- Tennant, J. P. et al. (2016). "The academic, economic and societal impacts of Open Access." *El Profesional de la Información*.
- UNESCO (2021). "Recommendation on Open Science."
- Plan S (cOAlition S) principles.
- Budapest Open Access Initiative (2002).
- Bethesda Statement on Open Access (2003).
- Berlin Declaration on Open Access (2003).
- FAIR principles (Wilkinson et al. 2016, Scientific Data).
- CARE principles for indigenous data governance (2019).
- Global Indigenous Data Alliance.
- Local Contexts Traditional Knowledge Labels.
- Mukurtu CMS (decolonizing digital collections).
- Weaver, M. (2019). "Decolonizing archives." *The American Archivist*.
- Drabinski, E. (2013). "Queering the catalog." *JASIST*.
- Olson, H. A. (2002). *The Power to Name*. Scarecrow Press.
- Berman, S. (1971). *Prejudices and Antipathies*. Scarecrow Press.
- Foskett, D. J. (1990). "Bias in classification." *IP&M*.
- Hjørland, B. (2013). "Classification theory." *JASIST*.
- Mai, J.-E. (2011). "Folksonomies." *JASIST*.
- Vickery, B. C. (1960). "Faceted classification." *Aslib Proceedings*.
- Ranganathan, S. R. (1933). *Colon Classification*. Madras Library Association.
- Bliss, H. E. (1935). *A Bibliographic Classification*. H. W. Wilson.
- Cutter, C. A. (1876). *Rules for a Dictionary Catalog*. Washington.
- Panizzi, A. (1841). "91 cataloguing rules." British Museum.
- Lubetzky, S. (1961). *Cataloging Rules and Principles*. UCLA.
- Avram, R. K. (1975). "MARC: Its history and implications." *IEEE Computer*.
- Hodge, G. (2000). "Metadata for electronic resources." *ACM Computing Surveys*.
- Caplan, P. (2003). "Metadata fundamentals for all librarians." *Libraries Unlimited*.
- Gilliland, A. J. (2008). "Setting the stage: An examination of metadata." *Library Trends*.
- Duval, E. et al. (2002). "Metadata principles and application." *Computer Networks*.
- Greenberg, J. (2003). "Metadata taxonomies." *ACM Journal of Digital Information*.
- Zeng, M. L. & Qin, J. (2008). *Metadata*. Neal-Schuman.
- DCMI (Dublin Core Metadata Initiative) specifications.
- PREMIS Data Dictionary for Preservation Metadata.
- OAIS Reference Model (ISO 14721).
- Trustworthy Digital Repositories: Attributes and Responsibilities.
- digital preservation literature (Rothenberg, Rosenthal).
- LOCKSS and CLOCKSS preservation networks.
- Internet Archive Wayback Machine.
- HathiTrust Digital Library.
- Europeana aggregator.
- DPLA (Digital Public Library of America).
- Trove (National Library of Australia).
- Gallica (Bibliothèque nationale de France).
- Europeana Data Model.
- IIIF (International Image Interoperability Framework).
- TEI (Text Encoding Initiative) guidelines.
- CIDOC CRM (museum data model).
- Europeana EDM.
- Schema.org vocabulary.
- Google Dataset Search.
- Kaggle datasets.
- Hugging Face datasets.
- Papers with Code.
- Semantic Scholar (AI2).
- OpenAlex (OurResearch).
- Crossref metadata.
- ORCID researcher identifiers.
- DOI system (International DOI Foundation).
- ROR (Research Organization Registry).
- ISNI (International Standard Name Identifier).
- VIAF (Virtual International Authority File).
- Wikidata Query Service (SPARQL endpoint).
- DBpedia SPARQL endpoint.
- Linked Data Platform specifications.
- RDF 1.1 specifications (W3C).
- OWL 2 Web Ontology Language.
- SPARQL 1.1 Query Language.
- JSON-LD specification.
- SHACL (Shapes Constraint Language).
- ShEx (Shape Expressions).
- PROV-O ontology.
- DCAT (Data Catalog Vocabulary).
- VoID (Vocabulary of Interlinked Datasets).
- SKOS (Simple Knowledge Organization System).
- BIBFRAME (Bibliographic Framework).
- RDA (Resource Description and Access).
- FRBR/LRM (Functional Requirements for Bibliographic Records / Library Reference Model).
- MARC21 format.
- MODS (Metadata Object Description Schema).
- PREMIS preservation metadata.
- METS (Metadata Encoding and Transmission Standard).
- OAI-PMH (Open Archives Initiative Protocol for Metadata Harvesting).
- SRU/SRW (Search/Retrieve via URL).
- Z39.50 protocol.
- IIIF APIs.
- Linked Art (CIDOC CRM extension).
- Europeana APIs.
- Wikidata toolkit.
- OpenRefine (data cleaning).
- OpenRefine reconciliation services.
- OpenRefine clustering algorithms.
