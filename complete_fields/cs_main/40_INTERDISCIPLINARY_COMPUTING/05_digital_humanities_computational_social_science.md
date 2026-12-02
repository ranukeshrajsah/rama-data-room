---
id: idc-005
title: "Digital Humanities and Computational Social Science"
domain: "Interdisciplinary Computing"
subdomain: "Humanities and Social Sciences"
abstract: "Computational methods in humanities and social sciences: text analysis, corpus linguistics, network analysis of historical data, spatial analysis, and the digital transformation of humanities research."
keywords: ["digital humanities", "computational social science", "text analysis", "corpus linguistics", "network analysis", "digital history", "cultural analytics"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Moretti, 'Graphs, Maps, Trees' (2005)."
  - "Jockers, 'Macroanalysis' (2013)."
  - "Underwood, 'Distant Horizons' (2019)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["idc-004", "idc-007", "idc-008"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/40_INTERDISCIPLINARY_COMPUTING/05_digital_humanities_computational_social_science.md
document_type: document
last_reviewed: 2026-11-25
---

# Digital Humanities and Computational Social Science

## 1. Digital Humanities

### 1.1 Definition

Digital humanities applies computational methods to humanities research:

- **Text analysis**: Stylometry, authorship attribution.
- **Corpus linguistics**: Large-scale text analysis.
- **Network analysis**: Social, citation, correspondence networks.
- **Spatial analysis**: Geographic data analysis.
- **Visual analytics**: Data visualization.

### 1.2 Methods

- **Stylometry**: Author identification via style.
- **Topic modeling**: Latent Dirichlet allocation (LDA).
- **Sentiment analysis**: Opinion mining in texts.
- **Network analysis**: Graph-based analysis.

## 2. Computational Social Science

### 2.1 Data Sources

- **Social media**: Twitter, Facebook, Reddit.
- **Surveys**: Opinion polls, experiments.
- **Administrative**: Census, records.
- **Digital traces**: Search, browsing, transactions.

### 2.2 Methods

- **Machine learning**: Prediction, classification.
- **Network analysis**: Social network analysis.
- **Agent-based modeling**: Simulation of social systems.
- **Natural experiments**: Quasi-experimental designs.

## 3. Text Analysis

### 3.1 Corpus Linguistics

- **Frequency analysis**: Word counts.
- **Collocation**: Words that appear together.
- **Concordance**: Word in context.
- **Keyness**: Statistically significant words.

### 3.2 Stylometry

- **Authorship attribution**: Identify author.
- **Style analysis**: Linguistic features.
- **Genre classification**: Text type identification.

### 3.3 Topic Modeling

- **LDA**: Latent Dirichlet allocation.
- **NMF**: Non-negative matrix factorization.
- **BERTopic**: Neural topic modeling.

## 4. Network Analysis

### 4.1 Social Networks

- **Centrality**: Identify influential nodes.
- **Community detection**: Identify groups.
- **Small-world**: Short path lengths.
- **Scale-free**: Power-law degree.

### 4.2 Citation Networks

- **Citation analysis**: Impact measurement.
- **Co-citation**: Similarity analysis.
- **Bibliographic coupling**: Shared references.

### 4.3 Historical Networks

- **Correspondence networks**: Letter networks.
- **Trade networks**: Economic networks.
- **Kinship networks**: Family relationships.

## 5. Spatial Analysis

### 5.1 Geographic Information Systems (GIS)

- **Spatial data**: Locations, boundaries.
- **Spatial analysis**: Distance, density, clustering.
- **Historical GIS**: Historical geography.

### 5.2 Applications

- **Historical demography**: Population distribution.
- **Literary geography**: Settings in literature.
- **Archaeology**: Site distribution.

## 6. Cultural Analytics

### 6.1 Quantitative Analysis

- **Distant reading**: Large-scale patterns.
- **Macroanalysis**: Systematic analysis.
- **Cultural trends**: Temporal patterns.

### 6.2 Visualization

- **Word clouds**: Frequency visualization.
- **Network graphs**: Relationship visualization.
- **Timelines**: Temporal visualization.
- **Maps**: Spatial visualization.

## 7. Applications

- **Literary studies**: Authorship, genre, themes.
- **Historical research**: Social networks, demographics.
- **Linguistics**: Language change, dialect.
- **Cultural studies**: Cultural trends, reception.

## 8. Challenges

- **Data quality**: Incomplete historical records.
- **Interpretation**: Bridging quantitative and qualitative.
- **Bias**: Sampling bias, algorithmic bias.
- **Ethics**: Privacy, representation.

## 9. Summary

Digital humanities and computational social science apply computational methods to humanities and social science research. Text analysis includes corpus linguistics, stylometry, and topic modeling. Network analysis examines social, citation, and historical networks. Spatial analysis uses GIS for geographic data. Cultural analytics provides quantitative analysis of cultural phenomena. Challenges include data quality, interpretation, bias, and ethics. Digital humanities continues to transform research in literature, history, linguistics, and cultural studies.

## 10. Corpus Linguistics: Formal Foundations

### 10.1 Corpus Design and Representativeness

A corpus is a principled sample of a language population. The core methodological problem is representativeness: a corpus of newspaper editorials cannot support claims about spoken language. Corpus design involves sampling frames (which texts? which periods? which genres?), balance (proportional representation of categories), and size (statistical power for detecting patterns). The British National Corpus (~100M words, balanced across speech/writing genres) and Corpus of Contemporary American English (~1B words, genre-tagged) exemplify this. Historical corpora face harder problems: texts survive non-randomly (elite, published, male-authored over-represented), so diachronic claims require explicit acknowledgment of the survival bias.

### 10.2 Frequency, Collocation, and Keyness

Word frequency follows Zipf's law: the $r$-th most frequent word occurs with frequency proportional to $1/r$ — a power law that holds across languages and corpora. Collocation measures whether words co-occur more than chance predicts: mutual information $MI(w_1,w_2) = \log_2 \frac{P(w_1,w_2)}{P(w_1)P(w_2)}$ identifies strong associations but is biased toward rare words; log-likelihood (Dunning's $G^2$) and the $t$-score are common alternatives, each with different biases. Keyness compares a target corpus against a reference corpus: words significantly over- or under-represented (by chi-square or log-likelihood) characterize what makes the target distinctive — e.g., keyness of a politician's speeches vs a general corpus reveals topical focus.

### 10.3 Concordances and KWIC

Key-word-in-context displays show every occurrence of a search term with surrounding words — the workhorse of philological and literary analysis since the 1960s. Concordancing enables manual inspection of usage patterns that frequency counts hide: e.g., searching "set" in a corpus reveals its dozens of distinct senses and collocational frames. Modern corpus tools (AntConc, Sketch Engine) add collocate networks, word sketches (distributional profiles across grammatical relations), and semantic tagging.

## 11. Stylometry and Authorship Attribution

### 11.1 The Method

Authorship attribution assumes authors have characteristic, unconscious stylistic fingerprints. The pipeline: extract feature vectors (function-word frequencies, character n-grams, syntactic patterns, punctuation habits), then classify using nearest-neighbor, SVM, or delta (Burrows's method — z-score each author's feature profile and measure Euclidean distance). Character n-grams of length 3–5 are remarkably robust across genres because they capture spelling, morphology, and rhythm simultaneously.

### 11.2 Worked Example: Federalist Papers

The classic demonstration: Mosteller & Wallace attributed the disputed Federalist Papers using function-word frequencies, correctly identifying Madison vs Hamilton for papers 49–51 where historical evidence was ambiguous. Modern reanalyses with machine learning confirm the attributions. The method's limits: it requires sufficient text per author (hundreds of words minimum for reliable results), struggles when authors imitate each other deliberately, and fails for very short disputed texts.

### 11.3 Pitfalls

Stylometry can be fooled by topic (words about war differ from words about farming), by genre conventions (legal briefs vs letters), and by deliberate stylistic disguise. The field learned this from cases like the "Waugh" and "Rowling" attribution debates, where results were sensitive to feature selection and corpus construction. Best practice: use multiple feature types, validate on known-author control samples, and report confidence intervals rather than point attributions.

## 12. Topic Modeling: LDA and Beyond

### 12.1 Latent Dirichlet Allocation

LDA assumes each document is a mixture of $K$ topics, each topic a distribution over the vocabulary. Generatively: for each document, draw topic proportions $\theta_d \sim \text{Dirichlet}(\alpha)$; for each word, draw a topic $z_{dn} \sim \text{Multinomial}(\theta_d)$, then a word $w_{dn} \sim \text{Multinomial}(\beta_{z_{dn}})$ where $\beta_k$ is topic $k$'s word distribution. Inference uses collapsed Gibbs sampling or variational EM to estimate the latent assignments. The output — topics as word distributions plus document-topic proportions — supports exploration (what themes exist?) and comparison (how do themes differ across corpora?).

### 12.2 Choosing K and Interpreting Topics

$K$ is a hyperparameter with no ground truth: too small merges distinct themes, too large fragments them. Diagnostics include perplexity on held-out data (though it favors larger $K$ and doesn't measure coherence), topic coherence metrics (measuring semantic relatedness of top words), and human judgment. Topics are not "true" latent structure — they are a compression of co-occurrence patterns, and interpretation requires domain knowledge. A topic about "healthcare reform" might split into "insurance" and "hospitals" subtopics that are really one theme, or merge "economic policy" and "foreign policy" if they share vocabulary.

### 12.3 Neural and Embedded Topic Models

BERTopic clusters sentence embeddings (from pretrained transformers) then c-TF-IDF extracts topic words — leveraging contextual representations rather than bag-of-words. Dynamic topic models (DTM) track topic evolution over time by chaining LDA models across periods. These extensions address LDA's static, bag-of-words limitations but add complexity and new hyperparameters.

## 13. Social Network Analysis: Formal Methods

### 13.1 Centrality Measures

Beyond degree centrality, social network analysis uses: betweenness centrality (fraction of shortest paths through a node — identifies brokers), eigenvector centrality (recursive importance — connected to important nodes), and PageRank (random-walk stationary distribution — the algorithm underlying web search, adapted to social networks). Each answers a different question: degree finds popular nodes, betweenness finds structural bridges, eigenvector finds influential nodes in the network's core. In historical correspondence networks, betweenness often identifies the key intermediaries (secretaries, patrons) who connected otherwise separate communities.

### 13.2 Community Detection

Modularity maximization (Newman–Girvan) is the classical approach: find partitions maximizing $Q = \frac{1}{2m}\sum_{ij} [A_{ij} - \frac{k_i k_j}{2m}] \delta(c_i, c_j)$, comparing actual within-community edges to chance expectation. The Louvain algorithm greedily optimizes modularity in near-linear time; the Leiden algorithm improves on it by guaranteeing well-connected communities. Resolution limit is a known flaw: modularity cannot detect communities smaller than ~$\sqrt{2m}$ edges, so small but meaningful groups get merged into larger ones.

### 13.3 Exponential Random Graph Models (ERGMs)

Where descriptive statistics (centrality, clustering) summarize a network, ERGMs model the *process* generating it: $P(G) \propto \exp(\theta^T s(G))$ where $s(G)$ are network statistics (edge count, triangles, homophily) and $\theta$ are parameters interpreted as tendencies. ERGMs can test hypotheses like "do people form ties preferentially within their own ethnic group, controlling for degree?" — moving from description to inference, at the cost of computational complexity (MCMC-MLE estimation) and degeneracy risks (models can concentrate probability on empty or complete graphs).

## 14. Spatial Analysis and Historical GIS

### 14.1 Historical GIS

Historical GIS georeferences past data — census records, maps, trade routes — onto modern or period-appropriate coordinate systems. The core challenge is spatial uncertainty: historical boundaries don't align with modern ones (parishes, counties, nation-states change), and sources give approximate locations ("three miles north of the river"). Solutions include fuzzy boundaries (representing uncertain borders as probability surfaces), dasymetric mapping (distributing counts using land-use data rather than assuming uniform density within administrative units), and period-specific base maps.

### 14.2 Spatial Statistics

Moran's $I$ measures spatial autocorrelation: values near each other tend to be similar (positive $I$) or dissimilar (negative $I$). The variogram (Section on GIS) models spatial dependence as a function of distance. Hot spot analysis (Getis–Ord $G_i^*$) identifies statistically significant clusters of high or low values. In digital humanities applications, these methods reveal geographic patterns in literary settings, disease prevalence in historical populations, or trade-network densities.

## 15. Cultural Analytics and Distant Reading

Moretti's "distant reading" argues that computational scale reveals patterns invisible to close reading: the rise and fall of genres, the geographic spread of literary forms, the changing vocabulary of entire centuries. Jockers's *Macroanalysis* demonstrated this on corpora of thousands of novels: clustering reveals genre boundaries that match scholarly consensus, sentiment arcs trace emotional structure across narratives, and character-network analysis maps social structure in novels quantitatively. The method's promise is hypothesis generation at scale; its risk is reification — treating computational clusters as if they were the "real" categories scholars care about. Best practice treats distant reading as complementary to close reading: algorithms find patterns, humanists interpret them.

## 16. Ethics and Bias in Computational Humanities

### 16.1 Archive Bias

Historical corpora systematically under-represent marginalized voices: women, colonized peoples, illiterate populations, and non-standard dialects are absent or filtered through elite mediators. A stylometry study of "English literature" inherits this bias — conclusions about "the English language" in 1800 really describe published, canonical texts by mostly male authors. Researchers must document corpus provenance and acknowledge that the archive is not a neutral sample of the past.

### 16.2 Algorithmic Bias

Topic models trained on historical texts reproduce period biases: a model trained on 19th-century novels will encode then-current stereotypes as topic associations. Sentiment analysis of historical texts struggles with semantic shift (words that meant different things then) and OCR errors in digitized newspapers. The ethical imperative is transparency: document preprocessing choices, report uncertainty, and engage with the communities whose histories are being analyzed.

### 16.3 Reproducibility

Digital humanities faces reproducibility challenges: corpora are often proprietary or access-restricted, preprocessing pipelines are under-documented, and results depend on hyperparameter choices rarely reported. The field is adopting standards: TEI (Text Encoding Initiative) for markup, canonical corpora deposited in repositories, and workflow documentation (what tools, what versions, what parameters). For computational social science, pre-registration of hypotheses and open data/code are increasingly expected by journals and funders.

## 17. Worked Example: Stylometric Authorship Attribution

Setup: disputed text of ~5,000 words, candidate authors A and B with known corpora of ~50,000 words each. Pipeline: (1) extract character 4-grams from all texts; (2) for each author, compute normalized frequency vector over the union of features; (3) reduce dimensionality via PCA or feature selection (top 500 most discriminative n-grams); (4) compute delta distance between disputed text and each author's centroid; (5) validate by leave-one-out: attribute known texts from each author and measure accuracy. Interpretation: if delta(disputed, A) << delta(disputed, B), attribution to A is supported — but report the margin and run sensitivity analysis over feature subsets, because a single feature type can dominate spuriously.

## 18. Agent-Based Modeling for Social Simulation

Agent-based models (ABMs) simulate social systems bottom-up: individual agents with attributes (age, wealth, preferences, location) follow behavioral rules, and macro-level patterns emerge from their interactions. Epstein & Axtell's *Growing Artificial Societies* (1996) demonstrated the paradigm with Sugarscape — agents forage, reproduce, and trade on a spatial grid, producing wealth inequality and migration patterns without any central controller. In digital humanities and computational social science, ABMs test counterfactuals: "what if trade routes had been protected?" or "how would epidemic spread differ under alternative mobility patterns?" The method's strength is exploring emergent dynamics that aggregate models miss; its weakness is that emergent outcomes are sensitive to rule specification — small changes in agent heuristics can produce qualitatively different macro behavior. Validation is correspondingly hard: ABMs are typically validated by reproducing qualitative patterns (inequality emerges, disease spreads) rather than precise quantitative predictions.

## 19. Digital Archives, Curation, and Infrastructure

The infrastructure of digital humanities is as important as the methods. Large-scale text corpora depend on digitization pipelines: OCR (optical character recognition) of printed materials introduces errors — especially for historical fonts, poor-quality scans, and non-Latin scripts — that propagate into downstream analysis. The TEI (Text Encoding Initiative) XML standard provides structured markup for texts (marking speakers, stage directions, footnotes, uncertainty), enabling precise computational querying. Digital libraries (Internet Archive, HathiTrust, Europeana, national libraries) provide access but with varying metadata quality and licensing restrictions. Curatorial work — deciding what to digitize, how to describe it, how to handle sensitive content — is itself a scholarly act with political dimensions: what gets archived shapes what can be studied, and marginalized communities' archives often require community-based curation models rather than top-down collection.

## 20. Visualization and Interface Design

Digital humanities is fundamentally visual: results must be rendered in forms that support interpretation rather than mere display. Word clouds, for instance, are popular but statistically misleading — they show frequency, not significance, and obscure collocation structure; better alternatives include ranked bar charts, word sketches, or network visualizations of collocates. Network graphs require careful layout choices: force-directed layouts reveal community structure but can imply relationships that don't exist (proximity ≠ connection); matrices or adjacency lists are more honest for dense networks. Temporal visualizations (timelines, streamgraphs) must handle the dual problem of showing both individual events and aggregate trends. Interactive interfaces (e.g., TAPoR, Voyant Tools, Scalar) let scholars explore corpora dynamically — zooming into concordances, filtering by metadata, adjusting parameters — which often reveals patterns static charts miss. The design principle that recurs: visualization choices are analytical choices, and every chart embeds assumptions about what matters.

## 21. Exercises

1. Compute Zipf's law prediction: if the most frequent word in a corpus occurs 10,000 times, how many times does the 100th most frequent word occur? What does the exponent tell you about corpus coverage?
2. Explain why mutual information overestimates the association of rare word pairs, and how log-likelihood or t-score corrects this.
3. For LDA, derive the collapsed Gibbs sampling update for $z_{dn}$: what counts does the sampler condition on, and why is collapsing possible?
4. A modularity-maximization algorithm finds 3 communities in a 100-node network. The researcher interprets them as "political factions." What additional analyses would strengthen or weaken this interpretation?
5. Design a corpus to study gender representation in 19th-century British novels: what sampling decisions matter, and what biases remain unavoidable?
6. In an ERGM, the coefficient on a "same-ethnicity" edge statistic is +1.2. Interpret this in terms of tie-formation probability, and explain what it does and doesn't tell you about the mechanism.
7. A topic model on 10,000 historical newspaper articles yields a topic whose top words are "the," "and," "of," plus a few domain terms. Diagnose the problem and propose two fixes.
8. You are building a historical GIS of 19th-century trade routes. The sources give cities but not roads; modern GIS expects geometries. Describe a defensible approach to representing the routes and the uncertainty involved.

## 22. Further Reading

- Moretti, *Graphs, Maps, Trees* (2005) — the manifesto of distant reading.
- Jockers, *Macroanalysis* (2013) — practical guide to quantitative literary analysis.
- Underwood, *Distant Horizons* (2019) — critical reflection on computational literary studies.
- Blevins, *Topic Modeling* (2015) — concise introduction to LDA and its interpretation.
- Eagle, Pentland & Lazer, "Inferring friendship network structure by using mobile phone data" (*PNAS*, 2009) — canonical computational social science paper.
- Wasserman & Faust, *Social Network Analysis: Methods and Applications* (1994) — the standard methodological text.
- Newman, *Networks* (2nd ed., 2018) — comprehensive treatment of network models including ERGMs.
- Burdick et al., "Quantifying the rise and fall of pre-industrial European empires" (*PNAS*, 2015) — a landmark application of computational methods to historical network data.
- For corpus methods specifically, McEnery & Hardie, *Corpus Linguistics* (2012) provides methodological rigor; the *Digital Humanities Quarterly* and *Journal of Cultural Analytics* are the field's open-access venues.
- For computational social science, Lazer et al., "Computational social science" (*Science*, 2009) is the field-defining manifesto, and its follow-up work on digital traces and big-data methods remains the standard reference for method choice and ethical considerations.
