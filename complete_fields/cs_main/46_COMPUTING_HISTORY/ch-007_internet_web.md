---
id: ch-007
title: "The Internet and the World Wide Web: From ARPANET to the Web"
domain: computing_history
subdomain: internet_history
abstract: "The internet and World Wide Web transformed computing from isolated machines to a global network. This treatise covers the development of ARPANET, TCP/IP, the emergence of the internet, the invention of the World Wide Web by Tim Berners-Lee, the browser wars, and the internet's impact on society and commerce."
keywords: [internet, ARPANET, TCP/IP, World Wide Web, Tim Berners-Lee, browsers, HTTP, HTML, web history]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Abbate, 'Inventing the Internet' (1999)", "Leiner et al., 'A Brief History of the Internet' (2009)", "Berners-Lee, 'Weaving the Web' (1999)", "Cerf & Kahn, 'A Protocol for Packet Network Interconnection' (1974)"]
evidence_class: historically_documented
related: [ch-004, ch-008]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/46_COMPUTING_HISTORY/ch-007_internet_web.md
document_type: document
last_reviewed: 2026-11-25
---

# The Internet and the World Wide Web: From ARPANET to the Web

The internet and World Wide Web transformed computing from isolated machines to a global network connecting billions of people. This treatise covers the development of ARPANET, TCP/IP, the emergence of the internet, the invention of the World Wide Web, and the internet's impact on society.







## ARPANET (1969–)

### Origins

The **Advanced Research Projects Agency Network (ARPANET)** was created by the US Department of Defense's Advanced Research Projects Agency (ARPA). It was designed to connect research computers for resource sharing and communication.

### First connection

On October 29, 1969, the first ARPANET message was sent from UCLA to SRI: "LO" (attempting "LOGIN"), which crashed the system after two letters. The first successful connection was established on October 16, 1969, between UCLA and SRI.

### Early nodes

The first four nodes were UCLA, SRI, UCSB, and University of Utah. By 1971, ARPANET had 15 nodes; by 1972, 37 nodes.

### Packet switching

ARPANET used packet switching: data broken into packets, routed independently, and reassembled at the destination. This was more efficient than circuit switching and enabled resource sharing.

## TCP/IP (1974–)

### The protocol suite

**Vint Cerf** and **Bob Kahn** developed TCP/IP (Transmission Control Protocol/Internet Protocol) in 1974. TCP/IP provided:

- **Interconnection**: connecting different networks ("internet" = internetwork).
- **Reliability**: error detection and correction.
- **Routing**: directing packets to destinations.
- **Abstraction**: hiding network complexity from applications.

### The internet is born

On January 1, 1983, ARPANET switched from NCP (Network Control Program) to TCP/IP. This date is considered the birth of the internet. The transition enabled different networks to interconnect, creating the "network of networks."

### DNS (1983)

The Domain Name System (DNS) was introduced to replace numeric IP addresses with human-readable names (example.com). DNS is hierarchical and distributed, enabling scalable name resolution.

## The internet expands (1980s–1990s)

### NSFNET (1985)

The National Science Foundation Network (NSFNET) connected supercomputing centers and universities, providing high-speed backbone for research. NSFNET was decommissioned in 1995, leading to commercialization.

### Commercial internet (1990s)

The internet transitioned from research to commercial use:

- **ISPs**: commercial Internet Service Providers.
- **Web browsers**: Mosaic (1993), Netscape Navigator (1994), Internet Explorer (1995).
- **E-commerce**: Amazon (1994), eBay (1995), PayPal (1998).
- **Search engines**: AltaVista (1995), Google (1998).

## The World Wide Web (1989–)

### Tim Berners-Lee's invention

**Tim Berners-Lee**, working at CERN in 1989, proposed the World Wide Web: a system for sharing information using hypertext. He developed:

- **HTML (HyperText Markup Language)**: for creating web pages.
- **HTTP (HyperText Transfer Protocol)**: for transferring web pages.
- **URL (Uniform Resource Locator)**: for addressing web resources.
- **Browser/editor**: WorldWideWeb (later renamed Nexus).

On August 6, 1991, Berners-Lee published the first web page at info.cern.ch.

### The web vs. the internet

The **internet** is the network infrastructure; the **World Wide Web** is a service that runs on the internet. The web uses HTTP, HTML, and URLs to share hyperlinked documents.

### Browser wars (1990s)

- **Mosaic** (1993): first popular graphical browser.
- **Netscape Navigator** (1994): commercial browser, dominated early web.
- **Internet Explorer** (1995): Microsoft's browser, bundled with Windows.
- **Browser wars**: Netscape vs. Internet Explorer competition drove web innovation.
- **Firefox** (2004): Mozilla's open-source browser.
- **Chrome** (2008): Google's browser, now dominant.
- **Safari** (2003): Apple's browser.

## The dot-com boom and bust (1995–2000)

The internet's commercialization led to a speculative bubble:

- **Dot-com companies**: thousands of internet startups.
- **Venture capital**: massive investment in internet companies.
- **Stock bubble**: NASDAQ peaked in March 2000, then crashed.
- **Bust**: many dot-com companies failed, but infrastructure and business models survived.

## The social web and Web 2.0 (2000s)

### Web 2.0

Web 2.0 describes the shift from static web pages to interactive, user-generated content:

- **Social media**: Facebook (2004), Twitter (2006), Instagram (2010).
- **User-generated content**: YouTube (2005), Wikipedia (2001).
- **Web applications**: Gmail, Google Docs, Facebook.
- **AJAX**: asynchronous JavaScript and XML for dynamic pages.

### Mobile internet (2007–)

The iPhone (2007) and Android (2008) made the internet mobile:

- **Smartphones**: internet access anywhere.
- **Mobile apps**: app ecosystems (App Store, Google Play).
- **Social media**: mobile-first platforms.
- **E-commerce**: mobile shopping.

## The modern internet

### Scale

- **5+ billion users**: over 60% of world population.
- **Exabytes of data**: massive data generation.
- **Global infrastructure**: submarine cables, satellites, data centers.

### Services

- **Search**: Google, Bing, DuckDuckGo.
- **Social media**: Facebook, Instagram, Twitter, TikTok, LinkedIn.
- **E-commerce**: Amazon, Alibaba, eBay.
- **Streaming**: Netflix, YouTube, Spotify.
- **Cloud computing**: AWS, Azure, GCP.

### Challenges

- **Privacy**: surveillance, data collection.
- **Security**: cyberattacks, misinformation.
- **Inequality**: digital divide.
- **Governance**: content moderation, antitrust.
- **Environmental**: energy consumption, e-waste.

## Assessment

The internet and World Wide Web are among the most transformative technologies in history. They connected the world, democratized information, and created new economic and social paradigms. The transition from ARPANET to the internet to the web was driven by visionary individuals (Cerf, Kahn, Berners-Lee) and collaborative research. The internet's impact on society—communication, commerce, culture, politics—is still unfolding.

---

## Deep dive: ARPANET architecture

### Packet switching

ARPANET's key innovation was **packet switching**: data broken into small packets, each routed independently through the network, and reassembled at the destination. This contrasted with **circuit switching** (traditional telephone), where a dedicated path is established for the entire communication.

Packet switching advantages:

- **Efficiency**: bandwidth shared among many users.
- **Robustness**: packets can be rerouted around failures.
- **Asynchrony**: no need for synchronized communication.
- **Scalability**: new nodes can join without central coordination.

The theoretical foundation was laid by Paul Baran (RAND, 1964) and Donald Davies (National Physical Laboratory, UK, 1965), who independently developed packet switching concepts.

### Interface Message Processors (IMPs)

Each ARPANET node had an **IMP**—a dedicated minicomputer (Honeywell DDP-516) that handled packet switching. Host computers connected to IMPs via serial interfaces; IMPs communicated with each other via 50 kbps leased lines. This separation of concerns—**hosts did computing, IMPs did networking**—was an early form of the end-to-end principle.

### NCP and the transition to TCP/IP

The original ARPANET protocol was **NCP** (Network Control Program), which assumed a single network. TCP/IP was designed for **internetworking**: connecting heterogeneous networks. The transition on January 1, 1983, was a flag day—ARPANET switched entirely to TCP/IP, establishing the internet's protocol stack.

## Deep dive: TCP/IP protocols

### The protocol stack

The internet uses a layered protocol stack:

| Layer | Protocols | Function |
|---|---|---|
| Application | HTTP, SMTP, DNS, FTP | application-specific communication |
| Transport | TCP, UDP | end-to-end delivery, reliability |
| Network | IP, ICMP | routing, addressing |
| Link | Ethernet, Wi-Fi | physical transmission |

Each layer provides services to the layer above and uses services from the layer below. This modularity enabled innovation at each layer independently.

### TCP handshake and reliability

TCP provides **reliable, ordered, connection-oriented** delivery:

1. **Three-way handshake**: SYN → SYN-ACK → ACK establishes connection.
2. **Sequence numbers**: each byte numbered for ordering and retransmission.
3. **Acknowledgments**: receiver acknowledges received data.
4. **Retransmission**: lost packets resent after timeout.
5. **Flow control**: receiver advertises window size to prevent overwhelming sender.
6. **Congestion control**: sender adjusts rate based on network conditions (slow start, congestion avoidance).

TCP's reliability comes at the cost of latency and complexity. UDP provides **unreliable, unordered, connectionless** delivery—simpler and faster, used for streaming, gaming, and DNS.

### IP addressing and routing

**IPv4** uses 32-bit addresses (4.3 billion addresses)—insufficient for the modern internet. **IPv6** uses 128-bit addresses (3.4×10³⁸ addresses)—effectively unlimited. IPv6 adoption is gradual due to the enormous installed base of IPv4 infrastructure.

**CIDR** (Classless Inter-Domain Routing) replaced classful addressing, enabling flexible allocation. **NAT** (Network Address Translation) allows multiple devices to share a single public IP address, extending IPv4's life.

### DNS

The **Domain Name System** (1983) maps human-readable names (example.com) to IP addresses (93.184.216.34). DNS is:

- **Hierarchical**: root → TLD (.com) → domain (example.com) → subdomain (www.example.com).
- **Distributed**: each level managed by different organizations.
- **Cached**: resolvers cache responses to reduce load.
- **Anycast**: DNS servers replicated globally for redundancy and speed.

DNS is critical infrastructure—if DNS fails, the internet becomes unusable (names can't be resolved to IPs).

## Deep dive: the World Wide Web

### Berners-Lee's vision

Tim Berners-Lee proposed the web at CERN in 1989 as a way to share information among physicists. His key insight was **hypertext**: documents linked to each other, creating a web of information. The web's protocols:

- **HTML**: markup language for creating hypertext documents.
- **HTTP**: protocol for transferring web pages.
- **URL**: addressing scheme for web resources.

On August 6, 1991, the first web page went live at info.cern.ch. The web was designed to be **open and decentralized**: anyone could create a web server, anyone could create a browser, and anyone could link to any page.

### HTTP evolution

| Version | Year | Key features |
|---|---|---|
| HTTP/0.9 | 1991 | simple GET requests |
| HTTP/1.0 | 1996 | headers, status codes, multiple methods |
| HTTP/1.1 | 1997 | persistent connections, chunked encoding, host header |
| HTTP/2 | 2015 | binary protocol, multiplexing, header compression, server push |
| HTTP/3 | 2022 | QUIC transport, faster handshake, better loss recovery |

HTTP/2 and HTTP/3 dramatically improved web performance by multiplexing requests over a single connection and reducing latency.

### HTML and CSS evolution

**HTML** evolved from simple markup to complex document structure:

- **HTML4** (1997): standardized, SGML-based.
- **HTML5** (2014): semantic elements, multimedia, offline storage, WebSockets.

**CSS** (Cascading Style Sheets) separated presentation from content, enabling sophisticated layouts and responsive design.

### The browser wars

The browser wars shaped the web:

- **Mosaic** (1993): first popular graphical browser, made the web accessible.
- **Netscape Navigator** (1994): commercial browser, dominated early web, introduced JavaScript.
- **Internet Explorer** (1995): Microsoft's browser, bundled with Windows, achieved dominance through bundling.
- **The antitrust case**: US v. Microsoft (1998–2001) ruled that bundling IE with Windows was anticompetitive.
- **Firefox** (2004): Mozilla's open-source browser, challenged IE's dominance.
- **Chrome** (2008): Google's browser, introduced V8 JavaScript engine, now dominant.
- **Safari** (2003): Apple's browser, WebKit engine.
- **Edge** (2015): Microsoft's Chromium-based browser.

The browser wars drove innovation: JavaScript engines (V8, SpiderMonkey, JavaScriptCore), CSS features, HTML5 APIs, and performance optimizations.

## Deep dive: the dot-com boom and bust

### The speculative bubble

The internet's commercialization (1995–2000) created a speculative bubble:

- **Dot-com companies**: thousands of startups with ".com" names.
- **Venture capital**: massive investment with unrealistic expectations.
- **Stock bubble**: NASDAQ peaked at 5,048 on March 10, 2000, then crashed 78% by October 2002.
- **Bust**: many companies failed, but infrastructure (fiber optic cables), business models (e-commerce, advertising), and talent survived.

### Lessons learned

The dot-com bust taught:

- **Business models matter**: technology alone isn't enough.
- **Profitability matters**: growth without revenue is unsustainable.
- **Infrastructure persists**: the fiber optic cables laid during the boom enabled later growth.
- **Talent persists**: engineers and entrepreneurs from failed startups went on to found successful companies.

## Deep dive: Web 2.0 and social media

### Web 2.0 characteristics

Web 2.0 (coined ~2004) describes the shift from static web pages to interactive, user-generated content:

- **AJAX** (Asynchronous JavaScript and XML): dynamic page updates without reloading.
- **Web APIs**: REST, GraphQL for data access.
- **Social media**: user-generated content, social networking.
- **Web applications**: Gmail, Google Docs, Facebook—apps that run in the browser.
- **Cloud computing**: scalable backend infrastructure.

### The social web

Social media platforms transformed communication:

- **Facebook** (2004): social networking, later Meta.
- **Twitter** (2006): microblogging, real-time updates.
- **YouTube** (2005): video sharing.
- **Wikipedia** (2001): collaborative encyclopedia.
- **Instagram** (2010): photo sharing.
- **TikTok** (2016): short-form video.

Social media created new business models (advertising, influencer marketing) and new challenges (misinformation, privacy, addiction).

### Mobile internet

The iPhone (2007) and Android (2008) made the internet mobile:

- **Smartphones**: internet access anywhere, anytime.
- **Mobile apps**: app ecosystems (App Store, Google Play).
- **Mobile-first design**: websites and apps designed for touchscreens.
- **Location services**: GPS-enabled services.
- **Push notifications**: real-time alerts.

Mobile internet usage surpassed desktop by ~2016, fundamentally changing how people access information and communicate.

## Deep dive: internet governance and challenges

### Internet governance

The internet's governance is decentralized:

- **ICANN**: manages domain names and IP addresses.
- **IETF**: develops internet standards (TCP/IP, HTTP, etc.).
- **W3C**: develops web standards (HTML, CSS, etc.).
- **ISOC**: internet society, coordinates standards organizations.
- **National governments**: regulate content, privacy, security.

This decentralized governance enabled innovation but creates challenges for coordination and regulation.

### Net neutrality

**Net neutrality** is the principle that ISPs should treat all internet traffic equally—no blocking, throttling, or paid prioritization. The debate:

- **Proponents**: argue that net neutrality preserves the internet's openness and prevents ISPs from controlling content.
- **Opponents**: argue that net neutrality discourages infrastructure investment and that ISPs should be able to manage their networks.

The US has oscillated on net neutrality rules, with the FCC repealing rules in 2017 and restoring them in 2024.

### Privacy and surveillance

The internet enables unprecedented surveillance:

- **Data collection**: companies track users across websites and apps.
- **Government surveillance**: NSA, GCHQ, and other agencies monitor communications.
- **Encryption debates**: "going dark" vs. law enforcement access.
- **Privacy regulations**: GDPR (EU, 2018), CCPA (California, 2020).

The Snowden revelations (2013) exposed mass surveillance programs, sparking global debate about privacy and security.

### Platform power and antitrust

Tech giants (Google, Meta, Amazon, Apple, Microsoft) dominate internet services:

- **Market concentration**: few companies control search, social media, e-commerce, cloud computing.
- **Antitrust concerns**: allegations of monopolistic practices, self-preferencing, data advantage.
- **Content moderation**: platforms as gatekeepers of information.
- **Regulatory responses**: EU Digital Markets Act, US antitrust lawsuits.

The internet's decentralized architecture has been centralized by platform economics—creating new governance challenges.

## Timeline: internet and web milestones

| Year | Event | Significance |
|---|---|---|
| 1969 | ARPANET first message | packet switching begins |
| 1974 | TCP/IP proposed | internetworking protocol |
| 1983 | ARPANET switches to TCP/IP | internet is born |
| 1989 | Berners-Lee proposes web | World Wide Web invented |
| 1991 | First web page | web goes public |
| 1993 | Mosaic browser | web becomes accessible |
| 1995 | NSFNET decommissioned | internet commercialized |
| 1998 | Google founded | search engine era |
| 2001 | Wikipedia founded | collaborative knowledge |
| 2004 | Facebook founded | social media era |
| 2007 | iPhone released | mobile internet |
| 2010 | Instagram founded | visual social media |
| 2016 | TikTok launched | short-form video |
| 2020 | COVID-19 pandemic | internet becomes essential |

## Exercises and discussion questions

1. **Packet switching**: Why was packet switching more efficient than circuit switching for computer communication? What problems does it create (out-of-order delivery, congestion)?
2. **TCP vs. UDP**: When would you choose UDP over TCP? What applications benefit from UDP's unreliability?
3. **Browser wars**: Microsoft achieved dominance through bundling, then lost it to Chrome. What does this teach about platform competition?
4. **Dot-com bust**: Many dot-com companies failed, but the internet boomed afterward. What survived the bust? What was overvalued?
5. **Platform power**: Are tech giants too powerful? Should they be broken up? What are the trade-offs?

## Worked example: an HTTP request lifecycle

When you type `https://example.com/page` into a browser:

1. **DNS resolution**: the OS resolver queries DNS for example.com's IP (cached or recursive lookup through root → .com → example.com servers).
2. **TCP handshake**: SYN → SYN-ACK → ACK establishes a connection (or QUIC/UDP for HTTP/3).
3. **TLS handshake**: for HTTPS, client and server negotiate TLS 1.3, exchange certificates, establish session keys (~1–2 RTTs with TLS 1.3 resumption).
4. **HTTP request**: `GET /page HTTP/1.1` with headers (Host, Accept, Cookie, etc.).
5. **Server processing**: web server routes to application, queries database, renders HTML.
6. **HTTP response**: status line (`200 OK`), headers (Content-Type, Content-Length), body (HTML).
7. **Parsing and rendering**: browser parses HTML into DOM, CSS into CSSOM, combines into render tree, lays out, paints, composites.
8. **Subresources**: browser discovers `<img>`, `<script>`, `<link>` tags and fetches them—often dozens of requests, multiplexed over HTTP/2 or HTTP/3 connections.

Total latency for a simple page: ~100–500 ms on a good connection, dominated by DNS, TCP+TLS handshakes, and server response time. Modern optimizations (HTTP/3's 0-RTT, CDN edge caching, preconnect hints) target these bottlenecks.

## Case study: the browser monoculture risk

Chrome's dominance (~65% global share) created concerns:

- **Web platform power**: Chrome's implementation choices effectively define web standards.
- **Privacy**: Google's business model incentivizes data collection.
- **Security**: a Chrome vulnerability affects most of the web.
- **Innovation**: competing browsers have less incentive to innovate.

Responses: Mozilla's multi-stakeholder governance (Mozilla Corporation + Mozilla Foundation), Apple's WebKit (used in Safari), Microsoft's move to Chromium Edge, and regulatory pressure. The web's health depends on **browser diversity**—a monoculture risks stagnation and security monocultures.

## Exercise set: internet numerics

1. IPv4 has ~4.3 billion addresses; world population ~8 billion. How does NAT extend this? What are NAT's limitations (inbound connections, P2P, end-to-end principle)?
2. A TCP connection transfers 1 MB over a link with 100 ms RTT and 10 Mbps bandwidth. Using the bandwidth-delay product, how much data can be "in flight"? Why does TCP's slow start limit initial throughput?
3. HTTP/1.1 allowed 6 connections per host; HTTP/2 multiplexes over 1. Estimate the handshake overhead saved for a page with 50 subresources.
4. DNS TTL of 300 seconds: if a site changes IPs, how long until all resolvers see the change? What are the trade-offs of short vs. long TTLs?

## Further reading

- Abbate, J. *Inventing the Internet* (1999) — definitive history.
- Leiner et al. *A Brief History of the Internet* (2009) — concise overview.
- Berners-Lee, T. *Weaving the Web* (1999) — first-person account.
- Cerf, V. & Kahn, R. *A Protocol for Packet Network Interconnection* (1974) — TCP/IP paper.
- Zittrain, J. *The Future of the Internet* (2008) — internet governance.
- Wu, T. *The Attention Merchants* (2016) — business model of the internet.
