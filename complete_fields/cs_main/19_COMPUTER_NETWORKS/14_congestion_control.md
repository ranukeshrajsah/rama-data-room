---
id: net-014
title: "Congestion Control: TCP's Algorithms and the Evolution to BBR"
domain: computer_networks
subdomain: transport_layer
abstract: "How the Internet avoids collapse: AIMD and TCP Reno, CUBIC's cubic window growth, delay-based approaches (Vegas, LEDBAT), BBR's model-based bandwidth estimation, QUIC's pluggable congestion control, and bufferbloat's challenge to loss-based schemes."
keywords: [congestion control, TCP Reno, CUBIC, BBR, AIMD, slow start, bufferbloat, Vegas, LEDBAT, bandwidth-delay product]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Jacobson, 'Congestion Avoidance and Control', SIGCOMM 1988", "RFC 5681, TCP Congestion Control", "RFC 9438, CUBIC for Fast and Long-Distance Networks", "Cardwell et al., 'BBR: Congestion-Based Congestion Control', ACM Queue 2016", "Gettys & Nichols, 'Bufferbloat: Dark Buffers in the Internet', 2011"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/14_congestion_control.md
document_type: document
last_reviewed: 2026-11-25
---

# Congestion Control


## 1. The problem congestion control solves

Networks have finite capacity. If senders transmit faster than links can carry, queues fill, packets drop, and — absent control — throughput collapses (the "congestion collapse" observed in the 1980s Internet). Van Jacobson's 1988 SIGCOMM paper introduced the algorithms that fixed this; every TCP since embodies them.

The key insight: **loss is the congestion signal**. When a router's queue overflows, packets drop; TCP interprets drops as "slow down." This couples congestion control to loss — a reasonable proxy on wired networks, a poor one on wireless (loss ≠ congestion) or deep-buffered paths (bufferbloat).

## 2. Core mechanisms

### 2.1 Slow start

New connections start cautiously: congestion window (cwnd) begins at ~10 segments (IW10) and **doubles every RTT** (each ACK lets the sender send two more segments). Exponential growth quickly probes available bandwidth until either cwnd reaches ssthresh or loss occurs.

### 2.2 Congestion avoidance

Past ssthresh, growth becomes additive: cwnd increases by ~1 segment per RTT (linear probing). On loss, TCP performs **fast recovery** (halving cwnd, continuing) or **timeout** (cwnd resets to 1, slow start restarts) depending on severity.

### 2.3 AIMD

Additive Increase, Multiplicative Decrease is the stable pattern: gentle probing up, sharp backoff on congestion. It converges to fairness among competing flows — flows sharing a bottleneck get approximately equal shares over time. This is why the Internet "works" without central coordination.

## 3. TCP variants

- **Tahoe/Reno** (1988/1990): the original AIMD with fast retransmit/recovery.
- **NewReno**: improved fast recovery for multiple losses in one window.
- **SACK-based recovery**: selective ACKs enable precise retransmission.
- **Vegas** (1994): delay-based — measures RTT increases to detect queue buildup *before* loss. Elegant but loses throughput competition to loss-based flows that fill buffers.
- **HighSpeed TCP, H-TCP, Illinois**: scaled AIMD for high-BDP paths.
- **CUBIC** (RFC 9438): the dominant modern algorithm — window growth follows a cubic function of time since last congestion event, growing fast near the previous maximum then plateauing. Better for high-BDP and long-RTT paths than Reno's linear growth; less dependent on RTT for fairness. Default in Linux.
- **Compound TCP** (Windows), **DCTCP** (data-center, ECN-based, RFC 8257): specialized variants.

## 4. BBR: model-based congestion control

BBR (Bottleneck Bandwidth and Round-trip propagation time, Google, 2016) abandons loss as the primary signal. It builds an explicit model of the path:

- **BtlBw**: estimated bottleneck bandwidth (max delivery rate observed).
- **RTprop**: minimum observed RTT (the path's propagation delay without queuing).

BBR paces sends at BtlBw and caps in-flight data at BtlBw × RTprop (the BDP) — keeping queues short. It operates in states: Startup (exponential like slow start), Drain (empty the queue built in startup), ProbeBW (cycle through pacing gains to discover more bandwidth), ProbeRTT (periodically drain to re-measure RTprop).

Advantages: high throughput on lossy paths (doesn't mistake random loss for congestion), low latency (doesn't fill buffers). Criticisms: fairness against loss-based flows is debated; BBRv1 had issues with aggregation and RTT unfairness; BBRv2/v3 added loss and ECN responsiveness.

## 5. Bufferbloat

Deep router buffers ("bufferbloat," Gettys & Nichols 2011) break loss-based congestion control's assumptions: queues absorb bursts without dropping, so TCP keeps increasing cwnd until buffers are huge — adding hundreds of milliseconds of latency to every packet, including latency-sensitive ones (gaming, VoIP, interactive web). Loss-based TCP fills whatever buffer exists; AQM schemes address this:

- **RED** (Random Early Detection): probabilistically drop before full.
- **CoDel** (Controlled Delay): drop when sojourn time exceeds target — directly targets delay.
- **PIE, FQ-CoDel, CAKE**: modern AQM combining flow isolation and delay control.
- **ECN**: mark packets instead of dropping — endpoints reduce rate without loss.

BBR's model-based approach also mitigates bufferbloat by not filling queues. L4S (Low Latency, Low Loss, Scalable Throughput) is an IETF effort to make ultra-low-latency transport viable at scale.

## 6. QUIC and congestion control evolution

QUIC moves congestion control to userspace (RFC 9002 defines the framework; algorithms are pluggable). Implementations ship CUBIC-equivalents by default but can deploy BBR, Copa, or custom schemes via library updates — the key architectural shift. QUIC's per-stream loss isolation interacts with congestion control at the connection level: congestion window is per-connection, shared across streams.

## 7. Data-center congestion control

Inside data centers, different problems: microsecond RTTs, shallow buffers, incast (many-to-one traffic overwhelming a receiver's switch port). Specialized protocols: **DCTCP** (ECN-marked congestion, precise window adjustment), **TIMELY** (RTT-gradient based), **HPCC** (telemetry-driven). These aren't Internet protocols but inform QUIC/BBR research.

## 8. Congestion control and application performance

The choice of congestion control algorithm has measurable application impact:

- **Loss-based (CUBIC/Reno)**: aggressive window growth — fills buffers, high throughput but adds latency (bufferbloat).
- **Delay-based (Vegas/BBR)**: keeps queues short — lower latency, sometimes lower throughput on lossy paths.
- **Model-based (BBR)**: explicit bandwidth/RTT model — adapts to path characteristics.

For latency-sensitive applications (gaming, VoIP, interactive web), delay-based or model-based control produces better user experience. For bulk transfers (backups, video downloads), loss-based control maximizes throughput. QUIC's pluggable design lets applications choose per-connection — a capability TCP's kernel-resident algorithms lack.

## 9. The end-to-end argument revisited

Congestion control lives at the transport layer because only endpoints know their application's tolerance for delay and loss — the network can't distinguish a latency-sensitive game packet from a bulk transfer. This is the end-to-end principle applied: the network provides a signal (loss/ECN/delay), endpoints decide how to respond.

## 9. Measuring congestion control performance

Evaluating congestion control algorithms:

- **Throughput**: goodput under various loss/latency conditions.
- **Latency**: queue delay under load — bufferbloat indicator.
- **Fairness**: bandwidth sharing among competing flows.
- **Responsiveness**: reaction to congestion signals — how quickly it backs off.
- **Stability**: oscillation behavior — avoid window collapse/overshoot cycles.

Tools: network emulators (netem, tc), Mininet for topology simulation, iperf for throughput, custom metrics for latency/fairness.

## 10. Practical implications

- Long-fat networks need window scaling and modern congestion control (CUBIC/BBR).
- Lossy wireless links benefit from BBR or forward-error-correction-aware schemes.
- Bufferbloat-sensitive applications need AQM-enabled routers or BBR endpoints.
- QUIC lets operators tune congestion control per-application without OS changes.

## 11. Summary

Congestion control is the Internet's invisible coordination mechanism: senders probe, signals (loss, delay, ECN) tell them when to back off, and AIMD-like fairness emerges without central control. From Jacobson's 1988 algorithms through CUBIC to BBR's model-based approach and QUIC's pluggable control, the field continues evolving to handle high-BDP paths, bufferbloat, and loss-tolerant applications — all while preserving the end-to-end principle that makes the Internet work.

## 12. The AIMD family in detail

The dominant congestion-control paradigm is **AIMD** (Additive Increase, Multiplicative Decrease):

- **Additive increase**: cwnd grows by ~1 MSS per RTT during congestion avoidance — gentle probing for available bandwidth.
- **Multiplicative decrease**: on loss/ECN, cwnd halves (or reduces by a factor) — fast backoff that drains queues quickly.
- **Why it works**: additive increase + multiplicative decrease converges to fairness — flows sharing a bottleneck oscillate around equal shares; multiplicative decrease is provably stable and efficient (Chiu & Jain's analysis).

Algorithm variants: **TCP Reno** (the original AIMD with fast recovery), **NewReno** (partial-ACK fix), **CUBIC** (the Linux default since 2.6.19 — window growth as a cubic function of time since last loss, designed for high-BDP paths; fast convergence property), **BIC** (CUBIC's predecessor), **Westwood/Westwood+** (bandwidth-estimation-based, better on wireless), **Vegas/FAST** (delay-based — avoid filling buffers, but lose to loss-based flows on shared bottlenecks), **BBR** (Google's model-based: measures bottleneck bandwidth and RTT, paces at BtlBw with cwnd ≈ 2×BDP — doesn't need loss as signal; dominates on lossy paths but can starve loss-based flows). **DCTCP** (data centers) uses ECN marking for fine-grained control; **Prague/L4S** extends ECN-based low-latency transport to the Internet.

## 13. Signals: loss, delay, ECN

Congestion control needs feedback. Three signals exist:

- **Loss**: packet drops (tail-drop queues, policers). Classic signal — but conflates congestion with corruption (wireless) and is late (queues must fill first). Also enables bufferbloat: loss only happens after buffers overflow.
- **Delay**: RTT inflation indicates queue buildup — Vegas-style and BBR use delay/RTT measurements as the primary signal, reacting *before* loss. Problem: delay is noisy (route changes, cross traffic) and loss-based flows can exploit delay-based ones.
- **ECN (Explicit Congestion Notification, RFC 3168)**: routers mark packets' ECN bits when queues build (with AQM like RED/CoDel) instead of dropping; receivers echo marks in ACKs; senders reduce cwnd — congestion signaled without loss. Requires both endpoints and routers to cooperate — partial deployment limits benefit.

**AQM** (Active Queue Management — RED, CoDel, PIE, FQ-CoDel) is the router-side complement: manages queues proactively by dropping/marking *before* they fill, keeping latency low. Bufferbloat — oversized buffers making TCP's loss signal arrive seconds late — is the modern failure mode that AQM and BBR address.

## 14. The math: BDP, windows, and throughput ceilings

The fundamental relation: **throughput ≤ window / RTT**. For a path with bandwidth-delay product BDP = bandwidth × RTT, the sender needs cwnd ≈ BDP to saturate the link. A 100ms RTT path at 1 Gbps needs cwnd ≈ 12.5 MB — impossible with TCP's default max window and 16-bit field (hence window scaling, up to 1GB). Math exercises matter: "why is my 1Gbps link only doing 200Mbps at 100ms RTT" = window-limited; "why does adding bandwidth not help" = window-limited or congestion-controlled.

Slow start doubles cwnd per RTT until ssthresh or loss — exponential probing that finds capacity fast but overshoots. The interplay of cwnd growth rate, RTT, and loss probability determines realized throughput — the Mathis formula approximates TCP throughput as ~MSS/(RTT·√p) where p is loss rate, explaining why high-BDP paths need low loss rates or non-loss-based control (BBR).

## 15. A worked AIMD trace

Consider two TCP Reno flows sharing a 10 Mbps bottleneck, RTT = 50 ms, MSS = 1460 bytes. BDP = 10 Mbps × 0.05 s = 62,500 bytes ≈ 43 segments.

**Slow start**: cwnd starts at IW10 (10 segments). Each RTT it doubles: 10 → 20 → 40 → 80. At cwnd=80 the pipe is overfilled (capacity is ~43 segments in flight); the queue grows until a drop occurs around cwnd ≈ 86–90. ssthresh is set to half the flight size at loss (~43), cwnd drops to ~43 (Reno fast recovery).

**Congestion avoidance**: cwnd grows ~1 segment per RTT: 43, 44, 45, ... The queue at the bottleneck holds the excess; as long as buffer absorbs it, no loss. After ~40 RTTs (2 seconds) cwnd reaches ~83 again → loss → halve to ~41. The sawtooth repeats with period ≈ 40 RTTs and average cwnd ≈ 62 — yielding throughput ≈ 62 × 1460 × 8 / 0.05 ≈ 14.5 Mbps... exceeding capacity, which means in practice the two flows share the bottleneck and the equilibrium is set by the *combined* window dynamics: each flow's sawtooth oscillates around half the BDP each, and AIMD provably converges to equal shares.

This trace illustrates the core dynamics: exponential probe → overshoot → multiplicative backoff → linear regrowth. The oscillation is not a bug — it is the mechanism by which distributed flows discover and share capacity without coordination.

## 16. The Mathis formula and throughput ceilings

For AIMD congestion control, the steady-state throughput of a TCP flow is approximately:

```
Throughput ≈ (MSS / RTT) × (C / √p)
```

where MSS is segment size, RTT is round-trip time, p is the packet loss probability, and C is a constant (~1.22 for Reno, ~0.87 for CUBIC depending on the model). The √p dependence is the crucial insight: **throughput degrades with the square root of loss rate**. To sustain 10 Gbps over 100 ms RTT with 1500-byte MSS, you need p < ~1 in 10⁹ — essentially zero loss. This is why:

- Long-fat networks (high BDP) are brutally sensitive to random loss — a single corrupted packet on a 10 Gbps transatlantic path can collapse throughput for seconds.
- Wireless links (inherently lossy) devastate loss-based TCP — motivating BBR and forward-error-correction.
- CUBIC improves the constant and scales better with RTT but cannot escape the √p law — only non-loss-based signals (delay, ECN, model-based estimation) break it.

## 17. BBR in detail

BBR's state machine deserves precision because it replaces reactive control with proactive modeling:

- **Startup**: pacing gain ≈ 2.89 (ln2-based) — doubles sending rate each RTT like slow start, but exits not on loss but when the delivery rate stops growing (three rounds of <25% growth = pipe full).
- **Drain**: pacing gain ≈ 0.35 — drains the queue Startup built, until in-flight ≈ BDP.
- **ProbeBW**: the steady state — an 8-phase cycle with pacing gains [1.25, 0.75, 1, 1, 1, 1, 1, 1]. The 1.25 phase probes for more bandwidth; if delivered rate grows, BtlBw updates upward. The 0.75 phase drains any queue the probe created.
- **ProbeRTT**: every ~10 seconds, if no new RTprop minimum has been seen, BBR drops in-flight to ~4 packets for 200 ms to re-measure propagation delay — preventing stale RTprop from inflating the BDP estimate.

BBR's cwnd is a cap (~2×BDP) while **pacing** is the primary control: packets are metered out at the estimated BtlBw rate rather than released in ACK-clocked bursts. This is why BBR produces smoother traffic and lower queuing delay — it never relies on loss as a signal, so random corruption doesn't collapse throughput.

**BBRv1 controversies**: it could starve CUBIC flows (BBR doesn't back off on loss that CUBIC interprets as congestion); its RTT unfairness (long-RTT BBR flows could dominate short-RTT ones); and ProbeRTT synchronization effects. BBRv2/v3 added loss-response and ECN signals to coexist fairly — the model-based approach matured into a hybrid.

## 18. Bufferbloat: the queueing crisis

The bufferbloat phenomenon deserves its own analysis because it inverted the assumptions congestion control was built on:

- **Mechanism**: commodity routers shipped with oversized buffers (memory got cheap). TCP's loss signal only fires when buffers *overflow* — with 1-second buffers, a TCP flow keeps growing cwnd for a full second of queue buildup before any drop. Result: a 20 ms path exhibits 500–1000 ms latency under load.
- **Why it matters**: bufferbloat doesn't just hurt bulk transfer — it delays *every* packet including VoIP, gaming, and interactive requests sharing the queue. A user on a "fast" link experiences slideshow video calls because their own TCP downloads filled the buffer.
- **Detection**: wave a ping while running iperf — RTT inflates from ~20 ms to seconds under load; that delta is bufferbloat.
- **Fixes**: AQM (CoDel drops when sojourn > ~5 ms; FQ-CoDel adds flow isolation; CAKE combines both) keeps queues short; BBR endpoints don't fill buffers regardless of AQM; L4S/Prague standardizes ECN-based low-latency transport.

The deep lesson: **queue size is a design parameter, not a free resource**. Deep buffers were meant to absorb bursts; they instead converted congestion signals from "early warning" to "catastrophe." Modern design targets standing queues near zero with AQM managing the transient.

## 19. Fairness and game theory

Why does the Internet converge to roughly equal shares rather than winner-take-all? Chiu & Jain's analysis showed AIMD is the unique stable scheme among simple window-update rules: additive increase + multiplicative decrease provably converges to fairness and efficiency; additive increase + additive decrease oscillates unstably; multiplicative increase diverges. The game-theoretic view: each flow's window update is a strategy; the bottleneck's dropping behavior is the payoff function; AIMD is a Nash equilibrium of the congestion game under reasonable assumptions. This explains both the stability of the deployed Internet and the fragility of non-AIMD schemes (BBRv1's starvation of CUBIC was a game-theoretic failure — a strategy that ignores the loss signal exploits flows that respect it).

## 20. Exercises

1. **Mathis calculation.** A TCP CUBIC flow runs over a path with RTT=80 ms, MSS=1460 B, and measured loss rate p=10⁻⁴. Estimate its throughput. What loss rate would be needed for 1 Gbps on this path?

2. **Slow start trace.** Starting at IW10 on a path with BDP=100 segments and ssthresh=∞, how many RTTs until first loss? Sketch cwnd vs time.

3. **BDP and windows.** A 10 Gbps link with 150 ms RTT needs what cwnd to saturate? With 16-bit window field (max 65535 bytes) and window scaling factor 2¹⁴, is it possible?

4. **BBR state identification.** A flow's pacing rate doubles each RTT for 3 RTTs, then halves for one RTT, then cycles [1.25, 0.75, 1×6]. Identify the BBR states and explain the purpose of each phase.

5. **Bufferbloat experiment.** Design an experiment to measure bufferbloat on your home link: what tools, what metrics, what result would confirm it?

6. **AQM comparison.** Compare CoDel, PIE, and FQ-CoDel on: target metric (delay vs loss), flow isolation, implementation complexity, and deployment status.

## 21. Further reading

- Jacobson, "Congestion Avoidance and Control," SIGCOMM 1988 — the foundational paper.
- RFC 5681 (TCP congestion control), RFC 9438 (CUBIC), RFC 3168 (ECN), RFC 8290/9338 (L4S/Prague).
- Cardwell et al., "BBR: Congestion-Based Congestion Control," ACM Queue 2016; Cardwell et al., "BBRv2" updates.
- Gettys & Nichols, "Bufferbloat: Dark Buffers in the Internet," 2011; Gettys et al. on bufferbloat economics.
- Floyd & Fall, "Promoting the Use of End-to-End Congestion Control in the Internet" — the end-to-end argument applied to congestion.

## 22. Congestion control in QUIC and beyond

QUIC's pluggable congestion control deserves elaboration because it changes the deployment economics:

- **Userspace implementation**: QUIC runs congestion control in the application process, not the kernel — a new algorithm ships as a library update, not an OS upgrade. This is why QUIC deployments can experiment with BBR, Copa, or custom schemes while TCP is stuck with whatever the kernel ships.
- **Per-connection tuning**: a single host can run different algorithms for different connections — BBR for bulk transfer, CUBIC for interactive — something impossible with TCP's per-system algorithm.
- **RFC 9002 framework**: the IETF standardized only the *mechanics* (ACK processing, loss detection timers, congestion window bookkeeping) — the *algorithm* (how cwnd responds to signals) is implementation-defined. This separation is deliberate: it lets the ecosystem innovate without protocol churn.
- **Multipath interaction**: multipath QUIC (draft) adds per-path congestion control — each path gets its own cwnd and loss recovery, with a scheduler distributing data across paths. This is more sophisticated than MPTCP's coupled congestion control and could enable seamless Wi-Fi/cellular bonding.

The broader trend: congestion control is moving from "one algorithm per OS" to "per-connection, per-application, continuously tunable" — a shift as significant as the move from circuit-switched to packet-switched networking.

## 23. Real-world congestion control deployment

What actually runs on the Internet today:

- **Linux default**: CUBIC (since kernel 2.6.19, ~2006) — the dominant loss-based algorithm; BBR available as alternative (`net.ipv4.tcp_congestion_control=bbr`).
- **Windows**: Compound TCP historically, now CUBIC-compatible behavior in recent versions.
- **macOS/BSD**: NewReno derivatives.
- **QUIC implementations**: quiche defaults to CUBIC-equivalent; Google servers use BBRv2/v3 in QUIC; MsQuic supports pluggable controllers.
- **Data centers**: DCTCP (Microsoft), TIMELY, HPCC — specialized low-latency schemes.

The deployment reality is mixed: most traffic is still TCP+CUBIC, but QUIC's share grows with HTTP/3 adoption, and BBR's influence spreads through QUIC implementations that can ship it without OS dependency.
