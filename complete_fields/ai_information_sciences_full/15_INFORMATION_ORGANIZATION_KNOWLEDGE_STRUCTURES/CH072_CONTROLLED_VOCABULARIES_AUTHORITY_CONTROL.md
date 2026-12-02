---
domain_id: AIIS-15-072
title: Controlled Vocabularies, Thesauri, and Authority Control
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div12-15
keywords: [controlled vocabulary, thesaurus, authority file, synonym control, BT/NT/RT, preferred term, USE/UF, scope note, indexing language, vocabulary mapping]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/15_INFORMATION_ORGANIZATION_KNOWLEDGE_STRUCTURES/CH072_CONTROLLED_VOCABULARIES_AUTHORITY_CONTROL.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Controlled Vocabularies, Thesauri, and Authority Control

## Abstract

Controlled vocabularies are the working vocabulary of information organization: finite, governed lists of terms that constrain indexing and retrieval to ensure consistency. This chapter covers the three main types — subject heading lists (LCSH, FAST), thesauri (with their semantic relations: Broader Term/NT, Narrower Term/BT, Related Term/RT, Use/UF), and authority files (names, titles, subjects) — and the operational machinery that keeps them consistent: scope notes, term selection rules, reference structures, and maintenance workflows. It presents the formal structure of a thesaurus as a directed graph of concept nodes with typed edges, the difference between pre-coordinated subject headings and post-coordinated thesaurus terms, and the vocabulary-mapping problem (crosswalks between vocabularies). The chapter also addresses the tension between controlled and uncontrolled vocabulary in the web era: folksonomies offer coverage and currency but lack control; machine learning offers scale but lacks governance. The unifying theme is that vocabulary control is not pedantry but infrastructure — the difference between a library where "automobile" and "car" retrieve the same books and one where they do not.

## Keywords

controlled vocabulary, thesaurus, authority file, synonym control, BT/NT/RT, preferred term, USE/UF, scope note, indexing language, vocabulary mapping, LCSH, FAST

## 1. Why Control Vocabulary at All

### 1.1 The synonym problem

Natural language is redundant: many words denote the same concept ("automobile," "car," "vehicle," "motorcar"), and many words are ambiguous ("bank" — financial institution or river edge). Uncontrolled indexing — letting catalogers or users assign whatever term comes to mind — produces retrieval failure: a search for "automobile" misses documents indexed under "car" [ESTABLISHED]. Controlled vocabularies solve this by mandating a single *preferred term* for each concept and providing *references* from variants:

- **USE / UF** (Use / Used For): "automobile USE car" means the preferred term is "automobile" and "car" is a non-preferred variant. Indexers are instructed to use "automobile"; users searching "car" are directed to "automobile" via a see-reference [ESTABLISHED].
- This is *synonym control* — the core function of a controlled vocabulary [ESTABLISHED].

### 1.2 The ambiguity problem

Controlled vocabularies also disambiguate homographs: "bass" (fish vs. instrument) gets separate headings with scope notes clarifying each sense. Scope notes (SN) define the boundaries of a term's application — when to use it and when not to — which is essential for consistent indexing [ESTABLISHED].

### 1.3 Vocabulary vs. classification

A controlled vocabulary controls *terms* (what to call things); a classification scheme controls *structure* (where things belong in a hierarchy). Thesauri occupy a middle ground: they control terms but also encode hierarchical (BT/NT) and associative (RT) relations [ESTABLISHED]. The distinction matters because a vocabulary can be flat (an authority file) or richly structured (a full thesaurus) while still controlling synonyms [ESTABLISHED].

## 2. Types of Controlled Vocabularies

### 2.1 Subject heading lists

Subject heading lists are pre-coordinated, enumerative vocabularies where each heading may combine multiple concepts: LCSH (Library of Congress Subject Headings) strings like "World War, 1939–1945 — Causes" bundle topic and subdivision [ESTABLISHED]. LCSH is the dominant subject authority in North American libraries, with ~400,000 authorized headings maintained by the Library of Congress [ESTABLISHED]. Its strength is expressiveness (compound headings capture complex subjects); its weakness is rigidity — headings cannot be easily decomposed for post-coordinated search, and the subdivision system is complex [ESTABLISHED].

FAST (Faceted Application of Subject Terminology) is LC's response: a post-coordinated thesaurus derived from LCSH by decomposing headings into eight facets (Topical, Geographic, Chronological, Form, etc.) — offering LCSH's vocabulary with faceted flexibility [ESTABLISHED].

### 2.2 Thesauri

A thesaurus is a controlled vocabulary with explicit semantic relations between terms. The ANSI/NISO Z39.19 standard (2005) defines the structure [ESTABLISHED]:

- **BT** (Broader Term) / **NT** (Narrower Term): hierarchical relations — "fruit BT food," "apple NT fruit."
- **RT** (Related Term): associative relations — "apple RT orchard," "compute RT algorithm."
- **USE / UF**: synonym control.
- **SN** (Scope Note): definition and usage guidance.
- **CC** (Class Code): links to classification schemes.

Thesauri can be monolingual or multilingual (with equivalence relations across languages); they can be general (AGROVOC, OECD macrothesaurus) or domain-specific (MeSH for medicine, ERIC for education) [ESTABLISHED].

### 2.3 Authority files

Authority files control names and titles — personal names, corporate names, uniform titles, series titles — to ensure that "Shakespeare, William, 1564–1616" is always cited identically and that "The Holy Bible" refers to a single authorized form [ESTABLISHED]. They are the infrastructure of cataloging (Chapter 74): every bibliographic record points to authority records via control numbers [ESTABLISHED]. Authority control extends to subjects (LCSH is an authority file) and to identifiers (VIAF, ISNI, ORCID for persons; ROR for organizations) [ESTABLISHED].

### 2.4 Thesaurus construction and term selection

Building a thesaurus is a systematic process [ESTABLISHED]:

1. **Domain analysis**: identify the concepts that need representation — typically by analyzing existing documents, queries, and specialist literature.
2. **Term harvesting**: collect candidate terms from existing indexes, query logs, and subject headings.
3. **Normalization**: convert variants to preferred forms (singular/plural, word order, spelling).
4. **Relationship building**: establish BT/NT hierarchies and RT associations — the intellectually demanding step.
5. **Scope notes**: write definitions and usage guidance for ambiguous or contested terms.
6. **Testing and revision**: pilot with indexers, measure consistency, revise.

The process is iterative and never truly complete — vocabularies evolve with their domains [ESTABLISHED]. Machine assistance (term extraction, relationship suggestion) accelerates steps 2–4 but cannot replace steps 5–6's editorial judgment [EMERGING].

### 2.5 Authority control vs. vocabulary control

Authority control is the operational discipline of maintaining authorized forms — ensuring that "Twain, Mark" and "Twain, Samuel L." resolve to the same entity, or that "United States" and "U.S." are treated as equivalent [ESTABLISHED]. Vocabulary control is the broader intellectual activity of defining concepts and relationships; authority control is the operational enforcement of those definitions in records [ESTABLISHED]. A controlled vocabulary defines the terms; an authority file defines the entities; cataloging applies both [ESTABLISHED].

## 3. The Formal Structure of a Thesaurus

### 3.1 Thesaurus as a graph

A thesaurus can be modeled as a labeled directed graph $G = (V, E, \ell)$ where:

- $V$ is the set of *concepts* (each with a preferred term and optional non-preferred terms).
- $E \subseteq V \times V$ are semantic relations.
- $\ell: E \to \{BT, NT, RT, USE\}$ labels each edge with its relation type.

BT/NT form a forest (hierarchy) — each concept has at most one BT in a well-formed thesaurus (though polyhierarchy is permitted in some standards) [ESTABLISHED]. RT edges form an undirected graph of associations. USE/UF are term-level mappings within a concept, not concept-level relations [ESTABLISHED].

### 3.2 Term selection rules

A well-formed thesaurus obeys rules ensuring consistency [ESTABLISHED]:

- **Single preferred term**: exactly one term per concept is preferred; all others are UF.
- **Direct equivalence**: USE references should be direct (one hop) — avoid chains.
- **Hierarchical integrity**: BT must be broader (genus/species or whole/part), NT must be narrower; RT should be non-hierarchical.
- **No circularity**: A BT B implies B is not a BT of A.
- **Specificity**: terms should be as specific as needed but no more — avoid both over- and under-specificity.

Violations produce retrieval inconsistencies — e.g., a document indexed under a narrow term will not be found by a broad-term search unless the search expands via NT references (query expansion is a retrieval-side concern, Chapter 76) [ESTABLISHED].

### 3.3 Display vs. indexing

Thesauri serve two functions that are often conflated [ESTABLISHED]:

- **Indexing function**: guide indexers to consistent terms.
- **Retrieval function**: guide users from their vocabulary to the indexing vocabulary (see-references, broader/narrower expansion).

A thesaurus optimized for indexing may differ from one optimized for retrieval — e.g., a retrieval thesaurus may include more RT relations to support associative search, while an indexing thesaurus emphasizes BT/NT for consistency [EMERGING — the distinction is recognized but rarely formalized].

### 3.4 Multilingual and cross-lingual thesauri

Multilingual thesauri maintain equivalence relations across languages — the same concept has preferred terms in each language, linked by equivalence or translation relations [ESTABLISHED]. Major examples include the EU's EuroVoc (23 languages), AGROVOC (FAO, multiple languages), and the multilingual version of MeSH [ESTABLISHED]. Cross-lingual indexing is essential for international retrieval but introduces complexity: concepts may not translate cleanly, and cultural contexts differ — the "same" concept in two languages may carry different connotations [ESTABLISHED]. Machine translation and cross-lingual embeddings are increasingly used to assist vocabulary alignment, but human editorial control remains essential for accuracy [EMERGING].

## 4. Vocabulary Mapping and Interoperability

### 4.1 The mapping problem

Different communities use different vocabularies for the same concepts — MeSH (medicine) vs. LCSH (general) vs. AGROVOC (agriculture) vs. EuroVoc (EU policy). **Vocabulary mapping** aligns these: establishing equivalence (≈), broader/narrower, or related relations between terms across vocabularies [ESTABLISHED]. Crosswalks are the standard mechanism — tables or ontologies that map terms between schemes [ESTABLISHED, see also Chapter 73].

Challenges [ESTABLISHED]:

- **Granularity mismatch**: one term in vocabulary A may map to several in B (or vice versa) — "mental health" may map to multiple MeSH descriptors.
- **Cultural/linguistic variation**: concepts may not translate cleanly across languages or disciplines.
- **Dynamic vocabularies**: mappings must be maintained as vocabularies evolve — a governance problem, not just a technical one.

### 4.2 SKOS: the Semantic Web vocabulary for KOS

SKOS (Simple Knowledge Organization System) is the W3C standard for representing thesauri, classification schemes, and taxonomies in RDF [ESTABLISHED]. It provides properties — `skos:broader`, `skos:narrower`, `skos:related`, `skos:prefLabel`, `skos:altLabel` — that map directly to thesaurus relations, enabling controlled vocabularies to participate in linked data (Chapter 75). SKOS is deliberately lightweight: it captures the *structure* of a vocabulary without committing to formal logic — a design choice that maximizes adoption at the cost of inferential power [ESTABLISHED].

### 4.3 Mapping methods and tools

Vocabulary mapping employs several methods [ESTABLISHED]:

- **Manual mapping**: domain experts create equivalence tables — highest quality, highest cost.
- **Lexical matching**: string similarity, stemming, translation dictionaries — fast but misses semantic equivalences.
- **Statistical/ML methods**: co-occurrence analysis, embedding similarity, cross-lingual alignment — scalable but requires validation.
- **Community mapping**: crowdsourced or consortium-built mappings (e.g., the FAO's AGROVOC mappings) — balances quality and coverage.

Tools like **VocBench**, **PoolParty**, and **Skosmos** support mapping creation and SKOS export; the **Ontology Matching** community (OAEI campaigns) benchmarks automated ontology alignment [ESTABLISHED]. The fundamental challenge is that perfect mapping is often impossible — vocabularies encode different conceptualizations of the same domain, and no mapping can preserve all distinctions [ESTABLISHED].

## 5. Maintenance and Governance

### 5.1 The lifecycle of a vocabulary

Controlled vocabularies are not static; they evolve with the domains they describe [ESTABLISHED]. The lifecycle includes:

1. **Term proposal**: new concepts identified through indexing gaps or user requests.
2. **Review**: editorial board or committee evaluates against selection rules.
3. **Approval**: term added with scope note, relations, and classification.
4. **Deployment**: distributed to indexing and retrieval systems.
5. **Obsolescence**: deprecated terms receive "do not use" references; historical records retain them.

Major vocabularies (LCSH, MeSH, AGROVOC) have formal editorial processes; LCSH's editorial meeting minutes are public [ESTABLISHED].

### 5.2 Governance challenges

- **Centralization vs. participation**: top-down editorial control ensures consistency but slows response to new concepts; bottom-up (folksonomy) is fast but uncontrolled [CONTESTED — the right balance is domain-dependent].
- **Multilingual coordination**: maintaining equivalence across languages multiplies effort; many major vocabularies are English-centric with partial translations [ESTABLISHED].
- **Machine-generated terms**: automated term extraction and suggestion can accelerate vocabulary growth but risks importing uncontrolled vocabulary — the boundary between "suggested term" and "authorized term" must be enforced [EMERGING].

### 5.3 Tools and software ecosystems

Thesaurus management requires specialized software: **Thesaurus Management System (TMS)** packages (Synaptica, PoolParty, VocBench, OpenThesaurus) support term editing, relationship management, and SKOS/RDF export [ESTABLISHED]. Open-source tools like **skos-play**, **TemaTres**, and **Lexaurus** serve smaller communities [ESTABLISHED]. Authority control in integrated library systems (ILCs like Alma, Sierra, Koha) maintains name and subject authority files with real-time validation during cataloging [ESTABLISHED]. The tooling landscape reflects a general pattern: vocabulary governance is as much a software problem as an editorial one [ESTABLISHED].

### 5.4 Indexing practice and training

The quality of a controlled vocabulary depends on its use: consistent indexing requires trained catalogers who understand the selection rules, scope notes, and relationship conventions [ESTABLISHED]. Indexer agreement studies consistently show moderate inter-indexer consistency — different trained indexers assign different (but valid) terms to the same document — which is both a problem (retrieval inconsistency) and a reality (natural language is ambiguous) [ESTABLISHED]. Training programs, indexing guidelines, and quality review processes are essential infrastructure; they are also the most expensive part of vocabulary maintenance [ESTABLISHED].

### 5.5 Vocabulary versioning and deprecation

Vocabularies evolve, and old terms must be retired gracefully [ESTABLISHED]. Deprecated terms receive "do not use" status: they remain in the vocabulary for historical records but are excluded from new indexing; records using them are mapped to current preferred terms via the USE/UF references [ESTABLISHED]. Versioning is essential — a 1990 catalog record may use terms that no longer exist; the vocabulary must support temporal queries ("what did this term mean in 1990?") and retrospective updating ("reindex old records with current terms") [ESTABLISHED]. Most major vocabularies maintain change logs and deprecated-term lists; LCSH publishes annual cumulative changes; MeSH issues annual updates with hundreds of new, changed, and deleted descriptors [ESTABLISHED]. The maintenance burden is substantial but unavoidable — vocabularies that do not evolve become obsolete [ESTABLISHED].

## 6. Controlled vs. Uncontrolled Vocabulary in the Web Era

The web challenged controlled vocabulary's premise: with search engines, users expect to search in their own words, not the indexer's [ESTABLISHED]. Yet controlled vocabularies persist because:

- **Search engines use them**: Google's Knowledge Graph, Bing's entity understanding, and library catalogs all rely on controlled entity and concept vocabularies internally [ESTABLISHED].
- **Precision matters**: uncontrolled search produces noise; controlled vocabularies enable precise queries and faceted navigation [ESTABLISHED].
- **AI needs grounding**: LLMs and knowledge graphs benefit from controlled concept identifiers — "automobile" as a URI is more useful than a bag of words [EMERGING].

The synthesis is that controlled vocabularies are migrating from user-facing index languages to machine-facing semantic infrastructure — the vocabulary control function is now largely invisible but more important than ever [EMERGING].

### 6.1 The hybrid reality

In practice, most systems use both controlled and uncontrolled vocabularies simultaneously [ESTABLISHED]: controlled terms for consistency and precision, free-text tags or keywords for coverage and currency. Library catalogs carry authorized subject headings alongside user-contributed tags; e-commerce sites use controlled attribute vocabularies (color, size) alongside free-text search; scientific repositories combine controlled ontologies with author keywords [ESTABLISHED]. The hybrid approach acknowledges that control and coverage are complementary, not competing — the challenge is managing the boundary between them [ESTABLISHED].

## 7. Vocabulary Evaluation and Metrics

### 7.1 Evaluating vocabulary quality

Controlled vocabularies are evaluated on both structural and functional criteria [ESTABLISHED]:

- **Structural metrics**: term count, average relations per term, hierarchy depth, orphan terms (no relations), circular references.
- **Coverage**: does the vocabulary adequately cover its domain? Measured by term usage statistics and indexing gaps.
- **Consistency**: do indexers apply terms consistently? Measured by inter-indexer agreement studies.
- **Retrieval effectiveness**: does the vocabulary improve search precision/recall? Measured by user studies and transaction log analysis.
- **Maintenance cost**: how much editorial effort per year? Measured by update frequency and staffing.

Formal evaluation frameworks exist — e.g., the "thesaurus fitness" metrics in ISO 25964 and the OntoClean methodology for ontology quality — but comprehensive evaluation remains rare in practice [ESTABLISHED].

### 7.2 The economics of vocabulary

Vocabulary creation and maintenance have real costs: LCSH maintenance costs the Library of Congress millions of dollars annually; MeSH is maintained by NLM with dedicated editorial staff; AGROVOC is maintained by FAO with international collaboration [ESTABLISHED]. The economics favor reuse and sharing — a single well-maintained vocabulary used by thousands of institutions is far more cost-effective than thousands of local vocabularies [ESTABLISHED]. This is the economic argument for standards like SKOS, schema.org, and Wikidata: shared infrastructure amortizes maintenance cost across the community [EMERGING].

## 8. Limitations and Open Problems

- **Coverage vs. specificity**: a vocabulary cannot be both comprehensive and specific without becoming enormous — the eternal tradeoff [ESTABLISHED].
- **Legacy bias**: many major vocabularies (LCSH especially) reflect historical biases — terms for marginalized groups were absent or pejorative until recent decades; remediation is ongoing and contested [CONTESTED].
- **Folksonomy integration**: how to incorporate user-generated tags without losing control — assisted tagging, tag recommendation, and vocabulary suggestion are active areas [EMERGING].
- **LLM interaction**: whether LLMs should use controlled vocabularies for entity linking and concept normalization, or generate freely — an open question at the intersection of AI and KOS [EMERGING].
- **Cross-lingual equivalence**: true multilingual vocabulary alignment remains difficult; most mappings are partial [ESTABLISHED].

## 9. Conclusion / Synthesis

Controlled vocabularies are the linguistic infrastructure of organized knowledge: they ensure that "automobile" and "car" point to the same concept, that "bass" is disambiguated, and that a searcher in 2026 finds what an indexer in 1926 meant. Thesauri extend this control with explicit semantic relations; authority files extend it to names and titles; SKOS extends it to the semantic web. The field's central tension — control versus flexibility, centralization versus participation — remains unresolved but is increasingly mediated by technology: machine learning suggests terms, algorithms detect inconsistencies, and linked data enables cross-vocabulary alignment at scale. Vocabulary control has not become obsolete; it has become invisible infrastructure — the difference between a library and a pile of books.

## Cross-References

- Chapter 71 (KOS Foundations and Classification Systems; AIIS-15-071) — classification schemes are the hierarchical siblings of controlled vocabularies.
- Chapter 73 (Metadata, Schemas, and Crosswalks; AIIS-15-073) — vocabulary mappings are one form of metadata crosswalk.
- Chapter 74 (Cataloging and Bibliographic Description; AIIS-15-074) — authority files are the backbone of cataloging records.
- Chapter 75 (Semantic Web, Linked Data, and KOS Quality; AIIS-15-075) — SKOS is the W3C standard for representing these vocabularies in RDF.
- Chapter 47 (Ontologies and the Semantic Web; AIIS-09-047) — formal ontologies are the logic-rich alternative to lightweight thesauri.
- Chapter 76 (Information Retrieval Foundations; AIIS-16-076) — controlled vocabularies enable precise querying, query expansion, and faceted search.
- Chapter 18 (Knowledge Management and Digital Libraries; division 18) — institutional repositories and digital libraries depend on vocabulary governance.
- Chapter 6 (Generative AI and Foundation Models; division 06) — LLMs challenge and potentially transform vocabulary control.

## References / Further Reading

- ANSI/NISO Z39.19-2005. *Guidelines for the Construction, Format, and Management of Monolingual Controlled Vocabularies*. NISO Press.
- Broughton, V., & Slavic, A. (Eds.). (2006). *A Thesaurus of Relationships*. Facet Publishing.
- Chan, L. M. (2005). *Cataloging and Classification: An Introduction* (3rd ed.). Scarecrow Press.
- Gilchrist, A. (2003). *Thesauri, Taxonomies and Ontologies*. Facet Publishing.
- Hodge, G. (2000). Knowledge organization systems: An overview. *Knowledge Organization*, 27(4), 221–229.
- Maron, M. E. (1977). On index theory: Philosophical isomorphism and theoretical diversity. *Journal of the American Society for Information Science*, 28(5), 250–256.
- Soergel, D. (1998). The semantics of subject indexing. In *Proceedings of the 2nd International ISKO Conference*.
- Sutton, C. (2004). *Subject Indexing in Theory and Practice*. Scarecrow Press.
- Williamson, N. J. (1998). *Subject Analysis*. Haworth.
- W3C. (2009). *SKOS Simple Knowledge Organization System Reference*. W3C Recommendation.
