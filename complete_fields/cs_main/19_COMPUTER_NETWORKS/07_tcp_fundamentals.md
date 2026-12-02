---
id: net-007
title: "TCP: The Transmission Control Protocol — Segments, Connections, and Reliability"
domain: computer_networks
subdomain: transport_layer
abstract: "TCP fundamentals per RFC 9293: segment format, the three-way handshake, sequence numbers and acknowledgment, reliability mechanisms (retransmission, timers, fast retransmit/recovery), flow control, connection teardown, and state management."
keywords: [TCP, RFC 9293, three-way handshake, sequence numbers, ACK, retransmission, flow control, TCP state machine, MSS]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["RFC 9293, Transmission Control Protocol (TCP) — August 2022 edition (obsoletes RFC 793)", "RFC 1122, Requirements for Internet Hosts — Communication Layers", "Jacobson, 'Congestion Avoidance and Control', SIGCOMM 1988"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/07_tcp_fundamentals.md
document_type: document
last_reviewed: 2026-11-25
---

# TCP: Transmission Control Protocol

## 1. Role and design

TCP provides reliable, ordered, byte-stream delivery between processes over the unreliable IP datagram service. It sits at the transport layer (layer 4); applications speak to ports, not IP addresses. TCP's guarantees: in-order delivery, retransmission of lost segments, flow control (don't overwhelm the receiver), connection-oriented state management, and congestion control (don't overwhelm the network).

## 2. Segment format

A TCP segment = IP payload with this header:

| Field | Size | Purpose |
|---|---|---|
| Source port | 16 bits | Sending process |
| Destination port | 16 bits | Receiving process |
| Sequence number | 32 bits | Byte-stream position of first data byte |
| Acknowledgment number | 32 bits | Next byte expected (cumulative ACK) |
| Data offset | 4 bits | Header length in 32-bit words (20–60 bytes) |
| Flags | 8 bits (9 incl. NS) | CWR/ECE/URG/ACK/PSH/RST/SYN/FIN |
| Window size | 16 bits | Receiver's advertised receive window (bytes) |
| Checksum | 16 bits | Covers pseudo-header + segment (mandatory in IPv6, optional-but-universal in IPv4) |
| Urgent pointer | 16 bits | Used only with URG flag (rarely used; superseded by MSG_OOB semantics) |
| Options | variable | MSS, window scale, SACK permitted, timestamps, SACK blocks |

Key TCP options (negotiated at handshake):

- **MSS (Maximum Segment Size)**: largest payload the sender will put in a segment; typically MTU − 40.
- **Window scale**: multiplies the 16-bit window field to allow windows > 64 KiB (up to ~1 GiB).
- **SACK permitted**: selective acknowledgment — receiver reports exactly which blocks arrived, enabling precise retransmission.
- **Timestamps**: RTT measurement (PAWS) and protect against wrapped sequence numbers.

## 3. Connection establishment: three-way handshake

TCP connections begin with a synchronized exchange (RFC 9293 §3.4):

1. **SYN**: client sends SYN with initial sequence number (ISN) x. Consumes one sequence number.
2. **SYN-ACK**: server replies SYN-ACK with its ISN y and ACK of x+1.
3. **ACK**: client sends ACK y+1. Connection established.

Sequence numbers consume one value for SYN and one for FIN — pure ACKs consume none. The handshake exists to synchronize both directions' sequence spaces and exchange parameters (MSS, window scale, SACK). It also enables SYN flood attacks (mitigated by SYN cookies — see security sections elsewhere).

## 4. Sequence numbers, ACKs, and reliability

TCP treats data as a numbered byte stream. Each segment carries `seq` (first byte's number) and `ack` (next expected byte from the other direction). ACKs are **cumulative**: ACK n means "all bytes < n received." Selective ACKs (RFC 2018) refine this for lossy paths.

Retransmission: a sender keeps unacknowledged data in a retransmission queue. On timeout (RTO, computed from smoothed RTT via Karn's algorithm/Jacobson estimator) it retransmits the oldest unacked segment. **Fast retransmit** triggers on 3 duplicate ACKs (receiver keeps ACKing the same missing byte while later data arrives) — retransmits without waiting for the timer. **Fast recovery** (RFC 5681/6582) avoids collapsing the congestion window to 1 during fast retransmit, instead halving it — a key Jacobson-era improvement.

## 5. Flow control

The receiver advertises a **window** — how many bytes beyond the last ACKed position it can buffer. The sender must not have more than `window` unacknowledged bytes in flight. Window = min(receiver window, sender's congestion window). Zero-window probes handle the "window fully closed" case; the window can be updated anytime (window updates are pure ACKs with new values). Modern stacks also implement **delayed ACKs** (ACK every second segment or 200 ms) and **Nagle's algorithm** (coalesce small writes) — both now configurable because they add latency to interactive traffic.

## 6. Connection teardown

Graceful close is a four-way exchange: FIN (one direction closes), ACK, FIN (other direction), ACK. Each side can half-close (shutdown write but keep reading). RST aborts immediately — used for refused connections (no listener), errors, and keepalive failures. TIME_WAIT state holds the connection ~2×MSL (typically 60–120 s) to ensure the final ACK arrives and old segments can't corrupt a reused connection.

## 7. TCP state machine

The connection has explicit states: CLOSED → LISTEN (server) / SYN_SENT (client) → SYN_RCVD → ESTABLISHED → FIN_WAIT_1/2, CLOSE_WAIT, LAST_ACK, TIME_WAIT, CLOSING → CLOSED. Every segment is validated against the state; invalid transitions get RST. This statefulness is what makes TCP connections heavy: each consumes kernel memory (a socket), making TCP susceptible to connection exhaustion (SYN floods, slowloris-style attacks) — handled by SYN cookies, listen-backlog tuning, and stateful firewalls.

## 8. What TCP deliberately does not do

- No message boundaries: it's a byte stream; applications needing messages must frame them (HTTP headers, length prefixes, TLS records).
- No built-in security: anyone on-path can inject/RST/inject data; TCP's checksum is weak. TLS (see HTTPS/TLS treatise) provides authentication, confidentiality, integrity above TCP.
- No priority: all TCP connections compete equally; QoS needs DSCP marking + AQM, not TCP features.

## 9. TCP timers and edge cases

TCP's reliability depends on several interacting timers:

- **Retransmission timer (RTO)**: dynamically computed from measured RTT — smoothed RTT (SRTT) and RTT variance (RTTVAR) via Karn's algorithm and Jacobson's estimator. RTO = SRTT + 4×RTTVAR, bounded below (typically 1s minimum in older stacks, ~200ms in modern Linux with TCP timestamps). Exponential backoff on repeated timeouts.
- **Persist timer**: probes a zero-window receiver periodically.
- **Keepalive timer**: optional dead-connection detection (default ~2 hours — often tuned down for servers).
- **TIME_WAIT**: 2×MSL (Maximum Segment Lifetime, typically 60s per RFC 793, though implementations use 30–120s) to ensure the final ACK arrives and old segments can't corrupt reused connections.

Edge cases that trip up TCP debugging: wrapped sequence numbers (32-bit space wraps at 4 GiB — timestamps protect), simultaneous open (both sides SYN), half-open connections (SYN sent, no response — resource exhaustion vector), and the interaction between Nagle/delayed-ACK timers adding latency to interactive protocols.

## 10. TCP in the kernel vs userspace

TCP traditionally lives in the OS kernel — the "TCP/IP stack." This means applications can't change TCP's behavior without OS updates or kernel modules. QUIC's userspace design inverts this: the transport lives in a library the application links, enabling per-application congestion control, faster iteration, and no kernel bottlenecks. Kernel-bypass technologies (DPDK, Onload) similarly move networking into userspace for performance — at the cost of losing kernel TCP's battle-tested robustness.

## 11. Performance characteristics

TCP throughput is bounded by the bandwidth-delay product (BDP): throughput ≈ window / RTT. Long-fat networks (high bandwidth × high latency) need large windows — hence window scaling. Loss-based congestion control (Reno/CUBIC) interprets loss as congestion; on wireless links where loss isn't congestion, performance suffers (motivating QUIC's richer signals and BBR's model-based approach — see congestion control treatise).

## 12. TCP and the modern Internet

TCP's dominance is being challenged but not displaced:

- **HTTP/3/QUIC**: alternative transport for web traffic — coexists with TCP for other applications.
- **QUIC's success**: validates the "transport in userspace" model — congestion control innovation without OS changes.
- **TCP's staying power**: decades of optimization, universal support, middlebox compatibility — hard to replace entirely.
- **Specialized transports**: SCTP (multihoming), DCCP (datagram congestion control), and research protocols explore alternatives.

TCP will remain the dominant transport for years — its simplicity, ubiquity, and battle-tested reliability ensure that.

## 13. Summary

TCP turns IP's unreliable datagrams into a reliable byte stream through sequence numbers, cumulative/ selective ACKs, retransmission timers, fast retransmit/recovery, sliding-window flow control, and explicit connection states. Its handshake, state machine, and congestion-coupled design explain both its ubiquity and its weaknesses — weaknesses QUIC set out to fix, described in the dedicated treatise.

## 14. The TCP header field by field

The TCP header is 20–60 bytes:

- **Source/Destination port (16b each)**: identifies the processes — the endpoint of the 5-tuple.
- **Sequence number (32b)**: byte offset in the stream; identifies this segment's first byte.
- **Acknowledgment number (32b)**: next byte expected — cumulative ACK in classic TCP, refined by SACK blocks.
- **Data offset (4b)**: header length in 32-bit words (5–15 → 20–60 bytes).
- **Flags (9b)**: NS, CWR, ECE (ECN echo), URG, ACK (almost always set), PSH (push buffered data), RST (abort), SYN (open), FIN (close).
- **Window (16b)**: receiver's advertised receive window — flow control; scaled by the window-scale option (up to 1GB effective).
- **Checksum (16b)**: pseudo-header (IPs, protocol, length) + TCP header + data.
- **Urgent pointer (16b)**: marks urgent data (rarely used correctly — telnet Ctrl-C era).
- **Options**: MSS (1460 typical), window scale, SACK-permitted, timestamps (PAWS + RTT measurement), NOP padding.

The flags and options reveal the protocol's evolution: ECN flags (RFC 3168) let routers signal congestion without loss; SACK (RFC 2018) fixes cumulative-ACK ambiguity on multiple losses; timestamps enable PAWS (protect against wrapped sequence numbers) and accurate RTT measurement for retransmission ambiguity.

## 15. Connection lifecycle and the state machine

TCP connections are explicit state machines:

- **SYN-SENT → SYN-RECEIVED → ESTABLISHED**: the three-way handshake — SYN, SYN-ACK, ACK. The server allocates state at SYN-RECEIVED — the vulnerability behind SYN floods, mitigated by SYN cookies (RFC 4987): the server encodes state in the initial sequence number and allocates memory only on the final ACK.
- **ESTABLISHED**: data transfer; the steady state where all the machinery (seq/ack, windows, retransmission, congestion control) operates.
- **Close**: active closer sends FIN → peer ACKs → peer sends its own FIN → ACK. This four-way close exists because each direction closes independently; TIME_WAIT (~2×MSL, typically 60s) on the active closer prevents old duplicates and ensures the final ACK was received.
- **Simultaneous open/close** and **RST** handle edge cases — RST is immediate teardown, used for refused connections (no listener), aborted connections, and keepalive failures.

Half-close is legitimate: one side can FIN ("I'm done sending") while continuing to receive — essential for protocols like HTTP where the client may finish uploading while the server still responds.

## 16. Flow control vs congestion control — the two windows

TCP maintains two independent limits on sending:

- **Flow control (rwnd)**: the receiver advertises how much buffer space it has — protects the *receiver*. Modern receivers often advertise huge windows because buffers are cheap.
- **Congestion control (cwnd)**: the sender self-limits based on inferred network capacity — protects the *network*. cwnd grows/shrinks dynamically (slow start, congestion avoidance, fast recovery — detailed in the congestion-control treatise).

The effective send window is min(rwnd, cwnd). This dual-window design is subtle: a fast sender on a fast link is limited by cwnd (network), while a slow consumer on a fast link is limited by rwnd (host). Autotuning (Linux `net.ipv4.tcp_rmem/wmem`) lets buffers grow dynamically — a fix for the old "TCP window too small for high-BDP path" problem that window scaling solved.

Zero-window probing handles the rwnd=0 edge: sender probes with 1-byte segments until the window opens — preventable deadlock. Persist timers bound the probing rate.

## 17. TCP's weaknesses and why QUIC exists

TCP's design reflects 1980s constraints that no longer hold:

- **Head-of-line blocking**: one lost segment stalls all later data on the connection — fatal for multiplexed web traffic, solved by QUIC's independent streams.
- **Kernel-bound**: TCP lives in the OS kernel — congestion-control changes require OS updates; QUIC moves it to userspace for rapid iteration.
- **Handshake latency**: TCP's 3-way handshake + separate TLS handshake = 2 RTTs minimum before data flows (1 with TCP Fast Open, rarely deployed); QUIC fuses them into 1 RTT (0 for resumption).
- **Connection migration**: TCP's 4-tuple binding breaks on IP change (Wi-Fi→cellular); QUIC's connection IDs survive.
- **Middlebox ossification**: TCP options are mangled by middleboxes; QUIC encrypts transport metadata.

These aren't TCP bugs — they're TCP's era. A protocol designed in 1974 for a network of slow links and trusted endpoints cannot anticipate the web's latency sensitivity, mobility, and adversarial middleboxes. QUIC is what TCP looks like when redesigned with 40 years of operational knowledge.

## 18. RTT estimation and the retransmission timer, quantitatively

Jacobson's estimator (RFC 6298) maintains two smoothed values updated per ACK:

- `SRTT ← (1−α)·SRTT + α·RTT_sample`, with α = 1/8
- `RTTVAR ← (1−β)·RTTVAR + β·|SRTT − RTT_sample|`, with β = 1/4
- `RTO ← SRTT + 4·RTTVAR`, clamped to a lower bound (1 s in the classic spec; modern stacks allow ~200 ms with timestamps)

Karn's algorithm resolves the retransmission ambiguity: RTT samples are only taken from ACKs of segments that were never retransmitted — otherwise you cannot tell whether the ACK measures the original transmission or the retransmission. Worked example: SRTT = 100 ms, RTTVAR = 25 ms → RTO = 100 + 100 = 200 ms. If the next measured RTT is 300 ms: SRTT = 0.875·100 + 0.125·300 = 125 ms; RTTVAR = 0.75·25 + 0.25·|125−300| = 18.75 + 43.75 = 62.5 ms; new RTO = 125 + 250 = 375 ms. On each timeout the RTO doubles (exponential backoff); a successful ACK resets the timer to the computed value.

## 19. Selective ACK: fixing cumulative-ACK ambiguity

Classic cumulative ACKs cannot express "I got bytes 1–100 and 201–300, missing 101–200" — the ACK says only "next expected = 101," so the sender must retransmit 101–300, wasting bandwidth on data already received. SACK (RFC 2018) adds blocks to the TCP options field: each SACK block reports the (left edge, right edge) of a received out-of-order range. With SACK, the sender retransmits exactly the gaps. The 40-byte options space limits a segment to a handful of SACK blocks, which is why SACK negotiates alongside timestamps at the handshake. Modern loss recovery (RFC 6675) uses a SACK scoreboard to drive precise retransmission.

## 20. Sequence-number wraparound and PAWS

TCP sequence numbers are 32 bits — at modern speeds a connection can transmit 4 GiB in well under an hour on a fast path, so wraparound is routine, not exotic. The danger is ambiguity: an old segment from wrap n can be indistinguishable from a new segment from wrap n+1. TCP's defenses: the initial sequence number is randomized per connection (RFC 6528 recommends drawing from ~4 billion possible ISNs), the window is bounded so at most one window of sequence space is ever in flight, and **timestamps** (RFC 7323) let PAWS reject segments whose timestamp is older than the most recently accepted one. The MSL (Maximum Segment Lifetime, ~60 s) bound on connection lifetime exists precisely so that a sequence number cannot be reused while old segments might still be alive in the network.

## 21. Connection-state cost and SYN cookies

Every TCP connection consumes kernel memory: socket structure, send/receive buffers, timers, sequence-state bookkeeping. An attacker exploits this asymmetry — a SYN flood sends SYNs without completing handshakes, forcing the server to allocate state for connections that never arrive. The SYN cache and **SYN cookies** (RFC 4987) invert the allocation: the server encodes the connection's initial sequence number cryptographically (a hash of client IP/port plus a secret plus a timestamp) instead of storing state, and materializes the connection only when the client's ACK proves reachability. The cost: cookies limit which TCP options can be honored on the first flight (MSS, window scale, and SACK handling may be deferred or inferred) — an acceptable trade for surviving floods.

## 22. Exercises and further reading

**Exercises**

1. Compute RTO for SRTT = 250 ms, RTTVAR = 40 ms. Then update both after measuring RTT = 180 ms (α = 1/8, β = 1/4) and recompute RTO.
2. A receiver gets bytes 1–1000, then 2001–3000 (missing 1001–2000), then 1001–2000. Write the cumulative ACK and the SACK blocks it would send at each step.
3. Why do SYN and FIN each consume a sequence number? What would break if pure ACKs consumed them too?
4. Explain how SYN cookies let a server survive a SYN flood while still performing a normal handshake — and what is sacrificed.
5. A connection transfers 8 GiB of data. How many times does the 32-bit sequence space wrap? Why doesn't this corrupt the stream?
6. Compare TIME_WAIT's role in reliable teardown vs its cost in connection-churn workloads (e.g., short-lived HTTP connections). How do modern stacks mitigate?

**Further reading**

- RFC 9293 (current TCP spec, obsoletes 793), RFC 1122 (host requirements), RFC 5681/6582 (congestion control and fast recovery), RFC 2018 (SACK), RFC 7323 (timestamps), RFC 4987 (SYN cookies), RFC 6298 (RTO computation).
- Jacobson, "Congestion Avoidance and Control," *SIGCOMM* 1988 — the paper that made TCP survivable on the modern Internet.
- Stevens, *TCP/IP Illustrated, Vol. 1* — the classic packet-level walkthrough.

## 23. The sliding window in operation

The sender's usable window is `min(cwnd, rwnd)` bytes beyond the highest acknowledged sequence number. Conceptually it is a pipeline: send window bytes, receive ACKs, slide the window forward, send more. The receiver's advertised window (`rwnd`) reflects its free buffer; the congestion window (`cwnd`) reflects the sender's estimate of network capacity. Because `cwnd` is dynamic — slow start doubles per RTT until loss, congestion avoidance grows linearly — the effective throughput varies continuously.

A concrete illustration: on a path with RTT = 50 ms and `cwnd` = 64 KiB, the maximum throughput is `65536 bytes / 0.05 s ≈ 10.5 Mbit/s` — the bandwidth-delay product (BDP) argument made concrete. To fill a 1 Gbit/s path at 50 ms RTT you need a window of ~6.25 MB, which is why window scaling (RFC 7323) exists: the 16-bit window field caps at 64 KiB, and the scale option multiplies it up to ~1 GiB. Without window scaling, long-fat networks are throughput-capped regardless of link speed — the classic "TCP can't fill the pipe" symptom.

## 24. Push, urgent data, and half-close semantics

Two flags carry legacy semantics worth knowing. **PSH** asks the receiver to deliver buffered data to the application immediately rather than waiting to coalesce — modern stacks largely ignore it because Nagle and delayed-ACK interactions made it unreliable, and applications that need low latency use their own framing. **URG** marks "urgent" data via the urgent pointer — designed for Telnet-style interrupt characters; it is essentially broken in practice (urgent data bypasses normal sequencing guarantees and is rarely handled correctly by receivers) and new protocols should not use it.

**Half-close** is the subtle but correct pattern: `shutdown(SHUT_WR)` sends FIN for the write direction while the read direction stays open. This is how HTTP works — the client finishes sending the request (FIN) but continues receiving the response. A full `close()` on a socket with unread received data sends RST instead of FIN, aborting the connection — a common source of "connection reset" bugs in applications that close sockets prematurely.
