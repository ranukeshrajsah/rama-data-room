---
id: dsci-02-collection
title: "Data Collection"
domain: data-science
subdomain: data-engineering
description: "Acquiring data for analysis: internal databases and warehouses, APIs and web scraping, log files, IoT/sensor data, third-party data sources, surveys, and data lakes. Covers extraction methods, API design considerations, rate limiting, data licensing, and ethical/legal constraints."
abstract: "This treatise covers the first stage of the data science lifecycle: obtaining data. It surveys internal sources (relational databases, data warehouses, operational systems), external sources (public APIs, web scraping, government open data, commercial data providers), and generated sources (logs, sensors, IoT, user-generated content). It discusses API-based extraction (REST, GraphQL, pagination, rate limits, authentication), web scraping (robots.txt, ToS, technical challenges), log collection (application logs, access logs, event streams), and streaming ingestion (Kafka, Kinesis). It addresses legal and ethical constraints: GDPR, CCPA, terms of service, robots.txt, data licensing, and PII handling. It provides practical guidance for building reliable data collection pipelines."
keywords: [data collection, APIs, web scraping, data sources, data lakes, ingestion, GDPR, PII]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Provost & Fawcett — Data Science for Business, Ch. 2"
  - "GDPR, CCPA regulations; robots.txt specification"
  - "Requests, BeautifulSoup, Scrapy documentation"
evidence_class: widely_accepted_practice
related: [dsci-01-foundations, dsci-07-pipelines, dsci-10-quality-governance]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/02_data_collection.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Collection

## 1. Sources of Data

### 1.1 Internal Data

Data already owned by the organization:

- **Transactional databases**: orders, users, payments (PostgreSQL, MySQL).
- **Data warehouses**: curated analytics data (Snowflake, BigQuery).
- **Application logs**: user actions, errors, performance metrics.
- **CRM/ERP systems**: customer, sales, inventory data.
- **Product analytics**: clickstreams, feature usage, A/B test results.

Internal data is usually highest quality and most relevant; access requires permissions and coordination.

### 1.2 External Data

Data from outside the organization:

- **Public APIs**: government data (data.gov, World Bank), weather, financial markets, social media.
- **Web scraping**: extracting data from websites without APIs.
- **Open datasets**: Kaggle, UCI ML Repository, Hugging Face, government portals.
- **Commercial providers**: Experian, Acxiom, Bloomberg, specialized vendors.
- **Research datasets**: academic papers, shared research data.

### 1.3 Generated Data

Data created by systems:

- **IoT/sensors**: temperature, motion, industrial equipment.
- **User-generated content**: reviews, comments, social posts.
- **Server logs**: access logs, application logs, audit trails.
- **Event streams**: clicks, transactions, sensor readings (Kafka, Kinesis).

## 2. Extraction Methods

### 2.1 Database Queries

SQL extraction from relational databases:

```sql
SELECT customer_id, order_date, amount
FROM orders
WHERE order_date >= '2024-01-01'
  AND status = 'completed';
```

Considerations: query performance on large tables, read replicas for heavy extraction, incremental extraction (watermarks) for ongoing sync.

### 2.2 REST APIs

Most common external data source. Key considerations:

- **Authentication**: API keys, OAuth 2.0, JWT tokens.
- **Pagination**: cursor-based (preferred) vs offset-based.
- **Rate limiting**: requests per second/minute; backoff strategies.
- **Error handling**: retries, exponential backoff, circuit breakers.
- **Data formats**: JSON (most common), XML, CSV.

```python
import requests

response = requests.get(
    "https://api.example.com/data",
    headers={"Authorization": "Bearer TOKEN"},
    params={"page": 1, "limit": 100}
)
data = response.json()
```

### 2.3 GraphQL APIs

Client specifies exact fields needed; single endpoint; reduces over-fetching. More complex than REST but efficient for nested data.

### 2.4 Web Scraping

Extracting data from websites programmatically:

```python
import requests
from bs4 import BeautifulSoup

html = requests.get("https://example.com/products").text
soup = BeautifulSoup(html, "html.parser")
products = soup.select(".product-card")
for p in products:
    name = p.select_one(".name").text
    price = p.select_one(".price").text
```

**Legal/ethical**: respect robots.txt, terms of service, rate limits; don't scrape personal data without consent; some sites prohibit scraping in ToS.

**Technical challenges**: JavaScript rendering (use Selenium/Playwright), anti-bot measures (CAPTCHAs, IP blocking), changing page structure.

### 2.5 Log Collection

- **Application logs**: structured logs (JSON) from applications.
- **Access logs**: web server logs (Apache, Nginx).
- **System logs**: OS, database logs.
- **Tools**: Fluentd, Logstash, Filebeat for collection; ELK/Loki for storage.

### 2.6 Streaming Ingestion

Real-time data via message streams:

- **Kafka/Kinesis**: high-throughput event streams.
- **Pub/Sub**: Google Cloud Pub/Sub, AWS SNS/SQS.
- **IoT protocols**: MQTT, CoAP for sensor data.

## 3. Data Lakes and Warehouses

### 3.1 Data Lake

Raw data stored in object storage (S3, ADLS, GCS) in open formats. Schema-on-read; flexible; cheap storage. See treatise 14 (warehousing).

### 3.2 Data Warehouse

Curated, structured data optimized for analytics. Schema-on-write; SQL queryable. Snowflake, BigQuery, Redshift.

### 3.3 Lakehouse

ACID tables on lake storage (Delta Lake, Iceberg, Hudi); combines lake flexibility with warehouse guarantees.

## 4. Legal and Ethical Considerations

### 4.1 Regulations

- **GDPR (EU)**: personal data protection; consent, right to erasure, data portability.
- **CCPA/CPRA (California)**: consumer privacy rights; opt-out of sale.
- **HIPAA (US)**: healthcare data protection.
- **COPPA**: children's online privacy.

### 4.2 Best Practices

- **PII identification**: know what personal data you're collecting.
- **Consent**: obtain consent where required.
- **Minimization**: collect only needed data.
- **Retention**: define and enforce data retention policies.
- **Anonymization**: remove or hash PII where possible.
- **Terms of service**: respect website/API ToS.

### 4.3 robots.txt

Websites declare crawling rules in robots.txt; ethically and often legally should respect it. Not legally binding but signals intent.

## 5. Data Quality at Collection

Even at collection, ensure quality:

- **Validation**: check data types, ranges, formats on ingestion.
- **Deduplication**: avoid duplicate records.
- **Completeness**: monitor missing fields.
- **Timeliness**: ensure data is current.
- **Provenance**: track where data came from, when collected.

## 6. Practical Tips

- **Start with internal data**: highest quality, most relevant.
- **Document sources**: metadata about origin, collection method, date.
- **Version datasets**: track changes over time.
- **Automate collection**: pipelines for recurring extraction.
- **Monitor APIs**: watch for schema changes, deprecations.
- **Respect rate limits**: don't overwhelm APIs; use caching.

## 7. Summary

Data collection is the foundation of data science: without data, no analysis. Sources range from internal databases to external APIs, web scraping, logs, and IoT. Methods include SQL queries, REST/GraphQL APIs, web scraping, log aggregation, and stream ingestion. Legal and ethical constraints (GDPR, CCPA, ToS) are critical. Quality must be ensured from the start. The collection strategy determines what analyses are possible—choose sources that align with the problem and constraints.

## Part II — Collection in Depth

### 8. Evaluating a Data Source

Before committing to a source, score it on five dimensions:

| Dimension | Questions to ask |
|---|---|
| **Coverage** | Does it contain the entities, attributes, and time range the problem needs? A perfect API is useless if it lacks the field you need. |
| **Freshness** | How current is the data? Daily batch vs streaming changes which analyses are possible. |
| **Granularity** | Is data at the right level? Order-level vs customer-level aggregates constrain what questions can be answered. |
| **Access and cost** | Rate limits, licensing fees, compute cost of extraction, and ongoing maintenance burden. |
| **Legal/ethical** | Consent, ToS, regulations, retention limits — can you actually use this data for the intended purpose? |

A common mistake is choosing a source for its prestige rather than its fit. A scraped dataset with 90% field coverage beats an "authoritative" API missing the critical attribute.

### 9. API Extraction Patterns

#### 9.1 Pagination

Two dominant patterns:

- **Offset/limit**: `?page=2&limit=100`. Simple but slow at depth — databases must count/skip rows, and results shift if data changes between requests (records inserted mid-scrape cause duplicates or omissions).
- **Cursor/keyset**: `?after=eyJpZCI6MTAwfQ==` or `?last_id=1042`. The server returns a token pointing at the last record; stable under concurrent writes and faster at scale. **Prefer cursor pagination whenever available.**

```python
def fetch_all(endpoint, params=None, cursor_key="next_cursor"):
    results = []
    cursor = None
    while True:
        page_params = dict(params or {})
        if cursor:
            page_params[cursor_key] = cursor
        resp = requests.get(endpoint, params=page_params, timeout=30)
        resp.raise_for_status()
        body = resp.json()
        results.extend(body["data"])
        cursor = body.get(cursor_key)
        if not cursor:
            return results
```

#### 9.2 Incremental Extraction

Full extracts are wasteful once pipelines are productionized. Maintain a **high-water mark** — the maximum timestamp or ID seen — and request only newer records:

```sql
SELECT * FROM orders
WHERE updated_at > :last_watermark
ORDER BY updated_at;
```

Subtleties: clock skew between source and extractor, late-arriving updates (a record modified after its `updated_at` window passed), and deletes (incremental extracts miss deletions unless the source exposes a delete feed or soft-delete flags). Many systems solve this with **change data capture (CDC)** — reading the database's write-ahead log directly — which captures inserts, updates, and deletes uniformly.

#### 9.3 Rate Limiting and Backoff

APIs typically express limits as requests-per-second or per-day, sometimes per-endpoint. Respect them via:

- **Token bucket / leaky bucket** client-side throttling.
- **Exponential backoff with jitter** on 429/5xx responses: wait `base * 2^attempt + random` seconds. Jitter prevents synchronized retry storms when many clients hit the same limit.
- **Circuit breakers**: after repeated failures, stop calling for a cooldown rather than hammering a degraded API.

```python
def fetch_with_backoff(url, max_retries=5):
    for attempt in range(max_retries):
        try:
            r = requests.get(url, timeout=30)
            if r.status_code == 429:
                retry_after = float(r.headers.get("Retry-After", 2 ** attempt))
                time.sleep(retry_after + random.uniform(0, 1))
                continue
            r.raise_for_status()
            return r.json()
        except requests.RequestException:
            if attempt == max_retries - 1:
                raise
            time.sleep((2 ** attempt) + random.uniform(0, 1))
```

### 10. Web Scraping: Technical Depth

Beyond the BeautifulSoup example in Section 2.4, production scraping involves:

- **Robots.txt semantics**: parsed per RFC 9309; `User-agent` groups, `Allow`/`Disallow` path prefixes, `Crawl-delay`. Tools like `urllib.robotparser` or the `protego` library evaluate whether a URL is permitted.
- **JavaScript rendering**: many modern sites are SPAs. Headless browsers (Playwright, Selenium) execute JS but are 10–100× slower and heavier than HTTP clients. Strategy: try plain HTTP first; fall back to a headless browser only for JS-dependent pages.
- **Session state**: cookies, CSRF tokens, and login flows. Maintain a `requests.Session` to persist cookies across requests.
- **Anti-bot measures**: IP rate limiting, TLS fingerprinting (JA3), CAPTCHAs, honeypot links. Legitimate scraping respects rate limits and identifies itself via User-Agent; circumventing access controls may violate the Computer Fraud and Abuse Act (US) and similar laws — legality is jurisdiction- and purpose-dependent and should be reviewed with counsel.
- **Structured data shortcuts**: many pages embed JSON-LD (`<script type="application/ld+json">`) or expose sitemaps (`/sitemap.xml`) listing all URLs — often far more reliable than parsing HTML.

### 11. Streaming Ingestion Fundamentals

For event data, the dominant pattern is **log-based ingestion**: producers append events to a durable, ordered log; consumers read at their own pace. Kafka is the canonical example.

Key concepts:

- **Topics and partitions**: a topic is divided into partitions for parallelism; ordering is guaranteed only within a partition. Choose a partition key (e.g., `customer_id`) to keep related events ordered.
- **Consumer groups**: consumers in a group split partitions among themselves — horizontal scaling without duplicate processing.
- **Offsets**: each consumer tracks its position; committing an offset marks "processed up to here." Committing after processing gives at-least-once; the consumer must be idempotent.
- **Retention**: logs retain events for a configured period, enabling replay — a key property for recovery and reprocessing.

```python
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "orders",
    bootstrap_servers="localhost:9092",
    group_id="analytics-01",
    value_deserializer=lambda b: json.loads(b.decode("utf-8")),
    enable_auto_commit=False,   # commit manually after processing
)
for msg in consumer:
    process(msg.value)
    consumer.commit()          # at-least-once; dedupe downstream
```

### 12. Worked Example: Building a Reliable Collection Job

Suppose a daily job pulls yesterday's orders from a vendor API. A production-grade implementation:

1. **Snapshot the window**: compute the UTC date range once at job start, so a run crossing midnight doesn't double-count.
2. **Fetch with pagination and backoff**: cursor pagination; exponential backoff on 429/5xx; abort the run if >5% of pages fail.
3. **Validate on arrival**: check schema (required fields present, types correct), row-count sanity bounds (e.g., within 50–200% of trailing 7-day median), and checksum if the API provides one.
4. **Write immutably**: land raw JSON/CSV files in object storage partitioned by `dt=YYYY-MM-DD` — never overwrite prior days.
5. **Record provenance**: store run metadata (request count, bytes, API version, errors) alongside the data.
6. **Alert on anomalies**: page the on-call if validation fails; do not silently write partial data.

This pattern — land raw, validate, alert — is the collection-layer counterpart of the cleaning and pipeline practices in later treatises.

### 13. Data Licensing and Provenance

External data is rarely free of obligations. Commercial datasets come with licenses specifying permitted uses, redistribution rights, attribution requirements, and sometimes exclusivity or field-of-use restrictions. Government open data is typically public domain or under open licenses, but "open" varies by jurisdiction and dataset — some require attribution, some prohibit commercial use, and some contain third-party data with separate terms.

Two practices protect the organization:

- **License registry**: maintain a record of every external dataset — source, license text, date acquired, permitted uses, and renewal/expiry dates. Ambiguous or missing licenses should be escalated, not assumed.
- **Provenance tracking**: every derived dataset should record its upstream sources, so that if a license is revoked or a source is found defective, the blast radius can be assessed. Modern data catalogs (DataHub, OpenMetadata, Amundsen) formalize this lineage.

### 14. The Cost of Collection Decisions

Collection choices have long tails. A decision to scrape a site without an API creates a permanent maintenance obligation — every redesign of that site breaks the pipeline. A decision to buy a commercial feed creates recurring cost and vendor dependency. A decision to build on an undocumented internal API creates fragility when the owning team refactors.

Before collecting, ask: **what happens when this source changes or disappears?** The most resilient pipelines treat sources as replaceable components behind a stable interface — the collection layer outputs a canonical schema, so swapping a vendor API for a scraped equivalent (or vice versa) requires no downstream changes.

### 15. Monitoring Collection Health

Collection pipelines fail silently more often than they fail loudly. A vendor API can return HTTP 200 with an empty payload; a schema change can drop a field without erroring; rate limits can throttle throughput so gradually that a daily job finishes but misses its freshness SLA.

Effective monitoring tracks four signals:

- **Volume**: rows received per run vs a trailing baseline. A 50% drop is a red flag even if the job "succeeded."
- **Freshness**: time since the newest record's event timestamp. This catches upstream stalls that row counts miss.
- **Schema**: column names, types, and nullability vs the expected contract. Schema drift should alert, not silently propagate.
- **Distribution**: basic statistics (min/max/mean/null rate per key column) vs historical ranges — a sudden shift in `amount` distribution may indicate a units change upstream (cents vs dollars).

Tools range from simple checks embedded in the pipeline to dedicated observability platforms (Monte Carlo, Bigeye, Anomalo). The discipline matters more than the tool: every collection job should have explicit expectations and someone paged when they're violated.

### 16. Collection Strategy Selection

Choosing how to acquire data is a design decision with trade-offs, not a default:

- **Push vs pull**: most collection is pull-based (you request data). Push-based (webhooks, event notifications) inverts latency — data arrives when it happens rather than on your schedule — at the cost of needing always-on receivers and handling out-of-order delivery.
- **Batch vs incremental**: full extracts are simpler and self-healing (they correct accumulated drift); incremental extracts are cheaper but accumulate errors silently. A common hybrid: incremental daily, full weekly, with reconciliation checks.
- **Synchronous vs asynchronous**: direct API calls block on the source's availability; queue-based ingestion decouples them, trading immediate consistency for resilience.

Document the choice and its failure modes. The team that understands *why* a pipeline pulls nightly rather than streaming will debug it faster than the team that inherited it.

### 17. Exercises

1. **Source evaluation.** Choose a public dataset relevant to a hypothetical project (e.g., housing prices). Score it on the five dimensions in Section 8 and write a one-paragraph recommendation.
2. **Pagination design.** For an API that only supports offset pagination, describe how you would detect and handle the duplicate/omission problem when records are inserted during a multi-page fetch.
3. **Scraping ethics.** Find a website's robots.txt and terms of service. Determine whether a hypothetical scraping project for price comparison would comply, and identify the legal risks.
4. **Kafka design.** Design a topic layout for an e-commerce event stream (orders, clicks, inventory updates). Choose partition keys and justify them.
5. **Incremental extraction.** Given a `users` table with `updated_at` timestamps, write the extraction query and explain how you'd handle late updates and deletions.

### 14. Further Reading

- *Designing Data-Intensive Applications* (Kleppmann), chapters on messaging systems and stream processing.
- RFC 9309 (Robots Exclusion Protocol) and the relevant platform terms of service.
- *Web Scraping with Python* (Mitchell) for practical scraping techniques.
- AWS/Kafka documentation on consumer groups, offsets, and delivery semantics.

## Closing Checklist

A reliable data collection practice verifies:

- [ ] Every source has documented coverage, freshness, granularity, cost, and legal status.
- [ ] Pagination uses cursor-based methods where available; backoff handles rate limits.
- [ ] Incremental extraction tracks watermarks and reconciles with periodic full snapshots.
- [ ] Web scraping respects robots.txt, terms of service, and rate limits; legal review completed for ambiguous cases.
- [ ] Streaming ingestion uses durable logs (Kafka/Kinesis) with explicit offset management.
- [ ] Raw data lands immutably in object storage with provenance metadata.
- [ ] Validation checks (volume, freshness, schema, distribution) run on every collection.
- [ ] Alerts fire on anomalies; silent failures are impossible by design.
- [ ] Data licenses and retention policies are documented in a registry.

Collection is where data quality begins. A pipeline that lands clean, well-documented, legally-compliant raw data makes every downstream stage easier; one that lands messy, unlicensed, or silently-failing data makes everything downstream harder.

**Key takeaways.** Choose sources by fit, not prestige. Prefer cursor pagination, exponential backoff, and incremental extraction with watermarks. Respect robots.txt, terms of service, and rate limits — legal and ethical compliance is not optional. Land raw data immutably with provenance; validate on arrival; alert on anomalies. Monitor freshness, volume, schema, and distribution continuously. The collection strategy determines what analyses are possible — invest accordingly. When in doubt, start with internal data and expand outward deliberately. Document every choice — the collection strategy is part of the project's institutional knowledge and determines reproducibility, auditability, legal compliance, and the ability to re-run analyses months later without surprises or ambiguity for future analysts and auditors alike.
