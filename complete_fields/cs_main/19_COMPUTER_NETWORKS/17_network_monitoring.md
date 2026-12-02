---
id: net-017
title: "Network Monitoring and Observability: SNMP, NetFlow, and Telemetry"
domain: computer_networks
subdomain: operations
abstract: "Network observability stack: SNMP polling and traps, NetFlow/IPFIX/sFlow flow records, packet capture analysis, synthetic monitoring, telemetry pipelines, and the shift from device-centric monitoring to intent-driven observability."
keywords: [SNMP, NetFlow, IPFIX, sFlow, packet capture, Wireshark, monitoring, telemetry, NMS, observability]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["RFC 3411–3418, SNMPv3 Framework", "RFC 3954, Cisco Systems NetFlow Services Export Version 9", "RFC 7011, IP Flow Information Export (IPFIX)", "RFC 3176, sFlow Version 5", "RFC 5424, The Syslog Protocol"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/17_network_monitoring.md
document_type: document
last_reviewed: 2026-11-25
---

# Network Monitoring and Observability

## 1. Why monitoring matters

Networks fail in ways that are invisible until they hurt: a flapping BGP session, a misconfigured ACL blocking traffic, a failing optic degrading a link, a DDoS saturating a transit link. Monitoring transforms the network from a black box into an observable system — detecting anomalies, diagnosing faults, and proving SLAs.

## 2. SNMP: the classic protocol

SNMP (Simple Network Management Protocol, RFC 3411–3418 for v3) is the original network management protocol:

- **MIBs (Management Information Bases)**: hierarchical OID trees describing manageable objects — interface counters, CPU, memory, BGP state, etc.
- **Operations**: GET, GETNEXT, SET, GETBULK (v2c/v3), plus TRAP/INFORM notifications.
- **Polling vs traps**: NMS polls devices periodically for state; devices send traps on events.
- **Security evolution**: v1/v2c used community strings (plaintext passwords — insecure); v3 adds USM (user-based security: authentication + privacy via DES/AES) — mandatory for any real deployment.

SNMP remains ubiquitous but is showing age: coarse granularity, polling overhead at scale, limited real-time capability.

## 3. Flow records: NetFlow, IPFIX, sFlow

Instead of polling device state, **flow exporters** summarize traffic into records:

- **NetFlow** (Cisco, RFC 3954 for v9): records of 5-tuples (src/dst IP, ports, protocol) + bytes/packets + timestamps. Records exported to a collector.
- **IPFIX** (RFC 7011): IETF standard generalizing NetFlow — flexible record templates.
- **sFlow** (RFC 3176): sampled packet headers (1-in-N) — lower overhead, good for traffic analysis, less accurate for accounting.

Flow data answers "who is talking to whom, how much, for how long" — essential for capacity planning, security analysis (beaconing, exfiltration), and billing. Modern implementations export via IPFIX to collectors (Elasticsearch, Splunk, OpenSearch, ntopng).

## 4. Packet capture and deep inspection

For forensic detail, capture packets:

- **tcpdump/Wireshark**: the standard tools — display filters, protocol decoding, expert analysis.
- **Challenges**: encrypted traffic hides payloads (TLS); high-speed links need dedicated capture hardware (FPGA-based); full-packet capture at scale is storage-prohibitive — sampled or metadata-only capture (Zeek) is the compromise.
- **SPAN/TAP ports**: switch mirror ports or physical taps feed analyzers.

## 5. Synthetic and active monitoring

- **Ping/traceroute**: basic reachability — but ICMP can be deprioritized, giving false negatives.
- **TCP/HTTP probes**: connect to real services — measures actual user experience.
- **DNS resolution tests**: validate name resolution independently.
- **BGP looking glasses / route monitors**: verify routing state from multiple vantage points.
- **ThousandEyes-style synthetic agents**: continuous probes from distributed locations.

Synthetic monitoring catches problems before users report them — essential for SLA verification.

## 6. Telemetry pipelines

Modern observability treats network data as part of a unified telemetry pipeline:

- **eBPF**: in-kernel programmable tracing — observes TCP connections, latency, drops without kernel modules or packet capture. Powers tools like Cilium, Pixie, Tetragon.
- **Streaming telemetry**: devices push high-frequency data (gRPC/NETCONF) instead of SNMP polling.
- **Time-series databases**: Prometheus, InfluxDB for metrics.
- **Log aggregation**: Syslog, journald, Elasticsearch for device logs.
- **Tracing**: distributed tracing (OpenTelemetry) for request paths through network services.

## 7. NMS platforms

Network Management Systems correlate data into actionable views:

- **Open-source**: Zabbix, Nagios/Icinga, LibreNMS, Observium, Checkmk.
- **Commercial**: SolarWinds, PRTG, Datadog Network Monitoring, Kentik, ThousandEyes.
- **Cloud-native**: managed services from cloud providers (CloudWatch, Azure Monitor) and SaaS observability platforms.

Key capabilities: device inventory, topology mapping, alerting, dashboards, configuration backup/compliance.

## 8. Observability vs monitoring

**Monitoring** asks "is the system working?" (known failure modes, thresholds). **Observability** asks "why is it behaving this way?" — the ability to ask novel questions of telemetry without pre-instrumentation. Modern practice blends both: metrics (what), logs (events), traces (paths), and flows/profiles (network-specific).

## 9. Alerting and incident response

Monitoring data is useless without alerting that humans act on:

- **Alert fatigue**: too many alerts → ignored alerts. Tune thresholds, use severity levels, require sustained conditions before paging.
- **Runbooks**: documented response procedures for common alerts — reduces MTTR.
- **On-call rotation**: who responds when —PagerDuty/Opsgenie integration.
- **Postmortems**: blameless reviews after incidents — learn and improve.

Network-specific alerts: BGP session down, interface errors/discards, high CPU on devices, certificate expiry, DNS resolution failures, unusual traffic volumes (DDoS/exfiltration), configuration drift.

## 10. Practical monitoring checklist

- Interface up/down, errors, discards, utilization.
- CPU/memory on devices.
- Routing protocol state (BGP sessions, OSPF adjacency).
- TLS certificate expiry.
- DNS resolution success and latency.
- End-to-end application latency from user vantage points.
- Anomaly detection on flow volumes (DDoS, exfiltration).
- Configuration drift and compliance.

## 10. Synthetic monitoring details

Synthetic monitoring complements passive telemetry by actively probing:

- **HTTP checks**: request pages/APIs from multiple locations — measure TTFB, status codes, content.
- **DNS checks**: resolve test domains — verify resolution independently of HTTP.
- **TCP checks**: connect to services — verify port reachability.
- **SSL checks**: certificate expiry, chain validity, protocol version.
- **BGP looking glasses**: query route servers from multiple vantage points.

Synthetic monitoring catches problems before users report them — essential for SLA verification and capacity planning.

## 11. Summary

Network monitoring has evolved from SNMP polling to flow analysis, packet capture, synthetic probes, and eBPF telemetry. The goal is the same — know what's happening before users complain — but the means have shifted from device-centric polling to data-centric observability. In modern networks, monitoring is not optional infrastructure; it is the nervous system that makes everything else operable.

## 12. SNMP and the legacy polling model

SNMP (RFC 3411-3418) remains ubiquitous despite its age:

- **Architecture**: managed devices run agents exposing a **MIB** (Management Information Base — a tree of OIDs); a manager polls via GET/GETNEXT or receives TRAPs/INFORMs.
- **Versions**: v1 (community strings — plaintext "public"/"private", trivially sniffed), v2c (better protocol, same security), v3 (USM with auth+privacy — the only secure version; still underused).
- **Operations**: GET, GETNEXT (walk the tree), SET (change config — dangerous), GETBULK (efficient table walks), TRAP/INFORM (async events).
- **Limitations**: polling doesn't scale (thousands of devices × hundreds of OIDs), 32-bit counters wrap, no streaming, and the pull model misses transient events.

Despite this, SNMP survives because it's universal — every device speaks it — and modern systems wrap it: pollers normalize data into time-series databases, and trap receivers feed alerting. The replacement trajectory is toward streaming telemetry (gNMI, NETCONF notifications) and IPFIX/sFlow for traffic.

## 13. Flow telemetry: NetFlow, IPFIX, sFlow

Flow records summarize traffic without per-packet overhead:

- **NetFlow v5/v9/v10/IPFIX (RFC 7011)**: routers/switches export flow records — 5-tuple + bytes/packets + timestamps + interface — to a collector. IPFIX is the standardized version (template-based, flexible). Export triggers: active (long-lived) or inactive (ended) timeouts.
- **sFlow (RFC 3176)**: sampled packet headers + interface counters — probabilistic, lower overhead, better for traffic matrices and forensics.
- **Uses**: capacity planning (who talks to whom, how much), security (DDoS detection, exfiltration), billing, anomaly detection.

The collector (Elasticsearch, SiLK, nfdump, commercial tools) aggregates millions of records/sec. Flow data is inherently sampled or aggregated — it tells you *that* traffic flowed, not *what* it contained; packet capture fills that gap for forensics.

## 14. Modern observability: eBPF, streaming telemetry, synthetic probes

The 2020s shift is from polling to streaming and from devices to applications:

- **eBPF**: run sandboxed programs in the kernel — trace TCP connections, measure latency histograms, count packets per flow, detect anomalies — without modifying applications or rebooting. Cilium, Pixie, and observability platforms (Pixie, Parca, Beyla) use it for kernel-level telemetry at line rate.
- **Streaming telemetry**: devices push high-frequency data (interface counters every 10s, BGP state changes, buffer occupancy) via gNMI/gRPC subscriptions — replaces SNMP polling for data-center gear.
- **Synthetic monitoring**: scripted probes (HTTP checks, DNS resolution, TLS handshake, BGP looking-glass queries) from multiple vantage points — detects problems before users, verifies SLAs, maps the user-perceived Internet.
- **Active queue management visibility**: buffer occupancy, drop rates, ECN marks — the signals that predict latency problems before they become outages.

The observability stack converges on: high-cardinality metrics (Prometheus), distributed traces (OpenTelemetry), structured logs, and flow/packet data for network specifics — all feeding anomaly detection and SLO alerting rather than threshold alarms.

## 15. SNMP in practice: OIDs, MIBs, and a worked walk

The SNMP data model is a single rooted tree of Object Identifiers (OIDs). The root splits into `iso(1)` → `org(3)` → `dod(6)` → `internet(1)` → `mgmt(2)` → `mib-2(1)` → interface group `ifTable(2)`. A typical leaf looks like `1.3.6.1.2.1.2.2.1.10.3` — interface 3's `ifInOctets` counter.

Key MIB-II groups under `1.3.6.1.2.1`:

| Group | OID suffix | Contents |
|---|---|---|
| `system` | `.1` | sysDescr, sysUpTime, sysContact |
| `interfaces` | `.2` | ifTable: per-interface counters, speed, state |
| `at` | `.3` | Address translation (deprecated by ipNetToMedia) |
| `ip` | `.4` | IP stats, routing table |
| `icmp` | `.5` | ICMP in/out/error counters |
| `tcp` | `.6` | TCP connection table, segment counters |
| `udp` | `.7` | UDP listener/datagram counters |
| `snmp` | `.11` | SNMP engine counters |

**Worked example — a GETBULK walk.** To collect input octets for all interfaces, an NMS sends `GETBULK(ifInOctets.0, max-repetitions=50)`. The agent returns the next 50 OID/value pairs walking the subtree: `ifInOctets.1 → 4,211,903,442`, `ifInOctets.2 → 812,003`, … The manager must keep walking until it receives an OID outside the `ifInOctets` subtree (lexicographic exit), at which point the column is complete. The `ifIndex` values returned alongside let the manager correlate counters to port names via a separate `ifDescr` walk — SNMP has no joins, so every table requires multiple walks and client-side correlation. This is a classic source of NMS bugs: misaligned table indices produce plausible-looking but wrong dashboards.

**Counter wraparound.** `ifInOctets` is a 32-bit counter (≈4 GiB). On a 10 Gb/s link it wraps in ~3.4 seconds; even 1 Gb/s wraps in ~34 seconds. SNMPv2 added 64-bit `ifHCInOctets`/`ifHCOutOctets` (`ifXTable`, OID `.1.3.6.1.2.1.31.1.1`), which any competent poller must prefer — forgetting the high-capacity table is one of the most common real-world monitoring bugs, producing sawtooth utilization graphs.

**SNMPv3 security model.** USM (User-based Security Model, RFC 3414) separates authentication from privacy: `authNoPriv` (HMAC-SHA-1 or HMAC-SHA-2 over the message), `authPriv` (adds AES-128/256-CFB or 3DES-CBC encryption of the payload), and `noAuthNoPriv` (permitted but discouraged). VACM (View-based Access Control, RFC 3415) then restricts which users can read/write which OID subtrees — e.g., a monitoring user gets read-only access to `mib-2`, while a config user gets write to `private` enterprise branches. Discovery is via engine IDs exchanged in the first message; clocks must be synchronized within 150 s for timeliness checks.

## 16. Flow telemetry mechanics and sizing

A NetFlow/IPFIX record is not a packet — it is an aggregation. The exporter maintains a flow cache keyed by a configurable tuple (typically the 5-tuple plus input interface). A flow **expires** when: (a) it is *inactive* for N seconds (typical 15–30 s), (b) it is *active* for M seconds regardless of traffic (typical 30 min), or (c) TCP flags indicate teardown (FIN/RST observed). Expired records are pushed to the collector in export packets (UDP 2055 for NetFlow, UDP 4739 for IPFIX, sFlow UDP 6343).

**IPFIX templates.** Unlike NetFlow v9's field-type encoding, IPFIX separates the *template* (which fields, in which order, with what types) from the *data* (bare values). A template might declare: sourceIPv4Address, destinationIPv4Address, sourceTransportPort, destinationTransportPort, protocolIdentifier, flowEndSysUpTime, octetDeltaCount, packetDeltaCount. This lets vendors extend records without protocol changes — collectors learn the schema from the template stream. The consequence: an IPFIX collector must handle template churn, out-of-order packets, and UDP loss gracefully.

**sFlow sampling math.** With 1-in-N deterministic sampling of packet headers plus periodic interface counters, sFlow estimates flows statistically. The estimator is simple: each sampled packet represents N packets on average, so `estimated_packets ≈ N × sample_count`. Variance is high for short flows — a flow contributing one sampled packet could be 1 or 2N packets. This is why sFlow is preferred for *traffic matrices* and *forensics* ("which hosts talk") while NetFlow/IPFIX is preferred for *accounting* ("how many bytes exactly").

**Sizing exercise.** A 100 Gb/s border router carrying ~1 Mpps of mostly-small flows, with 30 s inactive timeout: worst-case flow cache is bounded by `rate × timeout` only if flows are long-lived; short flows churn the cache faster. Exporters typically cap the cache (e.g., 1 M entries) and export on eviction — under cache pressure, records are aggregated or dropped, and the collector sees `sequence_number` gaps. Monitoring the exporter's `packetsExported` vs `flowsCreated` counters (and sequence gaps) is itself a monitoring task: silently dropping flows biases every downstream analysis.

**Collector pipeline.** A production collector pipeline typically: (1) receives UDP exports, (2) decodes templates/records, (3) enriches with GeoIP/interface-name lookups, (4) aggregates into time buckets, (5) writes to a TSDB or data lake. Loss at any stage is normal — UDP export means the collector must tolerate reorder and gap-fill via sequence numbers, and must rate-limit expensive enrichment lookups.

## 17. Alerting math and signal design

Threshold alerting has a quantifiable failure mode. Suppose a link utilization alert fires when `util > 80%` for 5 consecutive minutes. Two error types:

- **False positive**: alert fires when nothing is wrong — e.g., a planned backup window pushes utilization to 85% for 10 minutes. Cost: wake-up, investigation time, alert fatigue.
- **False negative**: real incident below threshold — a link at 79% utilization with microbursts dropping packets every few seconds never alerts.

Good alert design follows SRE principles: **symptom-based** alerts ("users see errors", "p99 latency > 500 ms") rather than **cause-based** ("CPU > 90%"), because causes vary and symptoms are what matter. Multi-window, multi-burn-rate alerts (as in the Google SRE workbook) page only when error budget burns fast enough to threaten the SLO within the window. For networks, the equivalent SLOs are: availability (link/session up-time), latency (probe RTT percentiles), and loss (probe packet loss rate).

A practical alert ladder for a critical link:

1. **Warning** (ticket, no page): utilization > 70% sustained 15 min, or interface errors > 0.
2. **Critical** (page): utilization > 90% sustained 5 min, or any interface down on a single-homed link, or BGP session down.
3. **Emergency** (page + escalation): core router unreachable, DDoS volume > baseline × 5.

## 18. The cardinality problem and metric design

Prometheus-style metrics have a hidden cost: every unique label combination is a time series. `http_requests_total{path="/users/12345/orders/678"}` creates a series per user per order — unbounded cardinality that will OOM the TSDB. Network monitoring hits this constantly: per-flow metrics (`bytes{flow="10.0.0.1:54321>10.0.0.2:443"}`) are the canonical anti-pattern.

Rules of thumb:

- Metrics should be **aggregate**: `interface_octets_total{interface="eth0"}`, not per-flow.
- High-cardinality detail belongs in **logs/traces/flow records**, which are sampled and stored cheaply per-event.
- Label values should be **bounded enums**: interface names, device roles, status codes — never user IDs, IPs, or URLs.
- Pre-aggregate at the edge: the exporter or a recording rule computes percentiles and rates before storage.

The four golden signals (latency, traffic, errors, saturation) map cleanly to network equivalents: RTT/latency percentiles, flow rates and bytes, error/drop counters, and buffer/queue occupancy — saturation being the one most often missed until it's an outage.

## 19. A minimal monitoring collector (pseudocode)

```
# SNMP polling collector — one cycle
for device in inventory:
    session = snmp.open(device.host, device.port,
                         user=SNMPv3User(auth=HMAC_SHA256,
                                         priv=AES_256_CFB))
    # bulk-walk interface counters
    for oid, value in session.walk("1.3.6.1.2.1.31.1.1.6"):  # ifHCInOctets
        iface = index_of(oid)
        prev = tsdb.last(device, iface, "ifHCInOctets")
        rate  = (value - prev) / (now - prev_time)  # handle wrap
        tsdb.write(device, iface, "rx_bps", rate * 8)
    sysuptime = session.get("1.3.6.1.2.1.1.3.0")
    if sysuptime decreased: alert("device rebooted")

# Flow collector — one export packet
for record in decode_ipfix(packet):
    flow = key(record.src_ip, record.dst_ip,
               record.src_port, record.dst_port, record.proto)
    flows[flow].bytes   += record.octet_delta_count
    flows[flow].packets += record.packet_delta_count
    flows[flow].last    = now
# periodic flush: expire flows idle > timeout, export aggregates
```

Both loops share the same operational concerns: bounded memory (the flow table must have an eviction policy), loss tolerance (SNMP timeout → retry once → mark device down), and backpressure (if the TSDB is slow, drop metrics rather than queue unboundedly).

## 20. Comparison: SNMP vs flows vs packet capture vs eBPF

| Dimension | SNMP | NetFlow/IPFIX | sFlow | Packet capture | eBPF |
|---|---|---|---|---|---|
| Granularity | Per-device counters | Per-flow aggregates | Sampled packets | Every packet | Per-event/kernel trace |
| Overhead | Polling traffic + agent CPU | Low (exports only) | Lowest (sampling) | Very high (storage/bandwidth) | Low–medium |
| Answers | "Is the device OK?" | "Who talked to whom, how much?" | "What does traffic look like?" | "What exactly happened?" | "What is the kernel doing?" |
| Timescale | Seconds–minutes | Minutes–hours | Minutes–hours | Real-time forensic | Real-time–seconds |
| Scale limit | Thousands of devices | Millions of flows | Highest | Only at edge/taps | Host-level |
| Encryption visibility | None | None (metadata only) | Headers only | Payload unless TLS keys | Metadata only |

No single source is sufficient: SNMP tells you a link is up but not whether traffic is anomalous; flows tell you volumes but not content; captures give content but can't scale; eBPF sees host behavior but not network-wide state. Production observability stacks ingest several and correlate by timestamp and endpoint.

## 21. Exercises

1. A router exports 40,000 flow records/minute over UDP. If each export packet carries up to 30 records and UDP delivers 99.9% of packets, how many records are lost per hour on average? What collector-side mechanism detects the loss?
2. An interface shows `ifHCInOctets` increasing by 8 GiB in 5 s. Compute the utilization on a 10 Gb/s interface. Why would using `ifInOctets` give a different answer?
3. Design an alert for "BGP session flapping" that pages only on real instability. Specify the condition, the window, and how you'd suppress planned maintenance.
4. A Prometheus metric `tcp_connections{local_ip="10.1.5.3", remote_ip="..."}` has 2M active series. Explain the failure mode and rewrite the metric design.
5. Why does SNMPv3 `authPriv` still leave the *timing* of polls visible to an on-path observer, and does that matter?

## 22. Further reading

- RFC 3411–3418 (SNMPv3 framework), RFC 3414 (USM), RFC 3415 (VACM)
- RFC 7011 (IPFIX), RFC 3954 (NetFlow v9), RFC 3176 (sFlow)
- Bejtlich, *Practical Packet Analysis* (Wireshark methodology)
- Google SRE Book, chapters on monitoring and alerting
- The OpenTelemetry and eBPF documentation (Cilium, Tetragon)
