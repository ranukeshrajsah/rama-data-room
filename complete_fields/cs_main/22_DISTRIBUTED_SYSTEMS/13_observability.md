---
id: ds-13-observability
title: "Observability in Distributed Systems"
domain: distributed-systems
subdomain: operations
description: "Monitoring, logging, tracing, and alerting for distributed systems: the three pillars of observability, distributed tracing (OpenTelemetry, Jaeger, Zipkin), metrics (Prometheus, Grafana), structured logging, correlation IDs, SLI/SLO/SLA definitions, and the challenges of debugging across service boundaries."
abstract: "This treatise examines observability—the ability to understand system behavior from its outputs. It covers the three pillars: metrics (time-series data, RED/USE methods, Prometheus, Grafana), logs (structured logging, aggregation, correlation), and traces (distributed tracing, OpenTelemetry, Jaeger, Zipkin). It discusses correlation IDs and context propagation, SLI/SLO/SLA definitions and error budgets, alerting strategies (symptom-based vs cause-based), and the challenges of high-cardinality metrics, log volume, and trace sampling. It provides practical guidance for implementing observability in microservices and cloud-native systems."
keywords: [observability, monitoring, logging, tracing, OpenTelemetry, Prometheus, Grafana, SLI, SLO, distributed tracing]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "OpenTelemetry documentation; CNCF observability whitepaper"
  - "Prometheus documentation; Grafana documentation"
  - "Google SRE Book — Monitoring Distributed Systems"
  - "Charity Majors — 'Observability Engineering'"
evidence_class: widely_accepted_practice
related: [ds-12-fault-tolerance, ds-02-communication, ds-14-distributed-databases]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/13_observability.md
document_type: document
last_reviewed: 2026-11-25
---

# Observability in Distributed Systems

## 1. What is Observability?

Observability is the ability to understand a system's internal state from its external outputs. In distributed systems, it's essential because:
- **Complexity**: many services, interactions, failure modes.
- **Unknown unknowns**: can't predict all failure modes; need to discover them.
- **Debugging**: failures span service boundaries; need end-to-end visibility.

The three pillars: **metrics**, **logs**, **traces**. Modern observability combines them with high cardinality and correlation.

## 2. Metrics

Time-series numerical data about system behavior.

### 2.1 Types

- **Counter**: monotonically increasing (requests total, errors total).
- **Gauge**: can go up/down (current connections, memory usage).
- **Histogram**: distribution of values (request latency buckets).
- **Summary**: quantiles (p50, p99 latency).

### 2.2 RED Method

For services:
- **Rate**: requests per second.
- **Errors**: error rate.
- **Duration**: latency distribution.

### 2.3 USE Method

For resources:
- **Utilization**: percentage time busy.
- **Saturation**: queue length, backlog.
- **Errors**: error count.

### 2.4 Prometheus and Grafana

**Prometheus**: time-series database; pull-based scraping; PromQL query language.

```yaml
# prometheus.yml
scrape_configs:
  - job_name: 'api'
    static_configs:
      - targets: ['api:9090']
```

**Grafana**: visualization; dashboards; alerting; supports Prometheus, InfluxDB, etc.

### 2.5 Cardinality

High cardinality (many unique label combinations) explodes storage. Keep labels low-cardinality (service, endpoint, status); avoid user IDs, request IDs in metrics.

## 3. Logs

Textual records of events.

### 3.1 Structured Logging

JSON or key-value format for machine parsing:

```json
{
  "timestamp": "2024-01-15T10:30:00Z",
  "level": "INFO",
  "service": "order-service",
  "trace_id": "abc123",
  "span_id": "def456",
  "message": "Order created",
  "order_id": "ord-789",
  "user_id": "user-123"
}
```

### 3.2 Log Aggregation

- **ELK Stack**: Elasticsearch, Logstash, Kibana.
- **Loki**: Grafana's log aggregation; labels like Prometheus.
- **Cloud**: CloudWatch Logs, Azure Monitor, GCP Cloud Logging.

### 3.3 Log Levels

- **TRACE**: detailed debugging.
- **DEBUG**: development info.
- **INFO**: normal operations.
- **WARN**: potential issues.
- **ERROR**: failures.

### 3.4 Log Volume

High-volume systems generate TBs/day. Strategies:
- **Sampling**: log 1% of requests at INFO, 100% at ERROR.
- **Filtering**: drop DEBUG in production.
- **Aggregation**: pre-aggregate metrics from logs.

## 4. Distributed Tracing

Track requests across service boundaries.

### 4.1 Concepts

- **Trace**: end-to-end request journey.
- **Span**: unit of work within a trace (e.g., DB query, HTTP call).
- **Span context**: trace_id, span_id, parent_span_id propagated via headers.

### 4.2 OpenTelemetry

CNCF standard for instrumentation:

```python
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider

provider = TracerProvider()
trace.set_tracer_provider(provider)
tracer = trace.get_tracer(__name__)

with tracer.start_as_current_span("process_order") as span:
    span.set_attribute("order_id", order_id)
    # ... work ...
    with tracer.start_as_current_span("db_query") as db_span:
        result = db.query("SELECT * FROM orders WHERE id = %s", order_id)
```

### 4.3 Backends

- **Jaeger**: open-source; Uber-originated.
- **Zipkin**: Twitter-originated; simpler.
- **Tempo**: Grafana's trace backend.
- **Cloud**: AWS X-Ray, Azure Application Insights, GCP Cloud Trace.

### 4.4 Sampling

Full tracing is expensive. Strategies:
- **Head-based**: sample at start (e.g., 1% of traces).
- **Tail-based**: sample after completion based on outcome (errors, latency).

Tail-based is better for capturing interesting traces but requires buffering.

## 5. Correlation and Context

### 5.1 Correlation IDs

Unique ID per request, propagated across services. Links logs, traces, metrics.

```python
# Middleware generates correlation ID
@app.middleware("http")
async def add_correlation_id(request, call_next):
    correlation_id = request.headers.get("X-Correlation-ID", str(uuid.uuid4()))
    request.state.correlation_id = correlation_id
    response = await call_next(request)
    response.headers["X-Correlation-ID"] = correlation_id
    return response
```

### 5.2 Context Propagation

Trace context (trace_id, span_id) propagated via headers (W3C Trace Context standard):

```
traceparent: 00-0af7651916cd43dd8448eb211c80319c-b7ad6b7169203331-01
```

## 6. SLI/SLO/SLA

### 6.1 Definitions

- **SLI (Service Level Indicator)**: metric measuring service quality (e.g., request latency p99, error rate).
- **SLO (Service Level Objective)**: target for SLI (e.g., 99.9% of requests < 200ms).
- **SLA (Service Level Agreement)**: contract with penalties for SLO violations.

### 6.2 Error Budgets

Allowed failure rate: if SLO is 99.9%, error budget is 0.1%. When budget exhausted, freeze feature releases to focus on reliability.

### 6.3 Example

```yaml
# SLO definition
slo:
  name: api-availability
  sli: successful_requests / total_requests
  target: 0.999  # 99.9%
  window: 30d
```

## 7. Alerting

### 7.1 Symptom-Based vs Cause-Based

- **Symptom-based**: alert on user-facing impact (error rate, latency). Preferred—focuses on what matters.
- **Cause-based**: alert on internal metrics (CPU, memory). Useful for diagnosis but noisy.

### 7.2 Alert Fatigue

Too many alerts → ignored alerts. Strategies:
- **Severity levels**: critical (page), warning (ticket), info (log).
- **Deduplication**: group related alerts.
- **Runbooks**: link alerts to remediation steps.

### 7.3 Example Alerts

- **Critical**: error rate > 5% for 5min; p99 latency > 1s for 5min.
- **Warning**: error rate > 1% for 15min; disk usage > 80%.
- **Info**: deployment completed; config changed.

## 8. Challenges

- **Cardinality explosion**: too many label combinations → storage cost.
- **Log volume**: TBs/day → cost and noise.
- **Trace sampling**: trade-off between coverage and cost.
- **Correlation**: linking metrics, logs, traces requires consistent IDs.
- **Multi-tenancy**: isolating tenant data in shared observability stack.

## 9. Best Practices

- **Instrument early**: observability is hard to retrofit.
- **Use standards**: OpenTelemetry for vendor neutrality.
- **Structured logs**: JSON for machine parsing.
- **Low-cardinality metrics**: avoid high-cardinality labels.
- **Tail-based sampling**: capture interesting traces.
- **Symptom-based alerting**: alert on user impact, not internal metrics.
- **Runbooks**: document remediation for each alert.

## 10. Summary

Observability is essential for understanding and debugging distributed systems. Metrics provide quantitative signals; logs provide event details; traces provide end-to-end visibility. OpenTelemetry standardizes instrumentation; Prometheus/Grafana handle metrics; Loki/ELK handle logs; Jaeger/Tempo handle traces. SLI/SLO/SLA define service quality targets; error budgets balance reliability and velocity. The goal is to answer "what's happening?" and "why?" quickly when things go wrong.

## 11. The Mathematics of Percentiles and Tail Latency

Latency reporting is where observability most often misleads. Three facts every practitioner should internalize:

1. **Averages hide tails.** If 99% of requests take 10 ms and 1% take 5 s, the mean is ~60 ms—comforting and useless. Always report p50/p95/p99 (and p999 for large fleets).
2. **Percentiles do not aggregate.** The p99 of a fleet is *not* derivable from per-host p99s; you must aggregate raw samples (histograms) or use approximate quantile sketches (t-digest, DDSketch). Prometheus histograms with `histogram_quantile()` implement this correctly; averaging per-instance p99 dashboards is a classic bug.
3. **Tail amplification across hops.** If a request fans out to 100 parallel sub-requests, each with independent p99 latency, the probability that *at least one* sub-request exceeds its p99 is $1 - 0.99^{100} \approx 63\%$. The end-to-end p99 is dominated by the slowest sub-request, which is why "the database is fast" and "the page is slow" are compatible statements. Hedged requests and request coalescing exist specifically to attack this math.

**Worked example.** Service A calls services B and C in parallel; each has p99 = 100 ms, and calls are independent. A's request completes when both finish. $P[\text{both} < 100\text{ms}] = 0.99^2 = 0.9801$, so A's effective p99 for the pair is worse than either child's p99—roughly the 99.5th percentile of the child distribution. Add a third parallel dependency and it degrades further: $0.99^3 \approx 0.970$, meaning ~3% of requests exceed 100 ms somewhere. This is why dependency-count reduction is a first-order latency optimization.

## 12. Cardinality: The Storage-Cost Equation

Metrics storage cost scales with *series count*: `series = label_combinations × scrape_interval_factor`. A service exposing `http_requests_total{service, endpoint, method, status}` with 50 endpoints, 4 methods, and 5 statuses yields 1000 series per instance; at 1000 instances that is one million series—manageable. Add `user_id` as a label and it becomes unbounded: each user multiplies series count.

Rules that keep systems sane:

- **Labels must be bounded and low-cardinality:** service, endpoint template (not raw URL with IDs), method, status class, region, version.
- **IDs belong in logs and traces, not metrics.** Correlate via trace_id; do not put trace_id in a metric label.
- **Recording rules pre-aggregate:** compute `sum by (service) (rate(http_requests_total[5m]))` at scrape time rather than storing raw high-cardinality series and aggregating at query time.
- **Exemplars** link a metric sample to a specific trace ID without exploding cardinality—one exemplar per scrape per series is the standard pattern.

## 13. Tracing Deep Dive

### 13.1 Span anatomy

A span records: operation name, start/end timestamps, status, attributes (key-value metadata), events (timestamped annotations inside the span), links (to other traces), and kind (server/client/producer/consumer). The W3C Trace Context `traceparent` header format—`version-trace_id-parent_id-flags`—is the wire standard; OpenTelemetry also propagates `tracestate` for vendor-specific data.

### 13.2 Sampling strategies compared

| Strategy | Mechanism | Pros | Cons |
|---|---|---|---|
| Always | 100% | complete data | prohibitive cost/volume |
| Head-based | decide at trace start | cheap, simple | misses rare-but-important traces |
| Tail-based | decide after completion | captures errors/slow traces | requires buffering whole trace |
| Rate + rules | e.g., 1% baseline + 100% of errors | balanced | needs backend support |
| Adaptive | adjust rate to volume budget | stable cost | complex to tune |

Tail-based sampling is the gold standard for debugging (you keep exactly the traces that hurt) but requires either a tracing backend that buffers (Jaeger collector with sampling extensions, Grafana Tempo) or an agent-side decision delay.

### 13.3 Trace analysis queries

With traces you can answer questions metrics cannot: "which span consumed the 2 s?", "did the retry duplicate the downstream call?", "which service introduced the error?". Practical patterns: flame graphs of slow traces, error-rate-by-span heatmaps, and "trace diffing" (compare a fast vs. slow trace of the same operation).

## 14. Logs: From Text to Events

Structured logging turns logs into queryable events. Beyond JSON formatting:

- **Log levels as sampling knobs:** DEBUG in dev, INFO in prod, ERROR always. Dynamic log-level changes (per-service, via config or API) let you temporarily raise verbosity on one service during an incident without redeploying.
- **PII and secrets hygiene:** logs are a top exfiltration path. Scrub authorization headers, tokens, and personal data at the logging library level, not by convention.
- **Correlation completeness:** every log line should carry `service`, `trace_id`, `span_id`, `level`, `timestamp` (UTC, ms precision), and a message. Missing trace_id breaks the log↔trace join that makes observability useful.
- **Cost control:** at 10k req/s with one log line each, you generate ~864M lines/day. Sample INFO at 1–10%, keep WARN/ERROR at 100%, and prefer metrics for anything you would alert on anyway—alerts on logs are expensive and brittle compared to metric-based alerts.

## 15. SLI/SLO Engineering

Turning SLOs into engineering practice:

- **Choose SLIs users feel:** availability = fraction of requests that succeed *from the user's perspective* (including client-side timeouts and 5xx), not server uptime. Latency SLI = fraction of requests faster than a threshold (e.g., 99% under 300 ms).
- **Window and burn rate:** evaluate SLOs over rolling windows (30 days typical). Multi-window burn-rate alerting fires early when the error budget is being consumed fast (e.g., 14.4× budget burn over 1 h AND 6× over 6 h) rather than waiting for the monthly budget to drain.
- **Error budget policy:** when budget remains, ship features freely; when exhausted, freeze non-reliability work. The budget converts reliability from an argument into a resource allocation mechanism.
- **SLI pitfalls:** counting only server-side successes (misses client timeouts), measuring latency at the load balancer (misses app-level slowness), and defining availability per-instance instead of per-request (one instance can be down while users see 100% success).

## 16. Debugging Methodology

A repeatable loop for distributed incidents:

1. **Symptom:** what do users see? (error rate, latency, specific feature)
2. **Scope:** which services/regions/tenants? Use metric labels and trace sampling to bisect.
3. **Correlate:** find a failing trace_id; follow it across services via the trace backend.
4. **Isolate:** identify the first span where latency/errors appear; check its downstream dependencies.
5. **Hypothesize & verify:** form a theory (deploy? config? dependency? traffic spike?), check the relevant dashboard/log, and validate with a targeted query—not vibes.
6. **Mitigate then diagnose:** if user impact is ongoing, roll back, shed load, or fail over *first*; root-cause analysis continues after stability returns.

## 17. Exercises

1. **Percentile computation.** Given latencies `[1,2,3,...,100]` ms for 100 requests, compute p50, p95, p99 by the nearest-rank method. If the service adds one 5000 ms outlier, recompute the mean and p99 and explain which metric better reflects user experience.
2. **Cardinality audit.** A metric `orders_total{tenant_id, user_id, order_id, status}` is proposed. Identify which labels must be removed and what the resulting series count is for 200 tenants × 10 statuses.
3. **Trace sampling design.** Design a sampling policy for a service doing 50k req/s where you want ≥99.9% of *errors* captured and total trace volume ≤ 1% of requests. Specify head vs. tail sampling and the backend requirement.
4. **SLO math.** An SLO targets 99.9% availability over 30 days. Compute the error budget in minutes. If the service runs at 99.5% for one day, what fraction of the monthly budget is consumed?
5. **Incident walkthrough.** Users report checkout timeouts. Metrics show payment-service p99 up 10×; traces show the `charge` span slow but `auth` and `inventory` normal. List three hypotheses and the specific query/log that would confirm or refute each.

## 18. Alert Design and On-Call Health

Alerting is where observability either pays for itself or burns out the team. The failure mode to avoid is *alert fatigue*: a pager that fires 40 times a day trains engineers to ignore it, including the one page that mattered.

**Alert taxonomy.**

- **Page (SEV1/SEV2):** user-facing impact now—error rate above budget burn, SLO violation imminent, data loss risk. Every page must have an acknowledged runbook and an owner.
- **Ticket (SEV3):** degraded but not urgent—capacity trends, certificate expiry in 7 days, elevated-but-tolerable latency. Created automatically, worked in business hours.
- **Log/informational:** events worth recording (deploys, config changes, autoscaling actions) with no response required.

**Design rules.**

1. **Alert on symptoms, investigate causes.** "Checkout error rate > 2% for 5 min" pages; "CPU > 80%" does not (CPU is a cause, not a symptom—80% CPU with fast responses is fine).
2. **Require sustained breach.** `for: 5m` durations filter blips; a single-sample spike is noise until proven otherwise.
3. **Make every alert actionable.** If the runbook says "investigate," the alert is incomplete. Include: what broke, blast radius, first three diagnostic commands, and the likely mitigations (rollback, scale, failover).
4. **Measure alert quality.** Track pages per week per engineer, mean time to acknowledge, and false-positive rate. If pages exceed ~2–3 per engineer per week sustained, the alert set needs pruning.

**On-call sustainability.** Follow-the-sun rotations for global services, a hard cap on pages per shift, and post-incident reviews that treat alert noise as a bug. Burnout is a reliability problem: exhausted on-call engineers miss the real incident.

## 19. Observability Economics

Observability is a cost center that must justify itself:

- **Retention tiers.** Hot storage (queryable, full fidelity) for 7–30 days; warm for 90 days; cold/archive for compliance. Most debugging happens within 24 h of an incident.
- **Sampling math.** At 100k traces/day with 100 spans each, unsampled storage is ~10M spans/day. A 1% head sample plus 100% error capture typically retains >95% of diagnostic value at ~1% of the cost.
- **Rightsizing.** Review cardinality quarterly; every new label dimension multiplies cost. Delete dashboards nobody opens—Grafana/Prometheus usage metrics exist for this.
- **Build vs. buy.** Open-source stacks (Prometheus+Grafana+Loki+Tempo or the OTel Collector) are cheap at moderate scale but require operational effort; commercial platforms (Datadog, Honeycomb, New Relic) charge per host/GB and buy reduced toil. The crossover is usually team size vs. scale, not feature count.

## 20. Instrumentation Patterns That Pay Off

Where to place instrumentation determines whether observability answers questions or just produces noise:

- **At trust boundaries.** Instrument every ingress (load balancer, API gateway, message consumer) and every egress (DB call, HTTP client, queue publish). Internal function calls are usually not worth spans; boundaries are where failures and latency actually enter the system.
- **Around every retry and timeout.** Retries and hedged requests are invisible in happy-path traces but dominate incident timelines. Record attempt count, backoff delay, and which attempt succeeded as span attributes.
- **On queue consumers.** For async systems, measure queue depth, consumer lag, and end-to-end latency (enqueue timestamp → dequeue timestamp), not just processing time. A healthy consumer with a growing queue is a failing system.
- **Business-level spans.** A `checkout` span that wraps payment+inventory+notification lets you answer "how long does checkout take?" without stitching three traces together. Sprinkle a few business-meaningful spans through critical flows.
- **Deploy markers.** Annotate dashboards and traces with deploy/version boundaries. The single most common debugging question—"did this start with the last deploy?"—should be answerable in one click.

## 22. Observability Anti-Patterns

- **Dashboard-driven development:** building dashboards because they look comprehensive rather than because they answer known questions.
- **Alerting on causes:** paging on CPU/memory instead of user-facing symptoms.
- **Unbounded label sets:** user IDs, order IDs, or raw URLs as metric labels.
- **Logging instead of metrics:** emitting a log line per request and planning to aggregate later—metrics should be emitted directly.
- **Tracing without sampling strategy:** collecting 100% of traces "just in case" and drowning in cost.
- **No correlation IDs:** logs, metrics, and traces that cannot be joined together.

## 23. Further Reading

- Majors, Fong-Jones & Miranda, *Observability Engineering* (O'Reilly 2022)—the modern treatise.
- Google SRE Book, "Monitoring Distributed Systems"—symptom-based monitoring and the four golden signals.
- OpenTelemetry documentation and the W3C Trace Context specification.
- Prometheus documentation on histograms and `histogram_quantile`—correct percentile aggregation.
- Hohpe & Woolf, *Enterprise Integration Patterns*—correlation and message tracing foundations.
- Sigelman et al., "Dapper, a Large-Scale Distributed Systems Tracing Infrastructure" (Google, 2010)—the seminal tracing paper.
