---
id: net-004
title: "Switching and Routing: Forwarding, Address Resolution, and the Internet's Hierarchy"
domain: computer_networks
subdomain: internetworking
abstract: "How networks move packets: switch forwarding tables and MAC learning, VLAN segmentation, ARP resolution, router forwarding via longest-prefix match, routing protocols (IGP vs EGP), and the hierarchical structure of the Internet's autonomous systems."
keywords: [switching, routing, ARP, longest-prefix match, VLAN, IGP, EGP, BGP, OSPF, forwarding plane, control plane]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["RFC 826, An Ethernet Address Resolution Protocol", "RFC 1812, Requirements for IP Version 4 Routers", "RFC 2328, OSPF Version 2", "RFC 4271, A Border Gateway Protocol 4 (BGP-4)", "Kurose & Ross, Computer Networking: A Top-Down Approach"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/04_switching_and_routing.md
document_type: document
last_reviewed: 2026-11-25
---

# Switching and Routing

## 1. Two kinds of forwarding

**Switching** (layer 2) forwards frames within a broadcast domain using MAC addresses learned from source addresses. **Routing** (layer 3) forwards packets across networks using IP addresses and routing tables populated by routing protocols. Every Internet packet typically traverses many switches and several routers.

## 2. Switch operation

A switch maintains a **forwarding table**: MAC address → output port. On receiving a frame:

- If the destination MAC is in the table, forward out the associated port.
- If unknown, flood to all ports except the ingress (unknown unicast flooding).
- Broadcast/multicast frames flood unless IGMP snooping or multicast filtering applies.

The table is built dynamically by observing source MACs of incoming frames, with aging timers (typically ~300 s). This is transparent bridging (IEEE 802.1D). Modern switches are "learning switches" — the learning process means initial frames to new destinations incur a flood-and-learn penalty, invisible to applications in practice.

### 2.1 VLANs and broadcast domains

VLANs (IEEE 802.1Q) partition a physical switch into logical broadcast domains. Inter-VLAN traffic must traverse a router (or layer-3 switch). Trunk ports carry 802.1Q-tagged frames between switches; access ports carry untagged frames for end devices. Proper VLAN design is the first line of network segmentation.

### 2.2 Switching capacity

Modern switches use ASICs and shared-memory or crossbar fabrics; a 48-port 1 Gb/s switch needs ~96 Gb/s switching capacity in full-duplex worst case. Cut-through vs store-and-forward forwarding trades latency against error checking; most modern switches are store-and-forward with wire-speed forwarding.

## 3. Address resolution: ARP

Hosts on a subnet need the destination MAC to send an IP packet. **ARP (Address Resolution Protocol, RFC 826)** solves this:

1. Sender broadcasts "who has IP X?" (ARP request) to all hosts.
2. The owner replies unicast with its MAC (ARP reply).
3. Sender caches the mapping in its ARP table (entries expire after minutes).

ARP is a link-local protocol — it never crosses routers. **Proxy ARP** lets a router answer ARP on behalf of remote hosts (mostly deprecated; it breaks end-to-end assumptions). IPv6 replaces ARP with ICMPv6 Neighbor Discovery (RFC 4861), which also handles router discovery and address autoconfiguration, and operates on solicited-node multicast rather than broadcast.

ARP has no authentication: ARP spoofing/poisoning is a foundational LAN attack, mitigated by Dynamic ARP Inspection (802.1X-based) and private VLANs.

## 4. Router forwarding

Routers forward based on the **routing table**, a list of (destination prefix → next hop / interface). Lookup uses **longest-prefix match**: the most specific route wins. For example, a /32 host route beats a /24 subnet route beats a default route (0.0.0.0/0).

Forwarding plane vs control plane:

- **Data plane (forwarding plane)**: hardware/ASIC-based packet forwarding at line rate; stateless per packet (except flow state in some designs).
- **Control plane**: routing protocols compute and install routes; runs on CPU. Separation of these planes is a core router design principle (and the basis of SDN's separation of concerns).

TTL (IPv4) / Hop Limit (IPv6) decremented per hop; packets hitting zero are dropped (ICMP Time Exceeded / ICMPv6 Time Exceeded sent back) — this is how traceroute works.

## 5. Routing protocols

Routing protocols populate tables via distributed computation:

### 5.1 Interior Gateway Protocols (IGP) — within an autonomous system

- **OSPF (Open Shortest Path First, RFC 2328)**: link-state protocol; routers flood LSAs describing topology, each computes shortest paths via Dijkstra. Areas (hierarchical OSPF) scale it. Fast convergence, moderate complexity.
- **IS-IS**: link-state, ISO heritage, widely used by ISPs; runs directly over the link layer.
- **RIP (Routing Information Protocol, RFC 1058/2453)**: distance-vector, hop-count metric; obsolete except tiny networks.
- **EIGRP**: Cisco-proprietary (now partially open), advanced distance-vector.

Link-state protocols converge faster and scale differently than distance-vector; path-vector (BGP) is for inter-domain.

### 5.2 Exterior Gateway Protocol — between autonomous systems

**BGP (Border Gateway Protocol, RFC 4271)**: the protocol that glues the Internet together. ASes (autonomous systems) exchange reachability: "prefix P is reachable via AS path A1 A2 A3." BGP applies policy — local preference, AS-path prepending, communities — not just shortest path. An AS's routing decision is thus economic and political as much as topological: peering vs transit relationships, prefix filtering, hijack defense (RPKI, MANRS) all live at BGP.

BGP is famously fragile: convergence can take minutes, route leaks and hijacks occur, and the global routing table (~1M IPv4 prefixes as of 2024–2025) grows steadily.

## 6. The Internet's hierarchy

- **Tier 1** providers peer with each other settlement-free and reach the whole Internet via peering.
- **Tier 2** buy transit from Tier 1 and peer selectively.
- **Tier 3 / access** networks buy transit and serve end users.
- **IXPs** (Internet Exchange Points, e.g., DE-CIX, AMS-IX) are dense peering fabrics where networks exchange routes locally, reducing upstream transit costs and latency.

CDN anycast and content-provider networks (Google, Cloudflare, Meta) operate their own ASes with massive peering footprints — much of the "Internet" traffic terminates inside a handful of ASes.

## 7. Forwarding vs routing: modern evolution

- **MPLS**: label-switched paths along provider networks; used in carrier cores for VPNs and traffic engineering (largely being displaced by segment routing/SRv6).
- **Segment Routing**: source-based path encoding (SR-MPLS, SRv6) — the controller computes the path, the data plane executes.
- **SDN**: control plane software (OpenFlow, P4/SONIC) programs forwarding state — see the SDN treatise.

## 8. Multicast routing

Unicast routing dominates the Internet, but multicast — one-to-many delivery — exists for IPTV, financial feeds, and software distribution. Inter-domain multicast uses **PIM-SM (Protocol Independent Multicast - Sparse Mode, RFC 7761)**: a Rendezvous Point collects receiver joins and builds a shared distribution tree; source trees are then built toward senders. Multicast never achieved Internet-wide deployment because it requires every router to maintain per-group state and the economic model (who pays for multicast traffic?) is unclear — it survives in managed networks (ISP IPTV, enterprise networks) more than the open Internet.

## 9. Anycast and geolocation

**Anycast** announces the same IP prefix from multiple locations; BGP routes each user to the "nearest" instance (by AS-path/IGP metric). DNS root servers, CDNs, and DDoS-protection services rely on anycast for both performance (low latency to nearby instances) and resilience (an instance failure doesn't take down the service). The trade-off: anycast can cause asymmetric routing and makes stateful protocols tricky because different queries may reach different instances — which is why DNS over UDP works well with anycast but TCP-based protocols need connection affinity.

## 10. Routing as an economic system

It is worth emphasizing that BGP routing is not purely technical. ISPs make routing decisions based on commercial relationships: peering agreements (settlement-free vs paid), transit contracts, and traffic engineering to minimize costs. A network may prefer a longer AS path through a settlement-free peer over a shorter path through a paid transit provider. This means the Internet's routing topology reflects economic incentives as much as physical topology — an important insight for understanding why traffic takes "suboptimal" paths and why content providers invest in their own networks.

## 11. Practical diagnostics

- `show ip route` / `ip route` — inspect the table and longest-prefix decisions.
- `traceroute` — TTL-limited probes reveal the hop path and where loss occurs.
- `arp -a` / `ip neigh` — verify L2 resolution.
- BGP: `show ip bgp` reveals received/selected/advertised routes; prefix lists and route-maps enforce policy.

## 12. Software-defined routing

Modern routing is increasingly software-defined:

- **SD-WAN**: overlays that dynamically select paths (MPLS, broadband, LTE) per application — enterprise WAN replacement.
- **Segment Routing**: source-routed paths via segment lists (SR-MPLS labels or SRv6 SIDs) — simpler than RSVP-TE, controller-driven.
- **BGP-based SD-WAN**: use BGP for path selection with centralized controllers.
- **PCEP**: Path Computation Element Protocol — separates path computation from routers.

These approaches shift routing intelligence from distributed protocols to centralized controllers — trading BGP's robustness for optimization and simplicity.

## 13. Summary

Switches connect devices within a broadcast domain; routers connect networks. The division of labor — learning bridges below, policy-driven path-vector routing above — is the architecture that scaled from ARPANET to the global Internet. Understanding longest-prefix match, ARP's role, and BGP's policy model explains both everyday LAN behavior and Internet-wide traffic engineering.

## 14. The routing table and longest-prefix match

Every router maintains a forwarding table (RIB/FIB split in modern gear): each entry maps a prefix (e.g., 203.0.113.0/24) to a next-hop interface and possibly an outbound interface index. Lookup is longest-prefix match — the most specific covering route wins. This single rule explains most routing behavior:

- A default route 0.0.0.0/0 matches everything but loses to any more specific route.
- Aggregation (summarization) collapses many /32 host routes into one /16 — smaller tables, fewer updates.
- Disaggregated /24 announcements (common for traffic engineering or multihoming) increase global table size — a real operational concern (the DFZ now exceeds ~1 million IPv4 prefixes).

Two lookup structures matter: software routers use radix trees/trie; hardware uses TCAMs storing (value, mask) pairs to do parallel longest-match at line rate. The difference explains why control-plane scale (millions of BGP routes) and data-plane scale (hundreds of millions of packets/sec) are separate problems.

Static routes, connected routes, and dynamic routes coexist. Administrative distance decides between sources when multiple protocols advertise the same prefix; metrics decide within a protocol.

## 15. IGPs in depth: OSPF and IS-IS

Interior Gateway Protocols scale routing *within* an AS. Both are link-state — each router floods its link state to all others, then independently runs Dijkstra's SPF over an identical topology database:

- **OSPFv2 (RFC 2328)**: areas create hierarchy (backbone area 0 + non-backbone areas); LSA types distinguish router/network/summary/external links; DR/BDR election reduces flooding on broadcast segments; authentication via MD5/SHA.
- **IS-IS**: runs directly on the link layer (ISO 10589), carries IPv4 and IPv6 natively via TLVs; two-level hierarchy (Level 1 intra-area, Level 2 backbone); preferred in large SP/DC networks for its extensibility.

Link-state properties: fast convergence (sub-second with BFD), loop-free by construction (SPF computes shortest paths on a loop-free graph), equal-cost multipath (ECMP). The cost: flooding is chatty on large topologies — hence areas/hierarchy and why link-state IGPs don't scale to the global Internet.

**EIGRP** (Cisco-proprietary, now open via RFC 7868) is the hybrid: distance-vector with diffusing updates, fast convergence, feasible successors. **RIP** is the museum piece — hop-count distance vector, still found in embedded devices.

## 16. BGP in depth: policy, not just paths

BGP (RFC 4271, updated by RFC 7606/8654) is the glue of the Internet — but it routes on *policy*, not just reachability:

- **Path-vector**: each route carries the AS_PATH — the sequence of ASes traversed. Loop prevention: an AS rejects routes containing itself. AS_PATH length is the classic metric.
- **Attributes**: NEXT_HOP, LOCAL_PREF (inbound policy — prefer customer routes), MED (multi-exit discriminator — hint to neighboring AS), communities (tags for policy), and ORIGIN/AGGREGATOR metadata.
- **Decision process**: highest LOCAL_PREF → shortest AS_PATH → lowest origin type → lowest MED → eBGP over iBGP → lowest IGP metric to NEXT_HOP → oldest route / lowest router ID tie-breaks.
- **iBGP vs eBGP**: eBGP peers in different ASes (typically multihop TCP/179); iBGP peers inside one AS and does NOT re-advertise iBGP-learned routes — requiring either a full mesh or route reflectors/confederations for scalability.
- **Policies**: import/export filters, prefix-lists, route-maps implement business relationships — customer routes preferred over peer over provider (the "valley-free" routing invariant).

BGP's trust model is famously weak: any AS can announce any prefix (hijack) unless RPKI (RFC 6480) cryptographically validates origin AS. Convergence is measured in tens of seconds to minutes — a structural consequence of TCP transport and policy processing.

## 17. Multicast routing and the edge cases

Unicast dominates the Internet, but multicast matters for IPTV, financial feeds, and software distribution. The mechanics differ by scope:

- **IGMP snooping / MLD**: hosts join groups; switches replicate frames only to ports with listeners — keeps multicast off unused segments.
- **PIM-SM (Protocol Independent Multicast, sparse mode)**: a rendezvous point (RP) collects registrations; shortest-path trees are built on demand per group — scales to many groups.
- **PIM-SSM**: source-specific multicast removes RP complexity for one-to-many streams.
- **Inter-domain multicast**: MBGP carries group routes; MSDP historically signaled sources (largely obsolete).

Anycast is the elegant sibling: the *same* prefix announced from many locations; BGP picks the "closest" — used by root DNS servers, CDN nodes, and cloud load balancers. Clients always reach a nearby instance; failure simply reroutes to the next-closest. Both multicast and anycast exploit the same insight: routing destinations can be groups, not just hosts.

## 18. Control plane vs data plane: a deeper look

The separation of forwarding from route computation is the single most important architectural idea in modern networking, and it has three consequences worth understanding:

- **Rate mismatch**: the data plane must forward at line rate — 100 GbE ports demand ~150 Mpps of lookups. The control plane runs on general-purpose CPUs at human timescales (BGP updates arrive in bursts, SPF computations take milliseconds to seconds). No single processor design serves both, which is why routers have ASICs/NPUs for forwarding and CPUs for protocols.
- **Consistency windows**: the control plane installs routes asynchronously; during convergence there is a window where different routers hold different views of the topology. Packets in flight during this window may loop (TTL expiry bounds the damage) or black-hole (dropped for "no route"). Protocols minimize but cannot eliminate this window — OSPF reconverges in ~1 s, BGP in tens of seconds to minutes.
- **Verification leverage**: because the data plane is "dumb" and the control plane is "smart," correctness arguments concentrate on the control plane. This is why routing protocols get formal verification (e.g., model-checked OSPF/BGP analyses) while forwarding hardware gets equivalence checking — different assurance strategies for different planes.

Software-defined networking takes this separation to its logical end: the control plane becomes a logically centralized controller that programs forwarding state via OpenFlow, P4, or gRPC-based APIs, replacing distributed protocols with a single point of computation — trading BGP's robustness to partition for optimization and simplicity.

## 19. IGP comparison and convergence behavior

| Property | OSPF | IS-IS | RIP | EIGRP |
|---|---|---|---|---|
| Type | Link-state | Link-state | Distance-vector | Hybrid (DV + DUAL) |
| Metric | Cost (bandwidth-derived) | Configurable metric | Hop count | Composite (bandwidth, delay) |
| Convergence | Fast (SPF recompute, sub-second with BFD) | Fast | Slow (count-to-infinity risk) | Very fast (feasible successors) |
| Scaling mechanism | Areas | Levels (L1/L2) | None (hop limit 15) | Stub areas |
| Transport | IP protocol 89 | Directly on link layer | UDP 520 | RTP-like (protocol 88) |
| Status | Ubiquitous in enterprise/DC | Dominant in ISP cores | Legacy/embedded | Cisco heritage, now open (RFC 7868) |

Worked convergence example: in an OSPF network, a link fails. The adjacent router originates a new Router-LSA, floods it throughout its area, every router recomputes SPF, and FIB entries update — typically under a second with default timers (LSA generation ~instant, SPF delay ~1 s, SPF hold ~10 s in older defaults). BGP, by contrast, must wait for the TCP session to notice the failure (keepalives or hold timers, typically 90 s), then re-run its decision process per prefix — convergence measured in tens of seconds for full table reconvergence. This asymmetry is why data-center fabrics use link-state IGPs (or BGP with tuned timers in Clos designs like Facebook's data-center BGP) while the inter-domain Internet uses BGP despite its slowness: BGP's policy machinery has no link-state analog.

## 20. Exercises and further reading

**Exercises**

1. A router's table contains: `10.0.0.0/8` via A, `10.1.0.0/16` via B, `10.1.2.0/24` via C, `0.0.0.0/0` via D. A packet arrives for `10.1.2.77`. Trace the longest-prefix-match decision step by step.
2. Explain why iBGP requires a full mesh or route reflectors, while eBGP does not. What problem does this create for large ASes?
3. An OSPF area is misconfigured so all routers remain in area 0 despite a two-area design intent. What scaling problems result, and how would you detect it?
4. Compare the failure-detection mechanisms of OSPF (hello/dead timers, BFD), BGP (keepalive/hold timers), and link-state vs path-vector information propagation.
5. A traceroute shows 12 hops, then repeated identical responses from the same router. Explain what is happening (hint: the target network's edge behavior or ICMP rate limiting).

**Further reading**

- RFC 2328 (OSPFv2), RFC 5340 (OSPFv3), ISO 10589 (IS-IS), RFC 4271 (BGP-4) — the primary specifications.
- RFC 7918/7908 — BGP operations and security best practices.
- Peterson & Davie, *Computer Networks: A Systems Approach* — chapter on routing for a unified treatment of IGPs and BGP.
- RFC 7938 and related IETF documents on BGP in data centers for modern Clos-fabric practice.

## 21. From theory to operation: a routing incident walkthrough

Consider a realistic incident: a customer reports intermittent reachability to a service hosted in another AS. The diagnostic sequence maps directly onto the forwarding model. First, `traceroute` shows the path diverging at hop 6 — two different upstream providers depending on which probe arrives first, indicating ECMP or anycast asymmetry rather than a fault. Second, checking the local router's BGP table (`show ip bgp <prefix>`) reveals two received paths: one via the customer's transit provider (local-pref 200) and one via a peer (local-pref 100). The decision process selects the transit path — correct per policy, but the peer path is the one actually carrying return traffic, producing asymmetric routing that breaks a stateful firewall mid-path. Third, `show ip bgp neighbors` shows the peer session flapping — hold-timer expiries every ~90 s — explaining why traffic intermittently shifts paths. The fix is not technical but contractual: either enable graceful restart/longer hold timers on the peering, or adjust local-pref to prefer the stable path. The lesson: routing tables encode business relationships; "the route looks wrong" often means "the business relationship changed."
