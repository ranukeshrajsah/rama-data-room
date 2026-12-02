---
domain_id: AIIS-13-062
title: Data Acquisition and Collection
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: [data acquisition, data collection, surveys, sensors, web scraping, APIs, streaming data, ETL, data integration, sampling, crowdsourcing, synthetic data]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/13_DATA_SCIENCE_KNOWLEDGE_DISCOVERY/CH062_DATA_ACQUISITION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Data Acquisition and Collection

## Abstract

Data acquisition is the stage at which raw observations enter the data lifecycle — through designed surveys, automated sensors, transactional systems, web harvesting, APIs, streaming platforms, and scientific instrumentation. This chapter catalogs the principal acquisition channels, the formal properties that determine their suitability for downstream analysis (sampling design, volume, velocity, veracity, bias structure), and the engineering patterns used to ingest them (batch ETL, streaming ingestion, change-data-capture, data lakes). It treats sampling theory at a level sufficient to connect collection decisions to statistical inference, and addresses legal and ethical constraints — consent, ToS, GDPR — that bound what may be collected. Finally, it evaluates emerging sources: crowdsourcing, synthetic data generation, and LLM-based extraction, noting where their benefits are established and where risks remain contested. The chapter feeds directly into preparation (Chapter 63) by identifying which defects are introduced at acquisition versus created downstream.

## Keywords

data acquisition, data collection, surveys, sensors, APIs, web scraping, streaming, ETL, sampling, crowdsourcing, synthetic data

## 1. Why Acquisition Matters

Acquisition determines the *support* of every downstream conclusion. A model trained on biased samples inherits and often amplifies that bias; a survey with poor instrument design cannot be repaired by any amount of downstream analysis [ESTABLISHED]. The chapter's organizing principle is that collection is a measurement-design problem before it is an engineering problem: choice of source, sampling frame, instrument, and frequency jointly determine the estimand.

## 2. Primary Collection Modes

### 2.1 Designed collection: surveys and experiments

Surveys and experiments collect data under controlled conditions:

- **Probability sampling** (simple random, stratified, cluster, systematic) supports design-based inference: estimates come with known variance formulas.
- **Non-probability sampling** (convenience, quota, snowball, opt-in panels) is cheaper but requires model-based assumptions for inference; coverage error is the dominant failure mode [ESTABLISHED].
- **Questionnaire design** matters enormously: question order, wording, scale points, and social-desirability bias systematically distort responses [ESTABLISHED].

Formal sampling basics: under simple random sampling without replacement from population $N$ with sample $n$, the sample mean has variance

$$\text{Var}(\bar{y}) = \left(1 - \frac{n}{N}\right) \frac{S^2}{n},$$

where the finite-population correction $(1 - n/N)$ shows that sampling fraction matters and that sampling more than ~5% of a finite population meaningfully reduces variance [ESTABLISHED].

**Experiments** (A/B tests, RCTs) randomize treatment assignment to identify causal effects — the strongest form of acquisition because randomization removes confounding by design rather than by modeling [ESTABLISHED]. Randomized controlled trials and quasi-experimental designs (difference-in-differences, regression discontinuity, instrumental variables) form the backbone of causal inference methods discussed in Chapter 65.

### 2.2 Automated collection: sensors, transactions, logs

A large share of modern data arrives without deliberate design:

- **IoT/industrial sensors**: high-frequency telemetry (temperature, vibration, GPS). Characteristics: regular cadence, potential clock drift, missing bursts, extreme volumes.
- **Transaction systems**: point-of-sale, banking, e-commerce — structured records generated as byproducts of operations.
- **Web/server logs**: clickstreams, API calls — the substrate of recommender systems and web analytics.
- **Administrative records**: government registries, tax data — high coverage but collection protocols outside researcher control.

These sources have **selection effects built in**: data exist only for events that occurred through the instrumented system; the unobserved counterfactual (what would have happened without logging) is unavailable [ESTABLISHED].

### 2.3 Web-scale acquisition: crawling, scraping, APIs

- **Web crawling** (BFS/DFS link traversal, robots.txt compliance) builds corpora for search engines and research datasets (Common Crawl).
- **Scraping** extracts structured data from HTML — brittle to markup changes; legal status varies by jurisdiction and ToS [CONTESTED].
- **APIs** (REST, GraphQL) provide sanctioned, versioned access — the preferred channel where available; rate limits and deprecation are operational risks.
- **Data marketplaces/feeds**: commercial datasets (market data, social APIs) with licensing constraints.

Key failure modes: sampling bias toward well-indexed sites, bot-detection arms races, deduplication failures (same article via mirrors), and temporal inconsistency as sources change [ESTABLISHED].

### 2.4 Scientific and instrument-based collection

Scientific data — telescope imagery, genomic sequencing, particle detectors, climate models — are acquired through instruments with calibration pipelines, proprietary formats, and extreme scale (petabyte-class archives) [ESTABLISHED]. Metadata standards (FITS for astronomy, DICOM for medical imaging) exist precisely because instrument data are uninterpretable without them.

### 2.5 Human computation and crowdsourcing

Crowdsourcing platforms collect labels, annotations, and micro-tasks at scale. Issues: worker quality variance, adversarial low-effort responses, demographic skew of the labor pool, and fairness of compensation [ESTABLISHED]. Quality control relies on redundancy (multiple labels per item with agreement metrics), gold-standard seeding, and statistical aggregation (Dawid–Skene models of annotator reliability) [ESTABLISHED].

## 3. Streaming and Real-Time Acquisition

Much acquisition is continuous: market feeds, telemetry, social media firehoses. Streaming architectures (message brokers, stream processors, windowed aggregation) treat acquisition as an unbounded flow problem [ESTABLISHED]. Formal tools:

- **Windows**: tumbling, hopping, and session windows define the units of stream processing; each has different semantics for event assignment.
- **Watermarks**: event-time vs processing-time divergence forces explicit lateness policies.
- **Exactly-once semantics**: achieved via idempotent sinks and transactional processing; in practice, at-least-once plus dedup is the common compromise [ESTABLISHED].

Backpressure and schema evolution are the dominant operational concerns: producers outpace consumers, and upstream schema changes silently corrupt downstream joins [ESTABLISHED].

## 4. Sampling, Bias, and Coverage

### 4.1 Sources of collection bias

- **Coverage bias**: frame excludes part of the population (e.g., phone surveys miss the phoneless).
- **Nonresponse bias**: respondents differ systematically from nonrespondents; weighting and calibration mitigate but cannot eliminate without assumptions [ESTABLISHED].
- **Measurement error**: instrument bias (leading questions, sensor miscalibration).
- **Selection-on-observables**: administrative data include only those who interact with institutions — classic collider/selection issues for causal analysis.

### 4.2 Volume, velocity, variety, veracity

The "4Vs" of big data remain useful heuristics but not a theory: velocity and variety drive architecture; veracity (bias, noise) drives validity; volume alone is neither necessary nor sufficient for value [CONTESTED as framework; ESTABLISHED as heuristic].

## 5. Synthetic and Generated Data

Synthetic data — produced by simulation, statistical models, or generative models — is an acquisition strategy with growing use [EMERGING]:

- **Simulation**: agent-based models, digital twins, physics engines produce labeled data for rare events.
- **Generative models**: GANs, diffusion models, and LLMs synthesize text/images/tabular data for privacy-preserving sharing and augmentation.
- **Risks**: fidelity gaps, mode collapse toward averages, leakage of memorized real data, and "model collapse" when models train on recursively synthetic data [CONTESTED — empirical evidence still accumulating].

Evaluation practice: synthetic data should be tested for distributional fidelity (marginal and joint statistics, downstream task utility) before reliance [ESTABLISHED as good practice].

## 6. Legal, Ethical, and Governance Constraints

- **Consent and purpose limitation** (GDPR): data collected for one purpose generally cannot be repurposed freely.
- **Terms of service and robots.txt**: scraping boundaries are legally contested (hiQ v. LinkedIn and subsequent rulings shifted US precedent) [CONTESTED].
- **PII and minimization**: collect the minimum necessary; pseudonymization vs anonymization have different guarantees (k-anonymity, differential privacy are formal treatments) [ESTABLISHED].
- **Surveillance ethics**: passive collection (location, browsing) creates power asymmetries; governance frameworks from Chapter 61 apply directly.

## 7. Engineering Ingestion Patterns

- **Batch ETL/ELT**: extract–transform–load pipelines; ELT pushes transformation into the warehouse for scalability.
- **Streaming ingestion**: Kafka/Pulsar-style brokers decouple producers from consumers.
- **Change data capture (CDC)**: logs database changes as an event stream — near-real-time sync without full scans.
- **Data lakes vs warehouses**: lakes store raw data in object storage with schema-on-read; warehouses enforce schema-on-write and optimize analytics [ESTABLISHED].
- **Idempotent ingestion**: dedup keys and upserts make retries safe — a basic reliability requirement.

## 8. Quality at Acquisition

Acquisition introduces specific defects that preparation must handle: missing bursts (sensor outages), schema drift, encoding corruption, geolocation errors, timestamp skew, and adversarial pollution (fake reviews, click fraud) [ESTABLISHED]. Logging acquisition metadata (source, timestamp, instrument version) at ingestion time is far cheaper than reconstructing it later [ESTABLISHED].

## 9. Open Problems

- **Representative web data**: no unbiased sample of the web exists; inference from crawls to "the internet" is unprincipled.
- **LLM-era extraction**: using foundation models to parse unstructured documents is promising but introduces model-specific biases [EMERGING].
- **Data provenance at collection**: cryptographic attestation (e.g., C2PA for media) is emerging for verifying origin [EMERGING].
- **Consent infrastructure**: technical mechanisms for granular, revocable consent remain immature [EMERGING].

## 10. Worked Examples: Collection Decisions in Practice

### 10.1 Sampling design comparison

A city wants to estimate average household income. Population $N = 500{,}000$ households; budget allows $n = 2{,}000$ interviews. Three designs [ESTABLISHED]:

- **Simple random sampling**: draw 2,000 uniformly. Variance $\text{Var}(\bar{y}) = (1 - n/N) S^2/n \approx S^2/2000$ since $n/N = 0.004$ — the finite-population correction is negligible; precision depends entirely on population variance $S^2$, which income data make large (high skew).
- **Stratified sampling**: stratify by neighborhood income tier (say 5 strata, proportional allocation). Within-stratum variance is much smaller than overall variance; total variance $\text{Var} = \sum_h W_h^2 S_h^2/n_h$ can be 3–10× smaller for the same $n$ — stratification "buys" precision by ensuring each subgroup is represented [ESTABLISHED].
- **Cluster sampling**: sample 100 neighborhoods, interview all households within — cheap to execute but design effect $> 1$ (intra-cluster correlation inflates variance); effective sample size may be far below nominal 2,000 [ESTABLISHED].

The choice is a cost-precision trade-off: stratified costs more (need strata frame) but yields tighter estimates; cluster is cheapest per interview but least efficient statistically. For income specifically, stratification by known geography is standard practice — leveraging auxiliary information to reduce variance without increasing cost [ESTABLISHED].

### 10.2 A web-acquisition pipeline and its biases

A researcher builds a corpus of news articles via crawling (§2.3). Tracing the pipeline exposes systematic biases [ESTABLISHED]:

1. **Seed selection**: starting URLs determine coverage — crawling from major outlets over-represents establishment media; adding independent/blog sources changes the corpus composition.
2. **Crawl frontier**: BFS from seeds reaches well-linked sites preferentially — PageRank-biased sample of the web, not a random one. There is no "the web" to sample uniformly; inference must be conditional on the crawl's reachability structure.
3. **Temporal drift**: articles are updated, paywalled, or deleted; a corpus crawled in January differs from one crawled in June — snapshot dating (WARC timestamps) is essential for reproducibility.
4. **Deduplication**: wire-service stories appear on hundreds of domains; without near-duplicate detection, the corpus over-represents syndicated content by orders of magnitude.

Each bias is a *coverage* problem (§4.1): the corpus supports claims about "articles reachable from these seeds via this crawler" — not about news coverage generally. This is the fundamental limit noted in §9: web data are samples of a crawl process, not of the web itself.

### 10.3 Streaming window semantics

A fraud-detection system processes card transactions in event time. Three window types (§3) on the same stream produce different aggregates [ESTABLISHED]:

- **Tumbling** (1-minute, non-overlapping): each transaction belongs to exactly one window — total count per minute is clean but boundary effects split bursts across windows.
- **Hopping** (1-minute window, 30-second slide): each transaction counted in two windows — smoother burst detection but doubles compute and complicates deduplication.
- **Session** (gap-based): window closes after 10 minutes of inactivity — adapts to natural transaction clusters but is non-deterministic and hard to test.

Watermarks (§3) handle lateness: an event arriving 5 minutes late falls outside the 1-minute tumbling window's allowed lateness (say 2 minutes) and is dropped or sent to a side output — a deliberate choice that trades completeness for bounded memory. The key insight: stream processing is not just "fast batch" — it requires explicit decisions about event-time semantics, lateness, and state management that batch systems defer to the analyst [ESTABLISHED].

### 10.4 Evaluating synthetic data before use

A team generates synthetic patient records via a GAN to augment a small real dataset. Before training, the evaluation protocol (§5) checks [ESTABLISHED]:

- **Marginal fidelity**: do synthetic age/diagnosis distributions match real? (histogram comparison, KS tests)
- **Joint fidelity**: do correlations (age–diagnosis, comorbidity patterns) survive? (train a classifier to distinguish real vs synthetic — if it can't, fidelity is high; this is the *TSTR* — train on synthetic, test on real — paradigm)
- **Privacy**: can synthetic records be linked back to real individuals? (membership inference attacks, nearest-neighbor distance checks)
- **Utility**: does a model trained on synthetic+real outperform real-only? (the only metric that ultimately matters)

Passing marginal checks while failing joint fidelity is common — GANs learn univariate distributions before dependencies. The TSTR test is the pragmatic gate: if downstream performance doesn't improve, the synthetic data's fidelity is irrelevant regardless of how good its statistics look [ESTABLISHED as practice].

### 10.5 Experimental design: RCT vs observational, concretely

The choice between randomized and observational acquisition (§2.1) has quantifiable consequences. Consider evaluating a job-training program [ESTABLISHED]:

- **RCT**: randomly assign 1,000 applicants to treatment/control. Identification is assumption-free (randomization balances confounders in expectation); the cost is ethical/practical — denying treatment to the control group, and generalizability is limited to the experimental sample (often volunteers, not the target population).
- **Observational**: use administrative data on all 10,000 applicants; those who chose the program are self-selected (more motivated). Confounding is likely; causal methods (propensity scores, IV, DiD — Chapter 65 §3.2) can adjust *if* the confounders are measured and the assumptions hold — but ignorability is untestable (§3.2 of CH065).

The trade-off is sharp: RCTs give internal validity (causal claim is credible) but sacrifice external validity (does it generalize?) and feasibility; observational studies give scale and generalizability but require untestable assumptions. Modern practice increasingly uses *both*: RCTs to validate methods on subsamples, observational data for scale — the "RCT plus observational" hybrid that dominates development economics [ESTABLISHED].

### 10.6 Ingestion architecture trace

A production ingestion pipeline (§7) for IoT sensor data: (1) edge devices publish to a message broker (Kafka) with schema registry enforcing contracts; (2) stream processors (Flink/Spark Streaming) apply windowed aggregations (§10.3); (3) results land in a data lake (object storage, schema-on-read) for exploration and a warehouse (schema-on-write) for production analytics [ESTABLISHED]. Failure modes map to architecture choices: broker unavailability → producer buffering or data loss; schema drift → registry rejects incompatible messages (fail-fast) vs silent corruption (fail-silent — worse); consumer lag → backpressure handling or dropped data. The architectural decisions *are* the data-quality decisions: exactly-once semantics (§3) determine whether retried messages duplicate; idempotent sinks (§7) make retries safe; and the lake/warehouse split (§7) reflects the exploration/production tension — raw data preserved for reprocessing, curated data optimized for queries [ESTABLISHED].

### 10.7 The coverage-accuracy trade-off

Every acquisition channel faces a fundamental trade-off (§4.1): *coverage* (how much of the population/frame is captured) vs *accuracy* (how precisely each observation is measured). Probability sampling maximizes coverage representativeness but is expensive per observation; administrative data offers massive coverage but uncontrolled measurement; web scraping is cheap and broad but biased toward accessible sites; sensors are precise but cover only instrumented points [ESTABLISHED]. No channel dominates — the "best" acquisition is the one whose coverage-accuracy profile matches the analysis question. This is why mixed-methods research exists: combine channels whose biases are *uncorrelated* so that triangulation cancels systematic error — the same logic as sensor fusion in robotics (CH056 §4.2) [ESTABLISHED].

## 11. Conclusion / Synthesis

Acquisition is where data science meets the world: every channel — survey, sensor, API, crawler, instrument — imposes a measurement structure whose biases and gaps propagate downstream. Sampling theory connects collection design to valid inference; streaming and ingestion engineering determine whether the data arrive intact and on time; legal and ethical constraints bound what may be collected at all. Chapters 63 and 65 inherit these biases: preparation can clean defects but cannot restore coverage, and causal methods can adjust for measured confounders but not unobserved ones.

## Cross-References

- Chapter 61 (Data Foundations and the Data Lifecycle; AIIS-13-061) — lifecycle stage this chapter operationalizes.
- Chapter 63 (Data Preparation, Integration, and Quality; AIIS-13-063) — remediation of acquisition defects.
- Chapter 65 (EDA, Visualization, and Specialized Domains; AIIS-13-065) — causal-inference methods that address selection bias introduced here.
- Chapter 68 (Channel Coding and Reliable Transmission; AIIS-14-068) — information-theoretic limits on faithful transmission, the formal analog of acquisition noise.

## References / Further Reading

- Groves, R. M., et al. (2009). *Survey Methodology*, 2nd ed. Wiley.
- Salganik, M. J. (2018). *Bit by Bit: Social Research in the Digital Age*. Princeton University Press.
- Kreps, J. (2018). *Kafka: The Definitive Guide*. O'Reilly.
- Kitchin, R. (2014). *The Data Revolution*. Sage.
- Zuboff, S. (2019). *The Age of Surveillance Capitalism*. PublicAffairs.
- Gebru, T., et al. (2021). "Datasheets for Datasets." *CACM* 64(12).
- Aczél, J., & Daróczy, Z. (1975). *On Measures of Information and Their Characterizations*. Academic Press. (sampling/entropy foundations)
