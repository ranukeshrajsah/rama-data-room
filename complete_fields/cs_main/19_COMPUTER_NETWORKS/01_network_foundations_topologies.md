---
id: net-001
title: "Computer Network Foundations: Components, Topologies, and Communication Models"
domain: computer_networks
subdomain: fundamentals
abstract: "A foundational survey of what constitutes a computer network: nodes, links, circuit vs packet switching, media types, canonical topologies (bus, star, ring, mesh, tree, hybrid), and the layered communication models (OSI seven-layer model and TCP/IP Internet model) that organize network analysis and design."
keywords: [networking fundamentals, topologies, circuit switching, packet switching, OSI model, TCP/IP model, client-server, peer-to-peer]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["Tanenbaum & Wetherall, Computer Networks (5th ed.), Pearson, 2011", "Kurose & Ross, Computer Networking: A Top-Down Approach (8th ed.), Pearson, 2020", "IEEE 802 LAN/MAN Standards Committee documentation"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/01_network_foundations_topologies.md
document_type: document
last_reviewed: 2026-11-25
---

# Computer Network Foundations

## 1. What a network is

A computer network is a collection of autonomous devices — hosts (end systems) and network devices such as switches, routers, and access points — interconnected by communication links so that they can exchange data. The Internet is the best-known example, but networks range from a single home LAN to intercontinental research backbones. Three properties define the subject:

- **Communication**: the primary purpose; bytes must move between nodes.
- **Sharing**: resources (files, printers, compute, Internet access) are pooled.
- **Distribution**: no single device owns the network; control is logically centralized only for some functions (DNS root servers aside, nothing else).

A useful mental model is that every protocol suite exists to turn unreliable physical bits into an illusion of reliable end-to-end communication between processes.

## 2. Nodes, links, and edge-core distinction

Modern networks are analyzed in two planes:

- **Network edge**: hosts, access links, routers at the periphery. Application behavior is shaped here (access technologies: DSL, cable, fiber, Wi-Fi, cellular).
- **Network core**: routers and links with no end hosts; optimized for forwarding at high aggregate speed. Little application awareness; congestion control largely delegated to transport (TCP).

Physical media include twisted-pair copper (Cat5e/Cat6/Cat6a), coaxial cable, optical fiber (single-mode vs multimode), and wireless spectrum. Each has characteristic bandwidth, distance limits, and susceptibility (crosstalk, attenuation, EMI).

## 3. Circuit switching vs packet switching

**Circuit switching** (PSTN heritage, still used in some backhaul and virtual circuits): a dedicated path is established and reserved for the call's lifetime. Simple forwarding, guaranteed resources — but wasteful when the channel is idle (think of "dial-tone silence" carrying nothing).

**Packet switching** (the Internet model): data is divided into packets (frames/segments/datagrams) that are individually routed and can take different paths. Sharing is statistical multiplexing — bandwidth is allocated to whoever is active. Consequences:

- Efficiency: no reservation needed; bursts are absorbed.
- Store-and-forward: each router must receive a full packet before forwarding, adding latency.
- Variable delay (jitter) and possible loss; the network core is deliberately "dumb" — intelligence lives at the edges.

This trade is the foundational bet of the Internet: simplicity and survivability (any-to-any routing) at the cost of needing transport-layer reliability.

## 4. Canonical topologies

Topology describes how nodes are interconnected:

- **Bus**: all nodes share one medium (legacy Ethernet, original 10BASE5). A single break or collision domain can take the segment down. Mostly obsolete except as a logical abstraction.
- **Star**: all nodes connect to a central device (switch or hub). Fault isolation is excellent — one cable failure affects one node. Dominant LAN topology today; the "star" is implemented by switches, which are technically multi-port bridges.
- **Ring**: nodes form a closed loop (IBM Token Ring, FDDI, RPR). Deterministic access historically; resilience via dual rings. Mostly historical.
- **Mesh**: full mesh (n(n−1)/2 links — used in small critical topologies) or partial mesh (e.g., BGP peering, WAN meshes). High cost, high redundancy.
- **Tree/hierarchical**: stars joined by aggregation — how real networks are built (access → aggregation → core).
- **Point-to-point**: the default WAN link.

Real networks are hierarchical hybrids; topology is chosen for fault tolerance (avoid single points of failure), cost (minimize long links), and manageability.

## 5. The layered models

Layering decomposes communication into functions with defined interfaces; each layer offers services to the layer above and consumes services from below.

### 5.1 OSI reference model (ISO/IEC 7498)

Seven layers, top to bottom:

1. **Application** — user-facing services (HTTP, DNS at application layer).
2. **Presentation** — encoding, encryption, compression (largely absorbed into application and transport TLS).
3. **Session** — dialog control, synchronization (largely vestigial in TCP/IP).
4. **Transport** — end-to-end process-to-process delivery (TCP, UDP).
5. **Network** — logical addressing and routing (IPv4/IPv6, ICMP).
6. **Data link** — node-to-node framing and media access (Ethernet 802.3, Wi-Fi 802.11).
7. **Physical** — bits on the wire (PHY, signaling).

The OSI model remains the canonical vocabulary even though TCP/IP never adopted layers 5–6 as separate entities; it is a *reference* model, not a protocol stack.

### 5.2 TCP/IP Internet model

Four layers in the canonical depiction:

1. **Link/network access** — combines OSI 1–2 (Ethernet, Wi-Fi, PPP).
2. **Internet** — IP, the universal addressing/routing layer (OSI 3).
3. **Transport** — TCP and UDP (OSI 4).
4. **Application** — everything above (OSI 5–7 collapsed).

A fifth informal "hardware" layer underlies it. The TCP/IP model is descriptive of what actually runs; the OSI model remains the pedagogical standard.

## 6. Protocols, services, and encapsulation

- A **protocol** is a set of rules governing message format, timing, and error handling between peer entities at the same layer.
- A **service** is what a layer provides to its upper neighbor, defined at an interface — services and protocols are distinct concepts (the famous "layering is about interfaces" point).

Each layer wraps (encapsulates) the payload of the layer above with its own header; receivers peel headers off in reverse (decapsulation). At the destination the application sees only its own data — headers of intermediate layers are consumed in transit. This is why packet captures show stacked headers: Ethernet → IPv4 → TCP → HTTP.

## 7. Addressing in a layered world

Different layers use different namespaces:

- Link layer: MAC addresses (802 addresses, e.g., IEEE 48-bit EUI-48).
- Network layer: IP addresses (IPv4 32-bit, IPv6 128-bit).
- Transport layer: port numbers (16-bit) identifying processes.
- Application layer: names — domain names (DNS), URLs.

The mapping between layers is the work of ARP (IPv4→MAC), ICMPv6 Neighbor Discovery (IPv6→MAC), and DNS. Understanding which layer "owns" a failure is the core debugging skill of network engineering.

## 8. Why layering matters in practice

- **Innovation**: new link technologies (5G, Wi-Fi 6E) slot in below IP without touching applications.
- **Troubleshooting**: bottom-up methodology (physical → link → network → transport → application).
- **Design**: end-to-end principle — functions like reliability and security belong at the endpoints where the semantics live, not in the core, which cannot know what the data means.

## 9. Network types and scale

Networks are classified by geographic and administrative scope, and the distinctions matter because each scale introduces different technologies and constraints:

- **PAN (Personal Area Network)**: devices around a person — Bluetooth, Zigbee, USB. Short range, low power.
- **LAN (Local Area Network)**: a building or campus — Ethernet, Wi-Fi. High bandwidth, low latency, single administrative domain.
- **MAN (Metropolitan Area Network)**: a city — historically FDDI/SMDS, now largely ISP metro networks and municipal Wi-Fi.
- **WAN (Wide Area Network)**: countries/continents — leased lines, MPLS, Internet transit, undersea cables. High latency, lower bandwidth, multiple administrative domains.
- **SAN (Storage Area Network)**: dedicated storage fabric — Fibre Channel or iSCSI over Ethernet.
- **VPN/overlay networks**: logical networks tunneled over physical ones.

The Internet is a WAN of WANs — a federation of networks, not a single network. This distinction explains why "the network is slow" is meaningless without specifying which segment.

## 10. The end-to-end argument

Saltzer, Reed, and Clark's 1981 paper "End-to-End Arguments in System Design" (revised 1984) is the intellectual foundation of Internet architecture. The argument: functions implemented at the endpoints (where the application semantics live) are more robust and evolvable than functions implemented in the network core, because the core cannot know what the data means. Reliability, security, and flow control therefore live in TCP/TLS at the endpoints; the network core provides only best-effort datagram delivery. This principle explains the Internet's survivability and its resistance to ossification — and it is why middleboxes (NAT, firewalls) that violate it are considered architectural compromises.

## 11. Broadcast domains and collision domains

Two scoping concepts organize link-layer design:

- **Collision domain**: the set of devices that can interfere with each other's transmissions. In switched Ethernet each port is its own collision domain (full-duplex eliminates collisions entirely).
- **Broadcast domain**: the set of devices that receive a broadcast frame. Switches contain broadcast domains; routers separate them. VLANs create multiple broadcast domains on one physical switch. Uncontrolled broadcast growth (broadcast storms) is why routers exist at layer 3 boundaries.

## 13. Communication paradigms

Beyond topology, networks differ in how communication is structured:

- **Client-server**: clients request, servers respond — the dominant Internet model (web, email, APIs).
- **Peer-to-peer (P2P)**: nodes act as both clients and servers — BitTorrent, blockchain, distributed storage. Scales well but lacks centralized control.
- **Publish-subscribe**: producers publish to topics, subscribers receive — messaging systems (MQTT, Kafka, Redis Pub/Sub).
- **Request-response**: synchronous RPC-style — REST, gRPC.
- **Streaming**: continuous data flow — video, audio, telemetry.
- **Event-driven**: asynchronous messages triggering actions — WebSocket, message queues.

The choice of paradigm shapes protocol design, scalability characteristics, and failure modes.

## 14. Network economics and incentives

Networks are economic systems as much as technical ones:

- **Transit vs peering**: ISPs pay for transit (carrying traffic to/from the Internet) or peer settlement-free at IXPs — economic decisions shape the topology.
- **Content delivery**: CDNs place caches near users to reduce latency and transit costs — content companies (Google, Netflix, Meta) operate their own networks, bypassing transit providers.
- **Net neutrality**: the debate over whether ISPs can discriminate traffic — affects innovation and competition.
- **Spectrum allocation**: government auction of wireless spectrum — billions in revenue, shapes wireless competition.

Understanding network economics explains why the Internet's topology looks the way it does — it's an emergent result of technical constraints and economic incentives.

## 15. Scope and limitations

This treatise deliberately avoids deep protocol mechanics (covered in dedicated treatises). Readers should note that "the Internet" and "a network" are not synonyms: private networks, carrier networks, and overlay networks (VPNs, Tor) all share the same architectural vocabulary.

## 10. Summary

Networks exist to move data between autonomous nodes efficiently. Packet-switched, layered architectures — whether described by the seven-layer OSI model or the four-layer TCP/IP model — provide the abstraction that makes a heterogeneous, unreliable physical world usable for applications. Every advanced topic in this directory (switching, routing, TCP, TLS, QUIC, SDN) is a refinement of decisions made at one of these layers.

## 16. Signals, symbols, and the physical layer

Everything above the physical layer assumes bits can be moved reliably enough. The physical layer's job is encoding bits as signals — voltage levels on copper, light pulses on fiber, radio waves in air — and recovering them at the receiver. Three engineering concerns dominate:

- **Bandwidth and signaling rate**: the channel's usable bandwidth (Hz) limits symbol rate via the Nyquist theorem; the signal-to-noise ratio limits bits per symbol via Shannon's capacity theorem C = B·log₂(1+SNR). Real systems sit well below Shannon limits because coding, equalization, and hardware are imperfect.
- **Noise and interference**: thermal noise, crosstalk between pairs, EMI from motors and fluorescent lights, and (wireless) interference from other transmitters all corrupt symbols. Forward error correction (FEC — Reed-Solomon in Ethernet, convolutional codes in 802.11) buys reliability at the cost of overhead.
- **Synchronization**: receivers must recover clock and framing from the signal itself. Manchester encoding embeds clock transitions; 8b/10b and 64b/66b line codes provide DC balance and enough transitions for clock recovery; modern SerDes use adaptive equalization and decision-feedback.

The physical layer also defines connector and cabling standards — RJ-45 for copper, LC/SC for fiber — and negotiation mechanisms (Ethernet auto-negotiation per IEEE 802.3 Clause 28) that let two devices agree on speed and duplex. A surprising fraction of "network is slow" tickets trace to a PHY negotiation falling back to 100 Mb/s half-duplex because a cable pair was marginal.

## 17. Media access and the contention problem

Before switches became ubiquitous, multiple hosts shared a medium and needed rules for who may transmit. Two classical solutions bracket the design space:

- **CSMA/CD (carrier sense multiple access with collision detection)**: used by classic half-duplex Ethernet. Stations listen before transmitting; if a collision occurs, both back off exponentially (BEB) and retry. Collisions were self-limiting but wasted bandwidth; full-duplex switching and point-to-point links made collisions obsolete on modern Ethernet.
- **CSMA/CA (collision avoidance)**: used by Wi-Fi, where stations cannot reliably detect collisions while transmitting (the hidden-node problem). Stations sense the medium, defer during a DIFS, then transmit after a random backoff; RTS/CTS optionally reserves the medium. Because collisions cannot be detected, the protocol avoids them probabilistically — at the cost of lower efficiency under load.

Token passing (Token Ring, FDDI) offered deterministic access by circulating a token; it lost to Ethernet's simplicity and cost. Modern wireless (Wi-Fi 6/7, 5G) uses scheduled access — the AP/base station assigns time slots (OFDMA, MU-MIMO) — effectively returning to centralized scheduling to escape CSMA/CA's inefficiency at high density.

## 18. Addressing, naming, and the directory problem

Networks need three distinct directory services, often conflated:

- **Link-layer addressing**: MAC addresses identify interfaces on a broadcast domain. They are assigned at manufacture (OUI + NIC), flat, and say nothing about topology — which is why switches must learn them dynamically (MAC tables) rather than compute paths.
- **Network-layer addressing**: IP addresses encode hierarchy (network + host), enabling aggregation and longest-prefix routing. The hierarchy is what makes global routing scalable — a router only needs a summary of a distant network, not every host.
- **Name resolution**: humans use names (hostnames, domain names); machines use numbers. DNS bridges the gap, and its distributed, cached design is what allows the namespace to grow without a central registry bottleneck (ICANN/IANA coordinate only the top of the hierarchy).

A recurring design lesson: flat addressing does not scale (every router would need every address), while overly rigid hierarchy wastes address space (classful IPv4's fixed classes wasted huge blocks). CIDR restored flexibility by decoupling the network mask from address class — one of the most consequential protocol evolutions in Internet history.

## 19. The network as a system of queues

A productive abstraction for the entire field: every network device is, at bottom, a system of queues. Packets arrive on input links, wait in buffers while the device processes or forwards them, and depart on output links. Three consequences follow:

- **Little's Law**: L = λW — average number in system equals arrival rate times average time in system. It connects throughput, latency, and queue occupancy without knowing the details, and it is why buffers grow under overload: if service rate < arrival rate, queues grow without bound until packets drop.
- **Utilization vs delay**: queues are near-empty only when utilization is low. As utilization approaches 100%, delay grows nonlinearly (M/M/1: mean delay = 1/(μ−λ)). This is why overprovisioning is standard practice and why "we're at 90% utilization" is an alarm, not a comfort.
- **Where queues live matters**: queuing at the edge (access link) is often preferable to queuing in the core, because the edge is where policies, AQM, and per-customer shaping can be applied cheaply. Bufferbloat — oversized buffers turning transient congestion into seconds of latency — is the modern failure mode of this model.

Every later treatise in this directory — congestion control, QoS, performance engineering — is, in some sense, a different strategy for managing the queues that constitute the network.

## 20. Worked example: following one bit from application to wire

Suppose a Python process on host A wants to send "GET / HTTP/1.1\n" to a web server on host B, three hops away (A — switch S1 — router R — switch S2 — B). Walking the stack end to end:

1. **Application layer**: the HTTP client formats the request as bytes. It calls `send()` on a TCP socket bound to port 51234.
2. **Transport layer**: TCP assigns sequence number 1000 to the first byte, adds the ACK for B's last byte, sets flags, and places the payload in a segment. The destination port is 80.
3. **Network layer**: IP looks up B's address, finds the best route via R, and sets TTL=64. The resulting datagram is handed to the link layer.
4. **Link layer, hop 1**: ARP resolves R's MAC (if R is the gateway); Ethernet frames the datagram with dst=R's MAC, src=A's MAC, EtherType 0x0800, appends the FCS, and transmits.
5. **Switch S1**: learns A's MAC on the ingress port; looks up R's MAC — known via its own ARP — forwards out the uplink port only. No broadcast.
6. **Router R**: decrements TTL to 63, recomputes the FCS, resolves the next-hop MAC via ARP on the downstream link, and re-frames the packet — the IP header is unchanged except for TTL. The Ethernet header is rebuilt for each hop because MAC addresses are link-local.
7. **Switch S2 and host B**: S2 forwards by MAC lookup; B's NIC accepts the frame, the IP layer validates the header, TCP validates ports/sequence, and the HTTP server receives exactly the 18 application bytes.

Notice what changed at each hop: link-layer addresses and headers (per hop), IP TTL (per hop), and nothing else until the destination. The TCP sequence numbers and HTTP bytes traveled untouched across three devices — that is encapsulation working as designed.

## 21. Failure-domain thinking: designing for what breaks

Network design begins by assuming components fail and asking which failures matter. A disciplined checklist:

- **Single points of failure**: a star topology has one (the switch); a full mesh has none but costs n(n−1)/2 links. Partial meshes and redundant aggregation links are the practical middle ground.
- **Blast radius**: what does one failure take down? A failed access switch isolates one floor; a failed core router can isolate a region. Design wants small blast radius at the edge and controlled coupling at the core.
- **Failure detection time**: how long until the system notices? STP reconvergence (~30–50 s for legacy timers, sub-second for RSTP/MSTP), BGP convergence (seconds to minutes), DHCP lease expiry (minutes to hours). Faster detection usually costs more complexity.
- **Recovery vs prevention**: redundant paths recover from failure; loop prevention (STP, split horizon) prevents the failure modes redundancy introduces. Redundancy without loop control creates worse failures than no redundancy.

The Internet's architecture embodies a specific answer to these questions: the core is simple and massively redundant, the edge is complex and policy-rich, and the boundary between them — the border router — is where resilience becomes someone else's problem.

## 22. Exercises and further reading

**Exercises**

1. Draw the topology of your home or office network: identify every node (hosts, routers, switches, APs) and classify each link (wired/wireless, bandwidth, media type). Where are the single points of failure?
2. A network has 6 routers in a ring and each router adds 1 ms of store-and-forward latency per hop. Compute the worst-case end-to-end delay for a packet crossing the full ring. How does packet size affect this?
3. Explain why circuit switching wastes bandwidth on web traffic but packet switching introduces jitter. Give one application where each model wins.
4. Map the TCP/IP four-layer model onto the OSI seven-layer model. Which OSI layers have no direct TCP/IP counterpart, and where did their functions go?

**Further reading**

- Kurose & Ross, *Computer Networking: A Top-Down Approach* — chapters 1–2 for an accessible treatment of these fundamentals.
- Tanenbaum & Wetherall, *Computer Networks* — chapters 1 and 4 for a more rigorous treatment of layering and the physical/link layers.
- Saltzer, Reed & Clark, "End-to-End Arguments in System Design," *ACM TOCS* 2(4), 1984 — the paper that justifies the Internet's architecture.
