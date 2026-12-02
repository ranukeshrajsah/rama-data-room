---
id: net-009
title: "QUIC: The UDP-Based Transport Protocol Behind HTTP/3"
domain: computer_networks
subdomain: transport_layer
abstract: "QUIC (RFC 9000) as a ground-up redesign of transport: streams and connection migration in userspace over UDP, the TLS 1.3-integrated handshake, packet protection and header protection, loss detection and congestion control separation, and why it exists alongside TCP rather than replacing it."
keywords: [QUIC, RFC 9000, HTTP/3, TLS 1.3, connection migration, 0-RTT, streams, head-of-line blocking, UDP]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["RFC 9000, QUIC: A UDP-Based Multiplexed and Secure Transport", "RFC 9001, Using TLS to Secure QUIC", "RFC 9002, QUIC Loss Detection and Congestion Control", "RFC 9221, Datagram Extension for QUIC", "Iyengar & Thomson, 'QUIC: A UDP-Based Multiplexed and Secure Transport', 2021"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/09_quic_protocol.md
document_type: document
last_reviewed: 2026-11-25
---

# QUIC: Quick UDP Internet Connections

## 1. Motivation

By 2012, Google's measurements showed TCP's head-of-line blocking was the dominant web latency problem: one lost packet stalls *all* streams on a connection, because TCP provides a single ordered byte stream. TLS added a second handshake (1-RTT TCP + 1-RTT TLS = 2 RTTs before data). TCP's congestion control was frozen in the kernel, requiring OS updates to improve. And middleboxes ossified TCP — any change to its header or handshake broke in the wild.

QUIC (originally Google QUIC, 2012; standardized as IETF QUIC 2018–2021) moves the entire transport — reliability, congestion control, encryption — into **userspace over UDP**. UDP is just an unopinionated datagram carrier; QUIC implements what TCP does, better, with TLS 1.3 built in.

## 2. Architecture: connection, streams, packets

### 2.1 Connection and streams

A QUIC connection (like a TCP connection) is identified by a **connection ID** — a randomly generated token unrelated to IP addresses, enabling **connection migration**: if a client's IP/port changes (Wi-Fi→cellular handoff), the connection survives because it's keyed to the connection ID, not the 4-tuple.

Within a connection, data flows in **streams**: independent, ordered byte streams (like TCP connections multiplexed inside one connection). Stream types: bidirectional (client/server request-response), unidirectional (control, push). Each stream has its own flow control; **loss of a packet on one stream does not block others** — solving TCP's head-of-line problem at the transport level. Streams can be created and closed independently; stream data can be reset individually.

### 2.2 Packets and frames

QUIC packets are UDP datagrams containing encrypted frames. Long-header packets (used during handshake and for version negotiation) carry explicit version and connection ID; short-header packets (steady state) omit them for efficiency. Frame types include STREAM (data), ACK, CRYPTO (handshake data), CONNECTION_CLOSE, NEW_CONNECTION_ID, PATH_CHALLENGE/PATH_RESPONSE (migration validation), DATAGRAM (unreliable extension, RFC 9221).

## 3. The handshake: TLS 1.3 integrated

QUIC's handshake *is* TLS 1.3 — the same cryptographic handshake, transported in CRYPTO frames over QUIC packets instead of TCP. This fuses transport and security:

- **1-RTT handshake**: client Initial (with TLS ClientHello) → server Initial+Handshake (ServerHello through Finished) → client Handshake Finished. One round trip before application data (vs TCP+TLS's two).
- **0-RTT**: a returning client can send early data encrypted with keys derived from the previous connection's resumption ticket — data arrives in the first flight. 0-RTT data is vulnerable to replay, so it must only carry idempotent requests.
- Forward secrecy via TLS 1.3 ephemeral keys; no RSA key transport.

## 4. Packet protection and header protection

Every QUIC packet is encrypted and authenticated (AEAD — AES-GCM or ChaCha20-Poly1305) with keys from the TLS handshake, using packet-number-based nonces. Sequence numbers never appear on the wire — the packet number is encrypted — preventing off-path attackers from injecting packets by guessing sequence numbers (a TCP weakness).

**Header protection** encrypts parts of the header (packet number length, key phase bit, and for short headers the first byte's low bits) so observers can't fingerprint connections or forge packets. This makes QUIC connections opaque to middleboxes — which is also why QUIC ossification is harder than TCP's: the encrypted header can't be parsed by on-path devices, so QUIC had to be designed for evolvability from day one (version negotiation, extensible frames).

## 5. Reliability, loss detection, and congestion control

RFC 9002 specifies loss detection analogous to TCP's but per-stream-aware:

- **ACK frames** report packet ranges received and delay; acknowledgment of one packet acknowledges all "acked" ranges.
- **Loss detection**: time threshold (9/8 × max(latest_rtt, smoothed_rtt)) or packet threshold (3 packets later) marks a packet lost → retransmit its frames on a new packet.
- **Congestion control**: pluggable — the spec's defaults are NewReno-like and CUBIC-like controllers, but implementations (quiche, MsQuic, quic-go, ngtcp2) can substitute BBR, Copa, or custom algorithms without protocol changes. This is the key architectural win: congestion control lives in userspace and can be updated with a library, not an OS.

ECN (explicit congestion notification) is supported for AQM-aware networks.

## 6. Connection migration and multipath

When a client's address changes, it sends from the new address; the server challenges with PATH_CHALLENGE, the client proves reachability with PATH_RESPONSE, and the connection continues on the new path. Multipath QUIC (draft, not yet RFC) extends this to simultaneous use of multiple paths with per-path congestion control — potentially replacing MPTCP.

## 7. QUIC loss detection details

RFC 9002 specifies QUIC's reliability machinery:

- **ACK ranges**: QUIC ACK frames carry up to three ACK ranges (contiguous packet-number intervals received), enabling efficient reporting of reordering. Each ACK includes the largest acknowledged packet, delay since receipt, and ECN counts.
- **Loss detection timer**: a single PTO (Probe Timeout) replaces TCP's multiple timers. PTO = smoothed_rtt + max(4×rttvar, kGranularity) + max_ack_delay. On expiry the sender probes with new data or a PING frame.
- **Loss thresholds**: packets declared lost via packet-threshold (3 later packets ACKed) or time-threshold (9/8 × max(latest_rtt, smoothed_rtt)).
- **Congestion window**: bytes-in-flight limit per connection across all streams. RFC 9002 recommends NewReno-like and CUBIC-like controllers, but implementations may substitute BBR, Copa, or custom algorithms without protocol changes.

A key difference from TCP: QUIC loss detection operates on *packets* (UDP datagrams), not bytes — a lost packet's frames are retransmitted in a new packet while stream ordering is preserved independently.

## 8. Deployment reality

HTTP/3 (RFC 9114) carries HTTP semantics over QUIC streams: request headers on one control stream, request bodies and responses on their own streams — eliminating HTTP/2's head-of-line blocking at both layers (QUIC packets and HTTP streams). Browsers: Chrome, Firefox, Edge, Safari support HTTP/3; servers: nginx, Caddy, cloudflare, quiche, MsQuic.

Performance results (widely measured, e.g., Google's and Cloudflare's published data): faster handshake (0-1 RTT vs 2-3), better loss resilience on lossy links, and smoother mobile handoffs. QUIC's CPU cost is higher than TCP (userspace crypto + processing), mitigated by kernel-bypass and hardware AES.

## 10. QUIC implementations

Major QUIC implementations:

- **quiche** (Cloudflare): Rust implementation — powers cloudflare-quic.
- **MsQuic** (Microsoft): cross-platform C implementation — Windows, Linux, macOS.
- **quic-go** (Lars Eggert et al.): Go implementation — popular in cloud-native.
- **ngtcp2**: C implementation — used by curl, nghttp3.
- **lsquic** (LiteSpeed): C implementation — LiteSpeed Web Server.
- **mvfst** (Facebook/Meta): C++ implementation — powers Facebook's edge.

These implementations inform the IETF standards — real-world experience shapes protocol evolution.

## 11. Limitations and criticisms

- UDP is throttled by some networks/ISPs (bufferbloat on UDP queues, policers treating UDP as bulk).
- Encrypted headers impede traffic management and DDoS mitigation — operators can't see TCP flags, forcing QUIC-aware middleboxes or endpoint-based defense.
- 0-RTT replay risk requires application discipline.
- QUIC's complexity (a full transport + TLS in userspace) means implementation bugs are security-critical; formally verified implementations are an active research area.

## 9. Summary

QUIC re-architects transport for the modern web: streams kill head-of-line blocking, the fused TLS 1.3 handshake cuts latency to 1 RTT (0 for resumption), userspace design enables rapid congestion-control evolution, and connection IDs survive network changes. It doesn't replace TCP — it coexists — but for HTTP/3 it has become the transport of the web's future.

## 10. The QUIC packet and connection model

QUIC packets are UDP datagrams containing a header and one or more **frames**. Long-header packets (used during handshake and for migration) carry connection IDs, version, and packet number; short-header packets (steady state, 1-byte type) are minimal for efficiency. Frames are typed: STREAM (data), ACK, CRYPTO (TLS handshake data), CONNECTION_CLOSE, PADDING, PING, NEW_CONNECTION_ID, PATH_CHALLENGE/RESPONSE, etc. Multiplexing happens by interleaving frames from different streams in one or more packets — a lost packet affects only the streams whose frames it carried.

Connections are identified by **connection IDs** (up to 20 bytes, server-chosen), not the 4-tuple — this is what enables migration: when a client's IP/port changes (Wi-Fi→cellular), it sends from the new address with the same connection ID, and the server challenges the new path (PATH_CHALLENGE) before migrating. NAT rebinding is handled implicitly.

The **packet number** is a separate, monotonically increasing space per packet (not per byte like TCP's sequence number) — it provides replay protection for the AEAD encryption and unambiguous ACK semantics, avoiding TCP's retransmission ambiguity.

## 11. TLS 1.3 integration and 0-RTT

QUIC embeds TLS 1.3 directly: the TLS handshake runs over QUIC CRYPTO frames, and QUIC's packet protection provides the record-layer encryption — TLS handshake messages get an additional layer during negotiation, then QUIC header protection + AEAD take over. This fusion eliminates a full protocol layer and its round trips.

Handshake costs: **1-RTT** for new connections (ClientHello → server flight incl. certificate → Finished → 1-RTT data). **0-RTT** for resumption: the client sends early data encrypted with keys derived from the previous session's PSK, before the server responds — at the cost of replay risk (the server can't distinguish replayed early data). 0-RTT is therefore restricted to idempotent requests; applications must handle it safely. **Retry** packets let servers validate client addresses before committing state — a built-in SYN-flood defense.

## 12. Congestion control and loss recovery in QUIC

QUIC inherits the *ideas* of TCP congestion control but improves the mechanics:

- **Userspace implementations**: NewReno, CUBIC, BBR, and experimental algorithms ( Copa, Prague/L4S) are pluggable per-connection — no OS upgrade needed. Google ships BBR in QUIC by default; the IETF standardizes only the framework (RFC 9002), not the algorithm.
- **Per-stream ACKs**: ACK frames report per-packet status, enabling precise loss detection — QUIC's packet-threshold and time-threshold loss detection (RFC 9002) generalize TCP's 3-dupACK rule.
- **ECN and ACK frequency**: QUIC negotiates ECN capability in transport parameters and supports ACK_FREQUENCY frames for delayed/aggregated ACKs — reducing ACK traffic on high-BDP paths.
- **Pacing**: QUIC implementations pace packets to avoid bursts — smoother than TCP's window-based sending.

The result: QUIC's congestion control can be tuned per application (a latency-sensitive game vs a bulk transfer on the same host) and iterated at software speed — the property that makes it the substrate for HTTP/3 and a general-purpose transport.

## 13. QUIC in deployment: HTTP/3 and beyond

HTTP/3 is QUIC's flagship application: HTTP semantics unchanged, but streams eliminate head-of-line blocking across objects, 0-RTT/1-RTT cut page-load latency, and connection migration survives network changes. Deployment realities:

- **Fallback**: browsers and servers must support both h2 (TCP) and h3 (QUIC); Alt-Svc advertises h3 availability; most CDNs now serve h3 by default.
- **Middlebox reality**: QUIC's encrypted transport headers reduce QoS visibility — ISPs can't easily prioritize or police QUIC flows; some networks throttle UDP/443 to discourage h3 (a real, if declining, phenomenon).
- **Server implementation**: quiche (Cloudflare), msquic (Microsoft), quinn (Rust), ngtcp2 — production-grade but younger than decades of TCP stack hardening; formal verification efforts (e.g., Ivraft/QUIC verification) are ongoing.
- **Beyond HTTP**: QUIC is being adopted for DNS (DoQ, RFC 9250), SMB, gaming, and as a generic reliable transport — its stream model suits RPC and media control too.

## 14. Packet protection in detail: keys, nonces, and header protection

QUIC's encryption is layered and worth understanding precisely because it differs from TLS-over-TCP in subtle ways:

**Key hierarchy.** The TLS 1.3 handshake produces a secret that QUIC feeds into its own key schedule (HKDF-based). QUIC derives *separate* key sets for each encryption level — Initial, Handshake, and 1-RTT (application data) — plus distinct read and write keys per direction. This means handshake packets, protected-data packets, and 0-RTT packets can never be confused or downgraded: each level has independent keys, so an attacker cannot replay an Initial packet as application data.

**Nonces.** AEAD ciphers need a nonce per packet. QUIC constructs it from the packet number XOR'd with a per-key IV derived from the traffic secret. Because packet numbers are never exposed on the wire, an observer cannot predict nonces, and the sender/receiver track packet numbers locally — a packet whose number is below the largest already received can be discarded as a replay without decryption.

**Header protection (RFC 9001 §5.4).** Before encryption, QUIC masks parts of the header using the packet's first ciphertext bytes: the low bits of the first byte (which encode the packet-number length), and for long headers the packet number itself. This prevents an off-path attacker from forging packets that look valid (they can't predict the masked fields) and prevents on-path observers from reading sequence numbers — which would let them infer traffic patterns and support TCP-style injection attacks. The cost is that middleboxes cannot parse QUIC headers at all — deliberate, since QUIC treats middlebox interference as the enemy, not the ally.

## 15. Connection IDs and connection state

Connection IDs deserve more attention because they are QUIC's answer to TCP's greatest fragility. A connection ID is a 1–20 byte opaque token chosen by the endpoint that issued it. The server issues the client's connection ID; the client issues the server's. Because IDs are not tied to addresses, QUIC connections can be *migrated* or *load-balanced* — a large deployment may have many servers sharing one connection-ID routing scheme (L4/L7 load balancers inspect only the connection ID, never the payload).

**Stateless reset.** If a server loses connection state (restart, failover to another node that doesn't share state), it can still respond to packets: a special short-header packet containing a stateless-reset token proves the packet belonged to a now-forgotten connection, telling the client to give up cleanly rather than retransmit forever. Tokens are derived from connection secrets so only the legitimate server can produce them.

**Connection close.** CONNECTION_CLOSE frames carry an application error code and optionally a reason phrase — distinguishing transport errors (protocol violations) from application errors (HTTP/3 GOAWAY maps to QUIC's H3-specific error space).

**Retry packets.** Before committing resources, a server can send a Retry packet containing a token that encodes validated client-address information. The client echoes the token in its next Initial. This is QUIC's built-in SYN-cookie equivalent — an attacker spoofing source addresses cannot complete the handshake because it never receives the Retry.

## 16. QUIC versus TCP: a structured comparison

| Dimension | TCP | QUIC |
|---|---|---|
| Multiplexing | One ordered byte stream; HTTP/2 streams suffer TCP head-of-line blocking | Independent streams inside one connection; packet loss stalls only affected streams |
| Handshake | TCP handshake + TLS handshake = 2 RTT (TLS 1.2) or more | Integrated TLS 1.3: 1 RTT, 0 RTT on resumption |
| Encryption | Optional, above TCP; headers and sequence numbers visible | Mandatory, integrated; headers encrypted via header protection |
| Connection identity | 4-tuple (src IP, src port, dst IP, dst port) | Connection IDs — survives IP/port changes (migration) |
| Congestion control | Kernel-resident; OS upgrade to change | Userspace, pluggable per connection; library update suffices |
| Retransmission ambiguity | Sequence numbers reused after wrap; ambiguous ACKs | Packet numbers never reused; ACK ranges unambiguous |
| Deployment carrier | Everywhere; ossified by middleboxes | UDP/443; some networks throttle UDP |
| CPU cost | Low (kernel, decades of optimization) | Higher (userspace crypto + processing); mitigated by AES-NI/kernel-bypass |
| Standardization | De facto + RFCs; frozen by ossification | IETF RFCs 9000–9002 + extensions; designed for extensibility |

The table captures the trade: QUIC pays CPU and middlebox-friction costs to buy latency, loss resilience, and evolvability. For the workloads that dominate the modern web — many small objects over lossy, mobile paths — the trade favors QUIC decisively.

## 17. Worked example: an HTTP/3 page load

Consider a browser loading `https://example.com` over HTTP/3 on a fresh connection (1-RTT case):

1. **t=0**: Client sends QUIC Initial containing TLS ClientHello and an HTTP/3 SETTINGS frame on the control stream — one UDP datagram.
2. **t=RTT**: Server responds with Initial+Handshake packets: ServerHello, certificate (possibly via a cached resumption ticket reducing size), Finished; its own SETTINGS; and can immediately send 0.5-RTT data.
3. **t=RTT**: Client sends Handshake Finished and opens request streams — HEADERS for `/` plus speculative requests for CSS/JS discovered via `Link: rel=preload` or 103 Early Hints.
4. Each response travels on its own QUIC stream inside shared packets. If one packet is lost carrying the CSS stream, only CSS stalls — HTML, JS, and images keep flowing.
5. **Connection migration**: if the phone switches Wi-Fi→LTE mid-load, the client sends a PATH_CHALLENGE-validated packet from the new address; the transfer continues with a sub-RTT interruption rather than a full reconnect.

Compare TCP+TLS: two handshakes (2–3 RTTs), one ordered byte stream where any loss stalls everything, and a new TCP+TLS handshake on every network change. The wall-clock difference on a 100 ms RTT mobile link is roughly 200–300 ms saved on connection setup alone — the dominant factor in perceived page-load speed.

## 18. Exercises

1. **Handshake latency.** A path has RTT = 80 ms. Compute the time until the first application byte for: (a) HTTP/1.1 over TCP with TLS 1.2 (TCP handshake + TLS handshake + request), (b) HTTP/2 over TCP with TLS 1.3 (1-RTT), (c) HTTP/3 over QUIC (1-RTT). Assume the request itself adds one RTT. Which dominates on a page with 30 resources?

2. **0-RTT safety.** A shopping site uses 0-RTT. Which requests are safe to send as early data and which are not? What server-side mechanisms could enforce safety?

3. **Migration attack surface.** An attacker observes a client's connection ID and spoofs packets from a different IP. What stops the connection from being hijacked? (Hint: path validation + packet protection keys.)

4. **Loss isolation.** A QUIC connection carries streams S1 (video) and S2 (file download). A packet carrying S2 frames is lost. Describe exactly which streams stall and why S1 continues.

5. **Congestion control.** Why can QUIC deploy BBR while a TCP endpoint cannot, without router or OS changes?

## 19. Further reading

- RFC 9000 (QUIC transport), RFC 9001 (TLS integration), RFC 9002 (loss detection/congestion control) — the normative specifications.
- RFC 9114 (HTTP/3), RFC 9221 (QUIC datagrams), RFC 9250 (DoQ).
- Iyengar & Thomson, "QUIC: A UDP-Based Multiplexed and Secure Transport," 2021 — the protocol's design rationale.
- Langley et al., "The QUIC Transport Protocol: Design and Internet-Scale Deployment," ACM SIGCOMM 2017 — Google's production experience.
- Rosenberg et al. on middlebox ossification — why QUIC encrypts so much of the packet.
