---
id: net-015
title: "Quality of Service and Network Performance Engineering"
domain: computer_networks
subdomain: performance
abstract: "QoS architectures (IntServ/RSVP, DiffServ/DSCP/EF), traffic engineering, buffer management (AQM, CoDel), the bandwidth-delay product, measurement methodology (ping, iperf, MTR), and capacity planning for modern networks."
keywords: [QoS, DiffServ, IntServ, RSVP, DSCP, EF, AF, traffic engineering, MPLS, AQM, CoDel, bufferbloat, BDP]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["RFC 2475, An Architecture for Differentiated Services", "RFC 3246, The Use of the DSCP", "RFC 2597, Assured Forwarding PHB Group", "RFC 3247, Extensions to RSVP", "RFC 7560, Bulk Congestion Control for the V2XR", "Kurose & Ross, Computer Networking"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/15_qos_performance.md
document_type: document
last_reviewed: 2026-11-25
---

# Quality of Service and Performance Engineering

## 1. Why QoS exists

Best-effort IP gives every packet equal treatment — fine for web browsing, terrible for VoIP, video conferencing, and real-time gaming where latency and jitter matter more than throughput. QoS mechanisms prioritize, shape, and police traffic to meet service requirements.

## 2. IntServ: integrated services (the failed approach)

IntServ (RFC 1633, 1994) used **RSVP** (Resource Reservation Protocol) to signal per-flow resource reservations along the path — each router reserves bandwidth/queues for the flow. Problems: doesn't scale (per-flow state in every router), requires endpoint cooperation, and the Internet's best-effort success made guaranteed service unnecessary for most traffic. IntServ survives in MPLS-TE and RSVP-TE variants in carrier networks, not the public Internet.

## 3. DiffServ: differentiated services (the deployed approach)

DiffServ (RFC 2475) classifies packets into a small number of **behavior aggregates** marked in the **DSCP** field (6 bits of the former ToS/traffic-class byte) — no per-flow state in routers, just per-class queuing and dropping:

- **EF (Expedited Forwarding, DSCP 46)**: low-latency, low-loss, bounded jitter — for VoIP/video. Policed to prevent starvation.
- **AF (Assured Forwarding, RFC 2597)**: four classes × three drop precedences — guaranteed-ish service with graceful degradation under congestion (AF drops low-precedence packets first).
- **CS (Class Selector)**: legacy ToS compatibility.
- **BE (Best Effort)**: default, everything else.

Deployment reality: DiffServ works inside enterprise networks and ISP cores; across the public Internet it's inconsistently honored. End-to-end QoS requires every AS on the path to honor markings — mostly absent.

## 4. Traffic engineering

Beyond per-packet QoS, networks optimize *where* traffic flows:

- **MPLS-TE**: constraint-based routing (bandwidth, affinity) steering flows onto engineered paths — carrier backbone staple.
- **Segment Routing**: source-routed paths via segment lists (SR-MPLS labels or SRv6 SIDs) — simpler than RSVP-TE, controller-driven.
- **SD-WAN**: overlays that dynamically select paths (MPLS, broadband, LTE) per application — enterprise WAN replacement.
- **Anycast**: routes users to the nearest instance — used by CDNs and DNS for both performance and DDoS absorption.

## 5. Buffer management and AQM

Buffers absorb bursts but cause bufferbloat when oversized. Active Queue Management drops/marks *before* buffers fill:

- **RED**: probabilistic early dropping.
- **CoDel**: drops when packet sojourn time exceeds ~5 ms target — directly controls delay.
- **PIE**: proportional-integral controller for queue delay.
- **FQ-CoDel / CAKE**: flow isolation + CoDel — prevents bulk flows from starving interactive ones.
- **ECN**: endpoints mark congestion without loss; DCTCP uses it for data-center precision.

Modern routers increasingly ship CoDel/FQ-CoDel/CAKE as defaults — bufferbloat is being engineered out at the edge.

## 6. The bandwidth-delay product

BDP = bandwidth × RTT — the amount of data "in flight" needed to fill the pipe. A 10 Gbps transatlantic link (~100 ms RTT) has BDP ≈ 125 MB — TCP needs windows that large to saturate it (window scaling makes this possible). BDP determines: required buffer sizes (should be ~BDP for full utilization, but smaller with AQM), TCP window requirements, and why long-fat networks need modern congestion control.

## 7. Measurement methodology

Performance engineering is measurement-driven:

- **ping/ICMP**: RTT and loss baseline (but ICMP may be deprioritized — use TCP-based probes).
- **iperf3**: TCP/UDP throughput testing — measures goodput, not just link rate.
- **traceroute/mtr**: hop-by-hop latency/loss identification.
- **SNMP**: interface counters, CPU, memory on network devices.
- **NetFlow/IPFIX/sFlow**: traffic matrices — who talks to whom.
- **Synthetic monitoring**: continuous probing from multiple vantage points.
- **RUM (Real User Monitoring)**: actual user experience metrics — the ground truth.

Key metrics: latency (RTT, processing delay, serialization), jitter (variance), loss rate, throughput/goodput, and derived: MOS for voice, rebuffering for video.

## 8. Service level objectives and measurement

QoS is meaningless without measurement. Service Level Objectives (SLOs) define targets: latency percentiles (p50/p95/p99), packet loss rates, availability percentages ("five nines" = 99.999%). Error budgets quantify how much unreliability is acceptable — when the budget is exhausted, freeze feature development to improve reliability. This SRE discipline applies to network performance as much as application performance.

Network-specific SLOs: interface utilization <70%, BGP convergence <30s, DNS resolution <50ms, end-to-end latency <100ms for interactive apps. Measuring against SLOs requires the telemetry described in the monitoring treatise — SNMP, flow data, synthetic probes, and RUM.

## 9. Capacity planning

- Size links for peak × headroom (~30–50% utilization target on access, higher in cores).
- Plan for growth: traffic doubles roughly every 1–2 years historically; video/AI workloads accelerate this.
- Model failure scenarios: what happens when a link/node fails? (N+1 redundancy minimum.)
- Cost vs performance: over-provisioning is simpler than QoS engineering but expensive; hybrid approaches dominate.

## 10. Traffic shaping and policing

QoS enforcement mechanisms:

- **Traffic shaping**: delay packets to smooth bursts — token bucket, leaky bucket algorithms.
- **Policing**: drop or mark packets exceeding rate — enforcement.
- **Queue management**: priority queues (EF first), weighted fair queuing (AF classes).
- **Link scheduling**: WRR, DWRR, WFQ — fair bandwidth allocation.

These mechanisms implement QoS policies — DiffServ markings guide classification, but shaping/policing enforces limits.

## 11. Summary

QoS attempts to give the Internet the service differentiation it wasn't designed for: IntServ's per-flow reservations lost to DiffServ's class-based marking, which works intra-domain but not end-to-end. Traffic engineering steers flows; AQM controls queue delay; BDP math tells you what "fast enough" means. Performance engineering ultimately means measuring relentlessly and provisioning for the peak, not the average.

## 12. DiffServ architecture in depth

DiffServ (RFC 2474/2597) provides class-based QoS without per-flow state:

- **Classification**: edge devices mark packets with a **DSCP** (6-bit codepoint in the IP header's former TOS byte) — EF (46, expedited forwarding), AF11/AF12/AF13... (assured forwarding classes with drop precedence), CS (class selectors), BE (best effort).
- **Per-hop behavior (PHB)**: interior routers honor markings via configured queuing/scheduling — EF gets priority queue, AF classes get guaranteed minimum bandwidth with WRED drop profiles, BE gets leftovers.
- **Domain boundary**: markings are meaningful only within a DiffServ domain — at borders, markings must be rewritten (ingress/egress policies) because a customer can't be trusted to mark EF for everything.
- **SLA mapping**: providers map customer traffic to DSCPs per contract — the economic model that makes QoS a sellable service.

IntServ/RSVP (per-flow reservation, RFC 2205/2210) lost because it required state in every router — doesn't scale to Internet size. DiffServ's class-based approach scales but loses end-to-end guarantees: your EF marking means nothing once packets leave your provider's domain.

## 13. Traffic engineering and path control

When shortest-path routing gives suboptimal results (congestion on one link while others idle), traffic engineering intervenes:

- **IGP metrics**: adjust link costs to steer traffic — the crude but effective method; OSPF/IS-IS metric tuning balances load across parallel paths.
- **MPLS-TE (RFC 3209)**: explicit label-switched paths with bandwidth reservations — the carrier-grade TE mechanism; RSVP-TE signals paths through the network.
- **Segment Routing (SR-MPLS/SRv6)**: source-routed paths via segment lists — simpler than RSVP-TE, integrates with SDN controllers; SRv6 uses IPv6 extension headers.
- **Anycast and CDN steering**: route users to nearby replicas — the most deployed form of Internet-wide TE.
- **ECMP**: equal-cost multipath hashing spreads flows across parallel links — default in modern networks; hash polarization (multiple layers hashing identically) can cause imbalance — vary hash seeds per layer.

TE's goal is engineered load distribution: measure utilization, identify hot spots, adjust paths — a continuous operational loop, increasingly automated by controllers (BGP-LS/PCEP feed traffic engineering systems).

## 14. Bufferbloat, AQM, and the latency renaissance

The 2010s "bufferbloat" crisis: cheap memory made router buffers huge; TCP fills them before loss signals back off — turning a 20ms path into a 5-second latency path under load. The fixes:

- **AQM algorithms**: CoDel (drops when sojourn time exceeds target ~5ms — directly controls delay), PIE (proportional-integral controller on drop probability), FQ-CoDEL (fair queuing + CoDel — flows don't starve each other), CAKE (flow isolation + AQM combined).
- **BBR endpoints**: don't fill buffers — model-based sending keeps queues short regardless of AQM.
- **L4S/Prague**: ECN-based low-latency transport — routers mark early, endpoints respond proportionally — aims for "low latency for everyone" not just prioritized classes.

The lesson generalized: **queue size is a QoS parameter**. Deep buffers hide congestion until it's catastrophic; shallow buffers drop early but waste capacity on transient bursts. Modern design targets small standing queues + AQM — latency and throughput are not a trade-off when queues are managed correctly.

## 15. DSCP codepoints and PHB groups

The 6-bit DSCP field (formerly the TOS byte's upper 6 bits) gives 64 codepoints. The standardized groups:

| DSCP | Name | Binary | PHB group | Purpose |
|---|---|---|---|---|
| 46 | EF | 101110 | Expedited Forwarding | Low-latency, low-loss, bounded jitter — VoIP, video conferencing |
| 10,12,14 | AF11, AF12, AF13 | 001xxx | Assured Forwarding class 1 | 3 drop precedences within class 1 |
| 18,20,22 | AF21, AF22, AF23 | 010xxx | AF class 2 | Same pattern, class 2 |
| 26,28,30 | AF31, AF32, AF33 | 011xxx | AF class 3 | Class 3 |
| 34,36,38 | AF41, AF42, AF43 | 100xxx | AF class 4 | Class 4 |
| 48–55 | CS1–CS7 | 11xxxx | Class Selector | Backward compatibility with IP precedence |
| 0 | BE | 000000 | Best Effort | Default — bulk transfer, web |

AF semantics: each class gets a *minimum* bandwidth allocation; within a class, drop precedence determines which packets are sacrificed first under congestion — AFx1 (highest precedence) survives longest, AFx3 drops first. The three-bit drop precedence is the key design: degradation is graceful — a flow exceeding its contract loses its lowest-precedence packets, not the whole flow.

**Policing EF**: EF must be rate-limited at the domain edge — otherwise every customer marks everything EF and the priority queue becomes the only queue, defeating the purpose. Typical enterprise policy: EF gets up to ~30% of link capacity, excess marked down or dropped.

## 16. Token bucket and leaky bucket: the algorithms

**Token bucket** (the standard traffic shaper/policer): a bucket holds tokens refilled at rate R; each packet of size B consumes B tokens; if insufficient tokens, the packet is dropped (policer) or delayed (shaper). Allows bursts up to bucket depth — smooths traffic while permitting short peaks. Implementation:

```
on_packet(size B):
    tokens = min(bucket_capacity, tokens + elapsed_time × R)
    if tokens >= B: tokens -= B; forward
    else: drop (policer) or queue (shaper)
```

**Leaky bucket** (metaphor: bucket with a hole): packets enter a FIFO queue and drain at fixed rate — output is perfectly smooth regardless of input burstiness, but no burst tolerance. Used where constant-rate output matters (e.g., T1 circuit emulation). The leaky bucket is a special case of the token bucket with bucket size = packet size.

**GCRA** (Generic Cell Rate Algorithm, the theoretical foundation): a leaky-bucket variant formulated as a virtual scheduling algorithm — determines conformance to a traffic contract (peak rate, sustained rate, burst tolerance) with O(1) per-packet cost. Most policers implement GCRA-equivalent logic.

## 17. CoDel and AQM algorithms in detail

**CoDel** (Controlled Delay, Van Jacobson & Nichols 2012) directly targets sojourn time:

```
on_enqueue(packet):
    packet.timestamp = now()
    enqueue(packet)

on_dequeue():
    packet = dequeue()
    sojourn = now() - packet.timestamp
    if sojourn < TARGET (~5ms) or queue_bytes < MIN_BYTES:
        ok_count = 0; return packet
    # sojourn too high — start dropping
    if ok_count >= 1: drop(packet); return dequeue_next()
    control_law: drop next packet after interval = sqrt(ok_count) ms
```

The control law drops increasingly aggressively as the number of "ok" packets between drops grows — a self-tuning controller that finds the queue drain rate empirically. **FQ-CoDel** adds fair queuing: flows are hashed into sub-queues, each running CoDel — a bulk TCP flow can't starve interactive flows because each gets its own queue. **CAKE** (Common Application Kept Enhanced) combines flow isolation, AQM, and DiffServ-aware prioritization in one shaper — the most complete modern AQM, default in OpenWrt and many ISP CPEs.

## 18. BDP worked examples

The bandwidth-delay product determines everything about transport performance:

| Path | Bandwidth | RTT | BDP | TCP cwnd needed |
|---|---|---|---|---|
| LAN | 10 Gbps | 0.1 ms | 125 KB | ~86 segments |
| Metro | 1 Gbps | 5 ms | 625 KB | ~428 segments |
| Transcontinental | 10 Gbps | 100 ms | 125 MB | ~85,000 segments |
| Satellite | 100 Mbps | 600 ms | 7.5 MB | ~5,100 segments |
| Deep-space (Mars) | 2 Mbps | 4–24 min | 60–360 MB | ~41k–246k segments |

Buffer sizing rule of thumb: bottleneck buffer ≈ BDP gives full utilization with loss-based TCP, but with AQM the optimal is much smaller (~10% of BDP or less) — AQM drops early so buffers stay near-empty. The "bufferbloat vs underutilization" trade-off is resolved by AQM, not by buffer size alone.

**Jitter buffer sizing** for real-time media: the buffer must absorb delay variance — typically set to 2–3× the observed jitter (p95–p99), trading added latency for loss avoidance. A 60 ms RTT path with 20 ms jitter needs ~40–60 ms of jitter buffer.

## 19. MOS and perceptual quality metrics

For voice/video, the user cares about perceptual quality, not raw metrics:

- **MOS** (Mean Opinion Score): 1–5 subjective scale; ITU-T G.107 E-model computes MOS from delay, loss, codec, and equipment impairment factors. G.114 recommends <150 ms one-way delay for good quality, <400 ms acceptable.
- **Jitter**: variance in inter-packet arrival — for VoIP, jitter buffer absorbs it; for TCP, jitter is invisible (retransmission hides it).
- **Packet loss**: 1% loss ≈ MOS 4.0 for G.711; concealment algorithms (PLC) mask small losses.
- **Video**: rebuffering ratio (time stalled / total watch time), startup delay, quality switches — the metrics Netflix/YouTube optimize.

## 20. Capacity planning methodology

A rigorous capacity-planning loop:

1. **Measure baseline**: interface utilization (SNMP/telemetry), traffic matrices (NetFlow/IPFIX), application-level metrics (RUM).
2. **Identify constraints**: which links/interfaces run >50–70% sustained — those are upgrade candidates.
3. **Model growth**: traffic growth curves (historically ~30–50%/year for IP traffic; video/AI accelerating); model N+1 failure scenarios.
4. **Cost-benefit**: over-provisioning (simple, expensive) vs traffic engineering (complex, cheaper) vs QoS (middle ground).
5. **Validate**: post-upgrade measurement confirms the model — iterate.

Key insight: **average utilization is misleading** — traffic is bursty; plan for p95/p99 peaks, not means. A link averaging 30% but peaking at 95% during business hours needs attention despite the "low" average.

## 21. Exercises

1. **Token bucket.** A policer allows 100 Mbps sustained with 1 MB burst. How many back-to-back 1500-byte packets can pass after idle? How does GCRA express the same contract?

2. **DSCP design.** Design a DiffServ policy for a network carrying VoIP (EF), video conferencing (AF41), business apps (AF11), and bulk backup (BE). What are the PHB configurations at each queue?

3. **CoDel tuning.** CoDel's target is ~5 ms sojourn. On a 10 Gbps link, how many bytes does 5 ms represent? Why does CoDel also require a minimum queue size before acting?

4. **BDP calculation.** A 40 Gbps transpacific link has 180 ms RTT. Compute BDP and the cwnd needed. What happens if the bottleneck buffer is only 10 MB?

5. **MOS estimation.** A VoIP call has 80 ms one-way delay, 0.5% packet loss, G.711 codec. Use the E-model impairment factors to estimate whether MOS will be above 4.0.

6. **AQM comparison.** Compare CoDel, PIE, and FQ-CoDel on: control objective (delay vs loss), flow fairness, state requirements, and typical deployment.

## 22. Further reading

- RFC 2475 (DiffServ architecture), RFC 2597 (AF PHB), RFC 3246 (DSCP usage), RFC 4594 (configuration guidelines).
- RFC 8289 (token bucket), RFC 2697/2698 (srTCM/trTCM), RFC 4115 (design of DiffServ edge).
- Nichols & Jacobson, "Controlling Queue Delay," CACM 2012 (CoDel); Hoose et al. on PIE.
- Braden et al., "From Theory to Deployment: Practical Lessons in QoS" — the IntServ/DiffServ history.
- ITU-T G.107 (E-model), G.114 (delay recommendations) — voice quality metrics.

## 23. The IntServ-to-DiffServ transition: why per-flow lost

The IntServ failure is instructive because it illustrates a general principle about Internet architecture. IntServ/RSVP (RFC 2205/2210) required every router along a path to maintain per-flow state — a reservation for each individual TCP connection. In a network with millions of concurrent flows, this state doesn't scale: router memory is finite, and the signaling overhead (RSVP PATH/RESV messages per flow) consumed bandwidth. Worse, it required *every* router on the path to support RSVP — a chicken-and-egg deployment problem.

DiffServ's insight: don't reserve per-flow; classify per-*class*. A handful of behavior aggregates (EF, AF classes, BE) with per-class queuing scales to any flow count — routers need only know the DSCP, not the flow identity. The trade-off: no end-to-end guarantee — your EF marking is honored only within domains that choose to honor it. This is the fundamental QoS dilemma: **scalability requires aggregation, aggregation requires trust boundaries, trust boundaries break end-to-end guarantees**.

The Internet's answer was pragmatic: QoS matters most inside enterprise networks (where you control every hop) and at ISP edges (where SLAs are enforced); across the public Internet, best-effort TCP with modern congestion control (BBR, CUBIC) plus AQM at the edges delivers "good enough" performance for most applications. The exception is real-time media — WebRTC's congestion control and jitter buffers handle the variability that network QoS can't guarantee.

## 24. Beyond traditional QoS: application-layer adaptation

Modern networks increasingly push QoS decisions to endpoints:

- **Adaptive bitrate streaming** (HLS/DASH): video clients measure throughput and switch quality renditions — the application adapts to network conditions rather than the network guaranteeing them.
- **WebRTC congestion control**: Google's GCC (Google Congestion Control) and SCReAM estimate available bandwidth and adapt encoding parameters in real time — no network QoS required.
- **QUIC's pluggable CC**: applications choose congestion control per connection — a latency-sensitive game can use BBR while a bulk transfer uses CUBIC on the same host.
- **SCTP/UDT**: alternative transports with native multi-streaming and reliability — niche adoption but instructive designs.

This is the end-to-end argument applied to QoS: the network provides *signals* (loss, delay, ECN, available bandwidth estimates); endpoints decide how to adapt. Network QoS mechanisms remain valuable for managed domains and traffic isolation, but the frontier has moved to intelligent endpoints that degrade gracefully under congestion.
