---
id: web-002
title: "Internet Architecture: How the Global Network Actually Works"
domain: internet_and_web
subdomain: architecture
abstract: "The Internet's technical architecture: autonomous systems and BGP routing, tiered ISP hierarchy, peering and transit economics, IXPs, CDNs and content delivery, anycast, and how physical infrastructure (fiber, undersea cables, data centers) supports the logical network."
keywords: [Internet architecture, autonomous systems, BGP, peering, transit, IXP, CDN, anycast, undersea cables, IXPs]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["RFC 4271, BGP-4", "Claffy et al., 'A Macroscopic View of the Internet Infrastructure', 2009", "Labovitz et al., 'Internet Inter-Domain Traffic', SIGCOMM 2010", "CAIDA Internet Mapping Project", "TeleGeography submarine cable maps"]
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/02_internet_architecture.md
document_type: document
last_reviewed: 2026-11-25
---

# Internet Architecture

## 1. The layered view

The Internet is not a single network — it's a network of networks: thousands of independently operated **autonomous systems (ASes)**, each with its own routing policy, connected by peering and transit agreements. The logical architecture (who routes to whom) sits atop a physical infrastructure (fiber, cables, data centers, wireless links).

## 2. Autonomous systems and BGP

An **AS (Autonomous System)** is a network under single administrative control — an ISP, a university, a cloud provider, a content company. ASes are numbered (ASN, 16-bit originally, now 32-bit) and interconnected via **BGP (Border Gateway Protocol, RFC 4271)**.

BGP is a **path-vector** protocol: each AS announces which IP prefixes it can reach and the AS path to get there. Routers select routes based on policy — local preference, AS-path length, MED, IGP cost — not just shortest path. BGP's design reflects economics: ISPs choose routes that are cheap, fast, or strategically advantageous, not merely topologically shortest.

The global BGP table contains ~1 million IPv4 prefixes (and growing) — every routable network announces its address space.

## 3. The tiered hierarchy

Internet connectivity follows an economic hierarchy:

- **Tier 1**: networks that peer with each other settlement-free and can reach the entire Internet without buying transit — e.g., Lumen (Level 3), Cogent, GTT, Arelion (Telia+TATA). They form the "core."
- **Tier 2**: buy transit from Tier 1 but also peer with each other — regional and national ISPs.
- **Tier 3 / access**: buy transit from Tier 1/2, serve end users — local ISPs, enterprises, universities.

This hierarchy is economic, not technical — a Tier 2 could technically be a Tier 1 but chooses to buy transit because peering with all Tier 1s is expensive.

## 4. Peering and transit

- **Transit**: paid service — the provider carries your traffic to/from the rest of the Internet. Billed by port speed or 95th-percentile usage.
- **Peering**: settlement-free exchange of traffic between networks at an **IXP (Internet Exchange Point)** — mutual benefit when both send comparable traffic. Decreases transit costs and latency.
- **Paid peering**: one side pays — usually when traffic volumes are asymmetric.

Major IXPs (DE-CIX Frankfurt, AMS-IX Amsterdam, LINX London, Equinix) are massive switching fabrics where hundreds of networks interconnect — often the busiest locations on Earth for IP traffic.

## 5. Content delivery and the "flattening" Internet

CDNs (Akamai, Cloudflare, Fastly, Amazon CloudFront) place caches at IXPs and ISP networks worldwide — content is served from nearby locations, reducing latency and transit costs. Content companies (Google, Meta, Netflix, Microsoft) operate their own global networks with massive peering footprints — they often peer directly with ISPs, bypassing transit providers entirely.

This has created an **"Internet within the Internet"**: a small number of networks carry most traffic, and the economics increasingly favor content providers who own both content and distribution. The result is both efficiency (content close to users) and concentration risk (few networks carry most traffic — outages affect millions).

## 6. Physical infrastructure

The logical network runs on physical infrastructure:

- **Undersea cables**: ~400+ active submarine cables carry ~95%+ of intercontinental traffic — owned by telecom consortia, landing at coastal stations.
- **Terrestrial fiber**: long-haul links between cities, metro fiber within cities.
- **Data centers**: where networks interconnect (IXPs, carrier hotels) and where content/services live — hyperscale facilities (AWS, Azure, GCP) and colocation.
- **IXP facilities**: neutral locations where networks physically interconnect.
- **Cellular/wireless**: the access layer connecting end users.

## 7. Anycast and multicast

- **Anycast**: the same IP announced from multiple locations — routes users to the nearest instance. Used by DNS root servers, CDNs, DDoS protection. Makes services geographically distributed without clients knowing.
- **Multicast**: one-to-many delivery — used for IPTV, financial data feeds, some CDN internal traffic. PIM-SM is the common inter-domain multicast routing protocol, but multicast never achieved Internet-wide deployment (scalability and business-model issues).

## 8. Routing security and fragility

BGP's trust model is a known weakness:

- **Prefix hijacks**: an AS announces someone else's prefix — traffic blackholes or intercepts. Mitigated by RPKI (Resource Public Key Infrastructure — cryptographic validation of prefix ownership) and MANRS (Mutually Agreed Norms for Routing Security).
- **Route leaks**: misconfiguration exports routes that shouldn't propagate — common and disruptive.
- **Convergence**: BGP convergence can take minutes — during which traffic may be lost or suboptimal.

The Internet's resilience is remarkable despite these fragilities — the distributed, autonomous design means local failures don't cascade globally.

## 9. Internet governance and policy

The Internet's governance is multi-stakeholder:

- **Technical**: IETF (protocols), ICANN (names/numbers), RIRs (address allocation), W3C/WHATWG (web standards).
- **Policy**: national governments (net neutrality, content regulation, data localization), EU (GDPR, DMA), US (FCC, antitrust).
- **Economic**: peering/transit markets, IXPs, content provider networks.

This fragmented governance is both a strength (no single point of control) and a challenge (conflicting policies, jurisdictional issues, fragmentation risk).

## 10. The measurement view

CAIDA and academic measurement projects map the Internet's actual topology — AS relationships, traffic matrices, routing paths. The "Internet graph" shows a core-periphery structure: a densely connected Tier 1/2 core, sparse access networks at the edges. Understanding this measured reality matters more than the theoretical model for capacity planning, security analysis, and policy.

## 10. Summary

The Internet's architecture is an economic and technical federation: ASes connected by BGP routing policies, tiered by transit/peering economics, physically realized in fiber and data centers, and increasingly dominated by content networks that own both ends. Its resilience comes from decentralization; its fragility from BGP's trust model and concentration. This architecture — not any single technology — is what makes the Internet the Internet.

## 11. The tiered ISP model and settlement-free peering

The Internet's economic architecture organizes networks into tiers:

- **Tier 1**: networks that reach every other network without paying for transit — settlement-free peering with all other Tier 1s; a handful exist (Lumen/CenturyLink, Arelion/Telia, GTT, Zayo, Cogent, NTT). They have no upstream provider — the "top" of the hierarchy.
- **Tier 2/3**: regional/global ISPs that buy transit from Tier 1s and peer with each other; they serve end customers and content networks.
- **Access networks**: last-mile providers — cable, DSL, fiber, cellular, Wi-Fi — connecting end users.

The economics: transit is paid per Mbps; peering is free at IXPs (Internet Exchange Points — hundreds worldwide, e.g., DE-CIX, AMS-IX, LINX) where networks interconnect directly. Content networks (Google, Meta, Netflix, Cloudflare) operate their own backbones and cache at ISPs — bypassing transit entirely for their own content (the "content network" or "hypergiant" phenomenon). This has inverted the traditional model: content companies now carry more traffic than the ISPs that carry them.

## 12. The physical substrate: fiber, cables, and data centers

The Internet's logical architecture runs on physical infrastructure:

- **Undersea cables**: ~500+ cables carry ~95% of intercontinental traffic — fiber pairs on the ocean floor, owned by consortia (Google, Meta, telecoms); repair ships fix breaks (anchors, fishing, earthquakes); cable landing stations are strategic chokepoints.
- **Terrestrial fiber**: long-haul routes between metros, metro rings within cities, access fiber to premises (FTTH/FTTP); DWDM (dense wavelength division multiplexing) packs hundreds of wavelengths per fiber pair.
- **Data centers**: hyperscale facilities (Google, AWS, Azure, Meta — millions of servers each) concentrate compute and content; edge data centers bring content closer to users (CDN points of presence).
- **IXPs and peering facilities**: carrier-neutral buildings where networks physically interconnect — the "meet-me rooms" of the Internet.

The physical layer's geography shapes everything: latency is bounded by speed of light in fiber (~200,000 km/s); submarine cable routes follow geopolitics (cable cuts during conflicts are real); data center locations follow power, cooling, and fiber access economics.

## 13. The Internet's resilience and fragility

The architecture's decentralized design provides remarkable resilience — no single point of failure, multiple paths, local autonomy. But specific fragilities persist:

- **BGP convergence**: routing changes propagate in seconds to minutes; a misconfigured route can blackhole traffic globally until corrected (the 2008 Pakistan Telecom YouTube hijack, repeated route leaks).
- **Concentration risk**: despite decentralization, traffic concentrates — a handful of CDNs serve most content; a major cloud region outage takes down thousands of services simultaneously (the 2021 Facebook BGP/DNS outage, AWS us-east-1 failures).
- **Physical chokepoints**: submarine cables, IXPs, and data centers are concentrated — a cable cut or facility fire disrupts whole regions.
- **DNS dependency**: the naming system is a hidden single point of failure for many services — DNSSEC, anycast, and multi-provider DNS mitigate but don't eliminate it.

The Internet survives because failures are usually local and redundant — but the trend toward consolidation (fewer, larger players) increases blast radius. The architecture's resilience is a property of distribution; its fragility grows as distribution declines.

## 14. BGP operation: a worked example

Consider a content provider "ContentCo" with AS 64500 announcing prefix 203.0.113.0/24. It peers at two IXPs: with "EdgeNet" (AS 64600) in Amsterdam and with "BigTransit" (AS 64510) in Frankfurt. The route propagation looks like:

```
ContentCo (64500) ──peering──> EdgeNet (64600) ──transit──> Tier1A (174) ──peering──> EyeballISP (3356)
ContentCo (64500) ──transit───> BigTransit (64510) ──peering──> Tier1B (3356) ──peering──> EyeballISP
```

Each AS prepends its own ASN when announcing to a peer. EyeballISP receives two paths: `3356 174 64600 64500` and `3356 64510 64500`. If both paths are otherwise equal, BGP prefers the shorter AS path — the first path — so Amsterdam users get routed via EdgeNet. If EdgeNet's link fails, BGP withdraws that prefix announcement, and EyeballISP converges on the BigTransit path. This is why route convergence takes time: every router on the path must process the withdrawal and update its Adj-RIB-In before the best path changes.

BGP policies express business relationships via **import/export filters** and **local preference** values. A typical ISP policy: prefer customer routes > peer routes > provider routes (the Gao-Rexford model, which provably converges to stable routing — an important theoretical result, since naive BGP policies can oscillate forever).

## 15. RPKI and route security in depth

The Resource Public Key Infrastructure (RFC 6480 series) adds cryptographic validation to BGP. The hierarchy mirrors the allocation chain:

1. **RIRs** (ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC) issue **resource certificates** binding an ASN to its address blocks.
2. **Operators** create **ROAs (Route Origin Authorizations)** — signed statements "AS 64500 is authorized to announce 203.0.113.0/24 with prefix length ≤ 24."
3. **RPKI validators** fetch ROAs and classify received routes as **Valid**, **Invalid**, or **NotFound**.

A route is *Valid* only if an ROA authorizes exactly that (prefix, origin ASN, max-length) triple. Operators configure policies like "prefer Valid over NotFound over Invalid" or "reject Invalid." Deployment has grown steadily — a large fraction of IPv4/IPv6 space is now covered — but validation is not universal, and RPKI protects against *accidental* misconfiguration and casual hijacks more than against a determined attacker who compromises an authorized AS.

Complementary efforts include **IRR (Internet Routing Registry)** databases (legacy, less secure), **MANRS** (norms for filtering and coordination), and BGP monitoring services (BGPStream, RouteViews, RIPE RIS) that provide the measurement data needed to detect anomalies quickly.

## 16. Content networks and the hypergiant effect

The most important structural change in Internet architecture over the last two decades is the rise of **content networks** — Google, Meta, Amazon, Microsoft, Netflix, Apple — that own servers in hundreds of locations and carry a majority of global traffic. Measurements consistently show a small set of ASes carrying most bytes: content providers and the tier-1 backbones that interconnect them.

This changes the economics fundamentally. A traditional ISP sells transit; a hypergiant buys it at enormous scale and then peers directly with access networks — often settlement-free — because both sides benefit. The result is a two-tier traffic pattern: hypergiant-to-hypergiant traffic flows over private peering at IXPs (much of it never touches a Tier-1 backbone), while the "long tail" of smaller networks still buys transit.

The architectural consequence is **bypass**: an eyeball ISP may receive 40–60% of its traffic directly from content networks it peers with, bypassing its transit providers entirely. This reduces costs but also reduces the transit providers' ability to see or shape traffic — a tension that plays out in net neutrality debates and in the shifting power balance between access ISPs and content platforms.

## 17. Latency, distance, and the speed-of-light constraint

A hard physical bound shapes all Internet design: signals in fiber travel at roughly **200,000 km/s** (about two-thirds of the speed of light in vacuum). Round-trip time between continents is therefore bounded below by distance — roughly 70–90 ms between US East and Europe, ~150–180 ms US-to-Asia-Pacific. No protocol engineering can beat this; only moving content closer can.

This is the physical justification for CDNs and edge computing: replicate data near users to reduce the speed-of-light component of latency. It also explains why the "flattening" of the Internet (content networks reaching deeper into access networks) improves performance — it shortens the physical path, not just the logical one. Submarine cable routes matter enormously: a cable that lands in Marseille rather than Valencia changes which European cities get low-latency transatlantic routes.

## 18. Exercises

1. **BGP path selection.** Given the following received routes at router R for prefix 198.51.100.0/24, apply Cisco-style BGP best-path selection (weight → local pref → locally originated → AS-path length → origin → MED → eBGP over iBGP → lowest IGP metric → oldest/lowest router ID) and explain which route wins: (a) via iBGP, local-pref 200, AS-path len 4; (b) via eBGP, local-pref 200, AS-path len 5; (c) via eBGP, local-pref 150, AS-path len 3.

2. **Peering economics.** Two networks exchange 10 Gbps of traffic: A sends B 8 Gbps, B sends A 2 Gbps. Argue whether settlement-free peering is fair, and describe what "paid peering" might look like. How does traffic ratio affect the negotiation?

3. **RPKI validation.** An operator receives route `203.0.113.0/24` from AS 64500, but the ROA says prefix `203.0.113.0/22` max-length 24 origin AS 64501. Classify the route (Valid/Invalid/NotFound) and justify. What happens if the ROA's max-length were 22 instead?

4. **Anycast failure analysis.** A DNS resolver uses anycast for `dns.example.com` announced in Frankfurt, Singapore, and São Paulo. Describe what happens to clients in each region if the Frankfurt site fails, and why this is preferable to unicast for DNS.

5. **Measurement exercise.** Use `traceroute` and `bgp.he.net` (or `whois -h whois.radb.net`) to trace the AS path from your machine to a well-known site. Identify which ASes are Tier-1, which are content networks, and where peering vs transit likely occurs.

## 19. Further reading

- RFC 4271 — BGP-4 specification.
- Gao & Rexford, "Stable Internet Routing Without Global Coordination," IEEE/ACM ToN, 2001 — the provably-stable BGP model.
- Huston, "Interconnecting Networks," Cisco Press — readable treatment of BGP and peering economics.
- Labovitz et al., "Internet Inter-Domain Traffic," SIGCOMM 2010 — empirical study of traffic concentration.
- RIPE NCC and CAIDA measurement reports — current data on AS topology and traffic matrices.
- RFC 6480–6487 — RPKI architecture and router protocol.

## 20. The interconnection ecosystem: IXPs and carrier hotels

Internet Exchange Points deserve a closer look because they are where the logical architecture becomes physical. An IXP is a neutral, carrier-neutral facility where networks plug into a shared switching fabric — typically a large Layer-2 Ethernet switch or a routed platform — and exchange traffic directly. The largest IXPs (DE-CIX Frankfurt, AMS-IX Amsterdam, LINX London, Equinix Ashburn) switch terabits per second and host hundreds of member networks.

The economics are elegant: instead of N networks each buying transit to reach each other (N² connections), they all peer at one point (N connections). This is a classic network externality — each additional member makes the IXP more valuable to everyone else. IXPs also provide a neutral meeting ground where competitors can interconnect without either hosting the other's routers.

Carrier hotels and meet-me rooms are the physical buildings where IXPs, backbone PoPs, and content caches co-locate. A single building in Ashburn, Virginia or Amsterdam may host dozens of networks' routers in the same rack space — latency between peers drops to microseconds, and the "last mile" of the Internet's core is literally a patch cable.

## 21. Traffic engineering and the economics of transit

Transit pricing shapes the entire topology. ISPs typically bill by **95th percentile**: they measure bandwidth every 5 minutes over a month and bill at the rate exceeded only 5% of the time — a compromise between peak and average that tolerates bursts. This creates interesting dynamics: ISPs have incentives to smooth traffic, cache aggressively, and peer settlement-free to reduce the 95th percentile.

Traffic engineering within an AS uses **hot-potato vs cold-potato routing**: hot-potato dumps traffic to the nearest exit (minimizing the ISP's own cost), cold-potato carries it further to give the peer a better route. The choice affects latency, cost, and resilience. Content networks tend toward cold-potato (they control both ends and optimize end-to-end latency); access ISPs toward hot-potato (they want to offload traffic quickly).

The result is a complex economic equilibrium: peering where traffic ratios are balanced, transit where they're not, caching to reduce long-haul traffic, and anycast to distribute load. Understanding these incentives explains why the Internet looks the way it does — it is an emergent economic structure, not a designed one.

## 22. Exercises (continued)

6. **95th percentile calculation.** Given hourly bandwidth samples (Gbps) for a month, compute the 95th percentile billing rate. Explain why ISPs use this instead of peak or average, and how a content network might optimize its traffic profile.

7. **Hot-potato vs cold-potato.** An ISP has two exit points to reach a destination: a nearby one (2 ms away, higher cost) and a distant one (20 ms away, lower cost). Under hot-potato routing, which is chosen? Under cold-potato? Which does a content network prefer and why?

8. **IXP topology.** Draw the AS-level topology for three networks peering at an IXP plus a Tier-1 transit provider. Label which links are settlement-free peering vs paid transit, and trace a packet from a customer of Network A to a server on Network C.
