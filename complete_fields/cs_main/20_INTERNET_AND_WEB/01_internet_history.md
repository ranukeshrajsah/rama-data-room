---
id: web-001
title: "The Internet's History: From ARPANET to the Global Network"
domain: internet_and_web
subdomain: history
abstract: "A historical account of the Internet: ARPANET's origins (1969), TCP/IP's adoption (1983 flag day), NSFNET and commercialization (1980s–90s), the World Wide Web (1989–91), dot-com boom, and the modern Internet's architecture, governance, and scale."
keywords: [ARPANET, TCP/IP, NSFNET, commercialization, World Wide Web, DNS, browser wars, dot-com, IETF, ICANN]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["Leiner et al., 'A Brief History of the Internet', Internet Society, 1997/2003", "Abbate, 'Inventing the Internet', MIT Press, 1999", "RFC 1, 'Host Software', 1969", "Berners-Lee, 'Weaving the Web', 1999", "Castells, 'The Rise of the Network Society', 1996"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/01_internet_history.md
document_type: document
last_reviewed: 2026-11-25
---

# The Internet's History

## 1. Before the Internet: packet switching theory

The conceptual foundation was packet switching — breaking messages into small packets routed independently — developed independently by Paul Baran (RAND, 1960s, for survivable military communications) and Donald Davies (NPL, UK, 1965, who coined "packet"). Leonard Kleinrock's queuing-theory work at UCLA (1961–62) proved packet switching's efficiency. These ideas made ARPANET possible.

## 2. ARPANET (1969–1983)

The ARPANET, funded by DARPA, connected its first nodes on October 29, 1969: UCLA, SRI, UCSB, and Utah. The first message ("LOGIN") crashed after two letters — the system was barely functional. By 1971 it had 15 nodes; by 1973, 35.

Key developments:

- **Host-to-host protocol**: NCP (Network Control Protocol) — the precursor to TCP/IP.
- **Email** (1971, Ray Tomlinson): the killer app — networked communication drove adoption more than resource sharing.
- **TCP/IP** (1974, Vint Cerf and Bob Kahn): designed to connect heterogeneous networks — the "internet" (inter-network) concept. Cerf and Kahn's paper "A Protocol for Packet Network Intercommunication" (1974) defined the architecture.
- **1983 flag day**: ARPANET switched entirely from NCP to TCP/IP — the date historians mark as "the Internet's birthday."

## 3. TCP/IP and the RFC culture

TCP/IP's specifications were published as RFCs (Request for Comments) — informal, public documents open to anyone. This culture of open, evolving standards (vs. formal standards bodies) enabled rapid innovation. Jon Postel managed RFC assignment and later IANA (Internet Assigned Numbers Authority) — the steward of the Internet's numbering and naming resources.

Key RFCs: RFC 791 (IPv4), RFC 793 (TCP), RFC 1034/1035 (DNS, 1987 — replacing the hosts file), RFC 1122 (host requirements).

## 4. NSFNET and the transition to public infrastructure (1980s–90s)

The National Science Foundation created NSFNET (1985–86) to connect supercomputing centers — a T1 (1.5 Mb/s) backbone that grew to T3 (45 Mb/s) by 1991. NSFNET's acceptable-use policy prohibited commercial traffic, but it connected regional networks that wanted to serve business users. The policy changed in 1991–93 as commercial ISPs emerged.

Key events:

- **1989**: first commercial email provider (MCI Mail).
- **1990**: ARPANET decommissioned; NSFNET becomes the backbone.
- **1991**: NSFNET lifts commercial restrictions; the Internet opens to business.
- **1995**: NSFNET decommissioned; commercial backbone providers (UUNET, PSINet, Sprint) take over — the Internet becomes fully privatized.

## 5. The World Wide Web (1989–1993)

Tim Berners-Lee at CERN invented the Web in 1989: HTML for documents, HTTP for transfer, URLs for addressing, and the first browser/editor (WorldWideWeb, later Nexus). In 1993 Marc Andreessen's **Mosaic** browser brought inline images and a graphical interface to the masses — the Web's killer moment. The Web was an application *on* the Internet, not the Internet itself — email, FTP, Usenet, and other services coexisted.

Browser wars (Netscape vs Microsoft, 1995–2001) and the dot-com boom/bust (1995–2001) commercialized the Web. Survivors (Amazon, Google, eBay) built durable businesses; the crash cleared speculative excess.

## 6. Governance and institutions

The Internet's governance is famously decentralized:

- **IETF** (Internet Engineering Task Force): protocol standards via RFCs — open, bottom-up.
- **ICANN** (1998): domain name and IP address coordination — the closest thing to a "governing body."
- **IANA**: technical coordination of numbers/names (now under ICANN/PTI).
- **RIRs** (Regional Internet Registries): allocate IP address blocks.
- **W3C** (1994): web standards (HTML, CSS).
- **WHATWG**: HTML/CSS living standards (forked from W3C in 2004).

No single entity "owns" the Internet — a feature, not a bug, enabling its resilience and innovation.

## 7. The modern Internet's scale

By 2024: ~5.4 billion users (two-thirds of humanity), ~200+ countries connected, hundreds of thousands of networks (ASes), and traffic dominated by video, cloud, and mobile. The architecture remains the 1983 TCP/IP design — remarkably stable — but the applications and business models on top have transformed completely.

## 8. The dot-com era and its lessons

The 1995–2001 dot-com boom/bust is instructive: speculative investment created thousands of startups, most failed when the bubble burst, but survivors (Amazon, Google, eBay, Yahoo) built durable businesses. The crash cleared excess while leaving infrastructure (fiber, data centers) and business models that enabled the next wave — Web 2.0 (social media, user-generated content), mobile, and cloud.

The era also established patterns: first-mover advantage, network effects, winner-take-most dynamics, and the tension between open protocols and proprietary platforms.

## 9. Lessons and patterns

- **End-to-end principle**: intelligence at the edges enabled innovation — nobody predicted the Web, video streaming, or IoT when TCP/IP was designed.
- **Open standards**: RFCs and open protocols (HTTP, TCP/IP) beat proprietary alternatives.
- **Accidental architecture**: the Internet wasn't designed for today's use — it evolved, and its simplicity made evolution possible.
- **Governance matters**: ICANN/IANA coordination prevents chaos in a shared resource (names/numbers).

## 9. Summary

The Internet's history is a story of research funding, protocol design, institutional transition, and accidental success. From ARPANET's four nodes to a global network carrying most of human communication, the technical architecture has remained remarkably stable while applications transformed everything. Understanding this history explains why the Internet works the way it does — and why its future will likely surprise us again.

## 10. The ARPANET era: 1969–1983

The ARPANET's first four nodes (UCLA, SRI, UCSB, Utah) connected in October 1969 — the first message was "LO" (attempted "LOGIN", crashed after two letters — an appropriately humble beginning). Key developments:

- **NCP (Network Control Protocol)**: the original host-to-host protocol — no layering, no TCP/IP; applications talked directly to NCP.
- **Email (1971)**: Ray Tomlinson's @-addressed email became the killer app instantly — the first demonstration that networked communication had value beyond resource sharing.
- **TCP (1974)**: Vint Cerf and Bob Kahn's "A Protocol for Packet Network Intercommunication" unified the design — one protocol for heterogeneous networks, the seed of internetworking.
- **Email, FTP, Telnet, NNTP**: the first application protocols — each invented the patterns (store-and-forward, file transfer, remote login, news) that persist today.
- **1983 flag day**: ARPANET switched from NCP to TCP/IP — the moment the Internet was born as a distinct entity from "a network."

The ARPANET proved the concept at small scale: packet switching worked, heterogeneous networks could interconnect, and applications (especially email) drove adoption. Its limitations — NCP's lack of layering, small scale, research funding — set the stage for the TCP/IP redesign that scaled it globally.

## 11. NSFNET and the transition to commercial Internet: 1980s–1990s

The National Science Foundation built NSFNET (1985–1995) to connect supercomputing centers — a T1 (1.5 Mbps) backbone that grew to T3 (45 Mbps) and beyond. NSFNET's architecture pioneered the modern Internet's tiered structure:

- **Regional networks**: NSF funded regional networks connecting universities — the access layer.
- **Backbone**: NSFNET connected the regions — the core.
- **Commercialization**: NSFNET's Acceptable Use Policy initially restricted commercial traffic; the 1991 policy change allowed commercial use — the catalyst for ISP formation.
- **Peering and transit economics**: commercial ISPs emerged, settlement-free peering at IXPs and paid transit created the economic fabric that persists today.

The early 1990s saw explosive growth: NSFNET traffic doubled every ~4 months; the Internet went from thousands to millions of hosts. The "commercial Internet" emerged as NSFNET decommissioned (1995) and the routing was handed to commercial backbone providers — the privatization that made the Internet a market rather than a research project.

## 12. The Web and the browser era: 1989–2000s

Tim Berners-Lee's 1989 proposal at CERN — "Information Management: A Proposal" — envisioned hypertext over the Internet. By 1991 he had HTTP, HTML, the first browser (WorldWideWeb/Nexus), and the first server. The Web's genius was simplicity: URLs name everything, HTTP retrieves everything, HTML describes everything — a universal information space built on open protocols.

The 1990s browser wars and commercialization:

- **Mosaic (1993)**: NCSA's graphical browser made the Web accessible — inline images, clickable links, cross-platform.
- **Netscape Navigator (1994)**: commercial browser, introduced JavaScript (1995), SSL (HTTPS), cookies; dominated early Web.
- **Internet Explorer (1995)**: Microsoft's bundling strategy won the first browser war — but at the cost of stalling web standards (the "browser wars" froze HTML/CSS evolution for years).
- **Mozilla/Firefox (2004)**: the open-source counterattack — restored standards competition; Firebug/DevTools culture.
- **Chrome (2008)**: Google's WebKit fork (Blink) — V8 JavaScript engine made JS fast enough for applications; triggered the SPA era.

The dot-com boom/bust (1995–2002) funded the infrastructure buildout — fiber, data centers, the first ISPs — that the Web's growth required. The survivors (Amazon, Google, eBay) became the platform companies that now dominate Internet traffic and infrastructure.

## 13. Web 2.0, mobile, and the platform era: 2000s–2010s

The 2000s transformed the Web from document browser to application platform:

- **Ajax (2005)**: asynchronous JavaScript + XML — Gmail (2004), Google Maps (2005) demonstrated rich applications without page reloads; the term "Web 2.0" captured the shift to user-generated content and participation.
- **Social media**: Friendster → MySpace → Facebook (2004) → Twitter (2006) → Instagram/Snapchat — the social graph became the Web's organizing principle.
- **Mobile**: iPhone (2007) put a Web browser in every pocket; responsive design and mobile-first development became mandatory; app stores created the native-app alternative.
- **Cloud**: AWS (2006), Azure, GCP — infrastructure as a service made anyone a "web company"; the data center replaced the server room.
- **Streaming**: YouTube (2005), Netflix streaming (2007), Twitch — video became the dominant traffic type; CDNs became essential.

The platform era concentrated power: Google, Meta, Amazon, Apple, Microsoft control search, social, commerce, devices, and cloud — an unprecedented consolidation of Internet infrastructure and attention.

## 14. Formal timeline: milestones in order

A compact reference of the dates that matter, useful for cross-checking claims in other sources:

| Year | Event | Significance |
|------|-------|--------------|
| 1961–62 | Kleinrock's queuing analysis of packet switching (MIT) | First mathematical proof that packet switching could outperform circuit switching |
| 1965 | Baran's distributed communications report (RAND); Davies coins "packet" (NPL) | Independent invention of the core idea |
| 1969 | ARPANET first nodes connected (Oct 29) | First operational packet-switched wide-area network |
| 1971 | Email introduced (Tomlinson); first international connection (UCL) | Killer application; proof networks span continents |
| 1972 | First public demonstration of ARPANET at ICCC | "The network" becomes visible to researchers |
| 1973 | TCP first described in Cerf & Kahn paper series | The internetworking protocol concept is born |
| 1974 | "A Protocol for Packet Network Intercommunication" published | The canonical TCP paper |
| 1982 | TCP/IP suite adopted as ARPANET standard; NCP phased out | The transition begins |
| 1983 | Flag day: all ARPANET hosts switch to TCP/IP | Conventional "birth of the Internet" |
| 1984 | DNS proposed (Mockapetris); first domain names registered | The naming system replaces the hosts file |
| 1986 | NSFNET backbone operational (56 kb/s → 1.5 Mb/s T1) | Research network scales nationally |
| 1988 | Morris Worm infects ~10% of Internet hosts | First major security event; CERT/CC founded |
| 1989 | Berners-Lee writes "Information Management: A Proposal" at CERN | The Web is conceived |
| 1991 | Web public announcement; NSFNET opens to commercial traffic | The Web and the commercial Internet coincide |
| 1993 | Mosaic released by NCSA | The graphical Web reaches the public |
| 1995 | NSFNET backbone decommissioned; Sun/Oracle partnership fails | Private backbone market takes over |
| 1998 | ICANN created (IANA functions transferred from Jon Postel) | Formal governance of names and numbers |
| 2007 | iPhone released | The Internet goes mobile-first |
| 2015 | IANA stewardship transition to ICANN/PTI | U.S. government role ends; multi-stakeholder model |
| 2024 | ~5.4 billion users; ~1 million BGP prefixes | The Internet carries most human communication |

## 15. Technical deep dive: NCP vs TCP/IP

Understanding the 1983 flag day requires understanding what changed technically. NCP was a monolithic host-to-host protocol: it provided a single service between two hosts, with no layering, no internetworking abstraction, and no concept of a network of networks. If ARPANET had stayed on NCP, connecting to other networks (satellite links, packet radio, Ethernet) would have required either a common protocol everywhere or ad-hoc translators.

TCP/IP solved this by introducing two layers. **IP (RFC 791)** is deliberately dumb: it provides best-effort, unreliable datagram delivery between hosts, with no guarantees — just routing and fragmentation. **TCP (RFC 793)** adds reliability on top: sequencing, acknowledgments, retransmission, flow control, and congestion control. Other transport protocols (UDP, later QUIC) could substitute without changing IP.

The key design property was **end-to-end**: intelligence lives at the hosts, the network core stays simple. This is why the same architecture that carried ARPANET's kilobytes-per-second in 1969 carries 4K video streams in 2026. It is also why the Internet's architecture has been remarkably stable — the hard problems (naming, security, congestion) were pushed to the edges where they could evolve independently.

## 16. Email as the first killer application

Email's history is worth studying because it established patterns that persist. Tomlinson chose the `@` sign in 1971 because it was an underused character on teletypes and intuitively meant "at." The first network email connected ARPANET machines; the first *international* email went to University College London in 1973.

Email drove protocol design more than any other application: it required **store-and-forward** delivery (the Message Transfer Agent pattern), which shaped SMTP (RFC 821, later 5321) and the entire mail infrastructure — MX records, relays, spam filters — that still runs the Internet's most critical service. Usenet (1979), FTP (1971), and Telnet rounded out the first application suite, each establishing a pattern: a small set of text-based protocols, minimal authentication (the Internet was small and trusted), and open specifications.

The lesson generalizes: on an open network, the killer application is usually the one that connects *people*, not machines. Resource sharing was the stated ARPANET goal; communication was the actual one.

## 17. DNS: the naming system that made the Web possible

Before DNS, the Internet used a single `hosts.txt` file maintained by SRI and distributed by FTP — workable for hundreds of hosts, unworkable for millions. Paul Mockapetris designed DNS in 1983 (RFCs 882/883, superseded by 1034/1035 in 1987) as a **distributed, hierarchical, cached** naming system:

- **Hierarchy**: `www.example.com` is a tree — root → TLD (`com`) → domain (`example`) → host (`www`). Each level is administered independently.
- **Delegation**: the root zone delegates `com` to Verisign's servers, `com` delegates `example.com` to the registrant's nameservers. No central authority needs global knowledge.
- **Caching**: resolvers cache answers with TTLs — most DNS queries never reach authoritative servers.
- **UDP first**: queries are small and latency-sensitive; TCP fallback handles large responses and zone transfers.

DNS's design anticipated scale: it is still the largest distributed database ever deployed, handling hundreds of billions of queries daily, and it worked because it is hierarchical and cached rather than flat and centralized. Its weaknesses — no built-in authentication (leading to cache poisoning and spoofing, mitigated by DNSSEC) and its role as a single point of failure — remain active engineering problems.

## 18. Governance history: from Postel to ICANN

Jon Postel ran IANA informally for decades — assigning RFC numbers, managing the protocol registry, and allocating IP blocks — essentially as a benevolent dictator. The 1998 creation of **ICANN** formalized this: a nonprofit coordinating domain names, IP addresses, and protocol parameters under a multi-stakeholder model. The 2016 transition (completed October 2016) ended the U.S. government's direct contract role, completing the multi-stakeholder handover.

The model is unusual: governments have a voice (through the Governmental Advisory Committee) but no veto; technical communities, registries, registrars, and civil society share authority. It has survived criticism — accusations of U.S. capture, ICANN accountability concerns, and debates over new TLDs — but the core functions (root zone management, IP allocation via RIRs, protocol parameter registries) have remained stable and largely apolitical. The alternative histories are instructive: a UN-governed DNS or a purely commercial one would have been very different systems.

## 19. Exercises

1. **Timeline ordering.** Arrange these events in order and explain the causal links: ARPANET flag day, DNS deployment, NSFNET decommissioning, Mosaic release, ICANN founding. Which events were causes vs. coincidences?

2. **Protocol comparison.** Write a table comparing NCP and TCP/IP along: layering, internetworking support, transport reliability, address space, and failure handling. Why did the 1983 flag day have to happen all at once rather than gradually?

3. **Counterfactual analysis.** Suppose ARPANET had never switched to TCP/IP. Describe two plausible alternative Internet architectures and their likely failure modes.

4. **Email and infrastructure.** Trace how a single SMTP message travels from sender to recipient in 2026: which protocols (DNS MX, SMTP, TLS) and systems are involved? What parts of this infrastructure date to the 1970s–80s?

5. **Governance essay.** Argue for or against the claim: "The Internet's decentralized governance is its greatest strength and its greatest risk." Use specific examples (ICANN, BGP, root zone) to support your position.

## 20. Further reading

- Leiner et al., "A Brief History of the Internet" (Internet Society) — the standard short history.
- Abbate, *Inventing the Internet* (MIT Press, 1999) — definitive scholarly history of ARPANET/Internet.
- Cerf & Kahn, "A Protocol for Packet Network Intercommunication," IEEE Trans. Comm., 1974 — the founding TCP paper.
- Mockapetris, "Domain Names — Concepts and Facilities," RFC 882 (1983).
- Berners-Lee, *Weaving the Web* (1999) — first-person account of the Web's invention.
- RFC 7330, "The History of the Internet in a Nutshell" — condensed timeline by Vint Cerf.
