---
id: web-003
title: "The World Wide Web: Architecture, URIs, and the Document Model"
domain: internet_and_web
subdomain: web_fundamentals
abstract: "The Web as an information system: Berners-Lee's original architecture, URI/URL anatomy, HTTP's role, the document/web model (hypertext, links, browsers), and how the Web differs from the Internet it runs on."
keywords: [World Wide Web, URI, URL, hypertext, HTTP, HTML, browser, Berners-Lee, web architecture]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["Berners-Lee, 'Weaving the Web', 1999", "RFC 3986, Uniform Resource Identifier (URI): Generic Syntax", "WHATWG URL Standard", "W3C HTML Living Standard"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/03_world_wide_web.md
document_type: document
last_reviewed: 2026-11-25
---

# The World Wide Web







## 1. What the Web is (and isn't)

The **World Wide Web** is an information system built on the Internet — a global hypertext system where documents link to each other via URIs and are retrieved via HTTP. It is not the Internet itself: the Internet is the network infrastructure (TCP/IP, routing, physical links); the Web is an application that uses it. Email, FTP, and other services predate and coexist with the Web.

## 2. Berners-Lee's original design (1989–1991)

Tim Berners-Lee at CERN proposed a system to solve information fragmentation: a way to link documents across machines regardless of format or location. His design had four components:

- **URI (Uniform Resource Identifier)**: a string identifying a resource — the "name" of things.
- **HTTP (Hypertext Transfer Protocol)**: a simple protocol for retrieving resources.
- **HTML (HyperText Markup Language)**: a markup language for documents with embedded links.
- **Browser/editor**: software to view and create documents (WorldWideWeb, later Nexus).

The Web's genius was simplicity: everything is a resource identified by a URI, retrievable via HTTP, displayed as hypertext. No central server, no proprietary format — anyone could publish.

## 3. URI anatomy

A URI (RFC 3986, refined by WHATWG URL Standard) has this structure:

```
scheme://authority/path?query#fragment
```

- **Scheme**: `http`, `https`, `ftp`, `mailto`, `data`, etc. — defines how to access.
- **Authority**: `user:password@host:port` — typically just `host:port` (default port implied by scheme).
- **Path**: `/index.html` — resource location on the server.
- **Query**: `?key=value&key2=value2` — parameters for the resource.
- **Fragment**: `#section` — client-side reference within the resource (never sent to server).

Example: `https://user:pass@example.com:8443/path/to/page?query=1#section`

**IRI** (Internationalized Resource Identifier) extends URI to allow Unicode characters — `https://.jp/ー`.

## 4. The web's document model

The Web is fundamentally a **hypertext** system: documents contain links to other documents, creating a graph of interconnected information. Browsers render documents and follow links; the "web" is the emergent structure of all these links — not a physical thing but a conceptual graph.

Key properties:

- **Statelessness**: HTTP requests are independent — no server-side session required (though sessions are built via cookies).
- **Addressability**: every resource has a URI — the foundation of linking.
- **Openness**: anyone can publish (a static file server suffices), anyone can link.
- **Decentralization**: no central authority controls content — anyone can run a server.

## 5. The web today: beyond documents

The Web has evolved far beyond static hypertext documents:

- **Web applications**: SPAs, PWAs, web apps with app-like capabilities.
- **APIs**: REST, GraphQL, gRPC-Web — the Web as a machine-to-machine platform.
- **Real-time**: WebSockets, WebRTC, Server-Sent Events — bidirectional communication.
- **Media**: video streaming, WebGL/WebGPU graphics, WebAssembly compute.
- **Commerce**: e-commerce, payments, authentication.

The Web remains fundamentally document-and-link based, but the documents are now applications.

## 6. Web standards and governance

The Web's standards are managed by:

- **W3C** (World Wide Web Consortium, 1994): HTML, CSS, accessibility, semantic web — formal standards process.
- **WHATWG** (Web Hypertext Application Technology Working Group, 2004): HTML and URL living standards — faster, implementer-driven (browser vendors write the spec).
- **IETF**: HTTP, TLS, QUIC, WebSocket — transport and protocol standards.
- **ECMA TC39**: JavaScript/TypeScript.

The W3C/WHATWG split (2004) was significant: WHATWG took over HTML living standard development, prioritizing implementer consensus over committee process — faster evolution at the cost of formal rigor.

## 7. The Web's architectural layers

```
[ Application: HTML/CSS/JS, frameworks, APIs ]
[ Protocol: HTTP/HTTPS, WebSocket, WebTransport ]
[ Transport: TCP, QUIC (UDP) ]
[ Network: IP, DNS ]
[ Link: Ethernet, Wi-Fi ]
```

Each layer provides services to the one above; the Web is the application layer's realization on the Internet's infrastructure.

## 8. The Web's enduring properties

Despite decades of evolution, the Web retains its original virtues:

- **Universality**: works on any device with a browser.
- **Openness**: anyone can publish and link.
- **Decentralization**: no single point of control.
- **Simplicity at the core**: HTTP request/response, URI addressing, HTML rendering — the complexity is in applications, not the architecture.

## 8. The web's social and economic impact

The Web transformed society:

- **Information access**: democratized knowledge — anyone can publish and access.
- **Communication**: email, social media, messaging — transformed how people connect.
- **Commerce**: e-commerce, online payments — transformed retail.
- **Media**: streaming, user-generated content — transformed entertainment.
- **Work**: remote work, collaboration tools — transformed employment.
- **Politics**: misinformation, echo chambers, surveillance — new challenges.

The Web's openness enabled innovation but also created problems — the same properties that enabled Wikipedia enabled misinformation.

## 9. Summary

The World Wide Web is Berners-Lee's hypertext information system running on the Internet: URIs name resources, HTTP retrieves them, HTML renders them, browsers navigate the graph. It has grown from static documents to a platform for applications, APIs, and real-time communication, but its architectural foundation — stateless HTTP, universal addressing, open standards — remains remarkably stable. Understanding the Web means understanding this document-and-link model that has absorbed every computing paradigm thrown at it.

## 10. The Web's architecture: URIs, HTTP, HTML

The Web's three foundational technologies form a tight loop:

- **URIs (Uniform Resource Identifiers)**: the universal naming scheme — `scheme://authority/path?query#fragment`. HTTP(S) URIs identify resources; the URI is opaque to HTTP (the server interprets the path); fragments never reach the server (client-side only). URNs/URCs exist theoretically but HTTP URIs dominate.
- **HTTP**: the retrieval protocol — stateless request/response; GET retrieves representations, other methods manipulate; headers negotiate content type, encoding, caching.
- **HTML**: the representation format — hypertext documents with elements, attributes, and links; the browser renders the representation, follows links, executes embedded scripts.

The Web's genius is that these are *separable*: any protocol can serve any URI scheme; any format can be a representation; browsers render whatever they understand. This separation enabled the Web to absorb APIs (JSON over HTTP), applications (JavaScript), media (video/audio), and real-time (WebSockets) without changing its core model.

## 11. The browser as Web runtime

The browser is the Web's execution environment — a sophisticated application that:

- **Parses HTML/CSS/JS**: builds DOM and CSSOM trees, lays out and paints pixels.
- **Executes JavaScript**: the event loop, DOM APIs, fetch/WebSocket for network, Web APIs for device access.
- **Enforces security**: same-origin policy, CORS, CSP, sandboxed iframes, secure contexts (HTTPS required for powerful APIs).
- **Manages resources**: caching, prefetching, service workers (offline/PWA), storage APIs.

The browser's process model (site isolation, sandboxed renderers) contains compromised content; its rendering pipeline (parse → render tree → layout → paint → composite) is optimized for 60fps; its JavaScript engine (V8, SpiderMonkey, JavaScriptCore) compiles JS to native code. The browser is simultaneously a document viewer, an application runtime, and a security boundary — the most complex piece of software most users interact with daily.

## 12. The Web's evolution: documents to applications

The Web's trajectory shows remarkable architectural stability absorbing radical change:

- **Web 1.0 (1991–2004)**: static documents, hyperlinks, basic HTML — read-only information space.
- **Web 2.0 (2004–2010)**: Ajax, social media, user-generated content — the Web becomes participatory; JavaScript transforms pages into applications.
- **Web 3.0 / Semantic Web (aspirational)**: structured data, linked open data, machine-readable semantics — RDFa, JSON-LD, schema.org partially realized.
- **Web Applications (2010–present)**: SPAs, PWAs, WebAssembly — the browser runs full applications; the "page" becomes an app shell.
- **Decentralized Web aspirations**: IPFS, Solid, ActivityPub — attempts to return to Berners-Lee's original peer-to-peer vision vs the platform-centralized reality.

The Web's document-and-link model proved infinitely extensible: it hosts documents, applications, APIs, media, and increasingly the operating system's application layer (ChromeOS, web-based desktop environments). The URI-HTTP-HTML triad remains the foundation beneath every layer added since 1991.

## 13. The intellectual origins: hypertext before the Web

Berners-Lee did not invent hypertext — he synthesized several existing ideas into a working system. Ted Nelson coined "hypertext" and "hypermedia" in the 1960s and spent decades on **Project Xanadu**, an ambitious vision of transclusion, bidirectional links, and micropayment — never fully realized, but deeply influential. Douglas Engelbart's 1968 "Mother of All Demos" showed the NLS system with mouse, hypertext links, and collaborative editing.

Berners-Lee's contribution was not a new theory but a **pragmatic reduction**: where Xanadu wanted everything (versioning, royalties, two-way links), the Web wanted almost nothing — a URL, an HTTP GET, an HTML anchor tag. This simplicity was the design decision that made the Web deployable on 1990s infrastructure and adoptable by anyone with a text editor. The lesson is a recurring one in systems design: the winning protocol is often the one that does 80% of the job with 5% of the complexity, leaving room for the other 20% to be added later at the edges.

## 14. URI anatomy in detail

RFC 3986 defines the URI as a hierarchy of components. A precise parse of `https://user:pass@example.com:8443/a/b/../c?q=1&r=2#frag`:

- **Scheme**: `https` — defines the protocol semantics and default port (443).
- **Authority**: `user:pass@example.com:8443` — userinfo (rarely used; a security anti-pattern in URLs), host `example.com`, explicit port 8443.
- **Path**: `/a/b/../c` — hierarchical segments; `.` and `..` are normalized away by clients before sending (`/a/c`).
- **Query**: `q=1&r=2` — opaque key-value pairs; interpretation is application-specific.
- **Fragment**: `frag` — never transmitted to the server; used for client-side navigation (scroll to element, SPA routing).

Important properties:

- **Percent-encoding**: characters outside the allowed set are encoded as `%HH` (UTF-8 bytes) — `%20` for space. The query and path have different allowed-character sets.
- **Normalization**: schemes and hosts are case-insensitive; default ports are elided; dot-segments are removed; percent-encoding is normalized. These rules make `HTTPS://EXAMPLE.COM:443/` equivalent to `https://example.com/`.
- **Relative resolution**: a document at `https://a.com/dir/page.html` with link `../img/p.png` resolves to `https://a.com/img/p.png` — the basis of all relative linking and of CSS/JS resource loading.
- **URNs vs URLs**: URNs (`urn:isbn:...`) name resources without locating them; in practice, HTTP(S) URLs dominate because they combine name and location.

## 15. HTTP: the protocol beneath the Web

HTTP (RFC 9110/9112 for HTTP/1.1, RFC 9113 for HTTP/2, RFC 9114 for HTTP/3) is a request-response protocol. A minimal exchange:

```
GET /index.html HTTP/1.1
Host: example.com
Accept: text/html

HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 1234

<!DOCTYPE html>...
```

Key semantic properties:

- **Statelessness**: each request is independent; no server-side connection state is required (sessions are an application-layer fiction built on cookies or tokens).
- **Methods**: GET (safe, idempotent retrieval), HEAD (metadata only), POST (submit data), PUT (idempotent replace), DELETE, PATCH, OPTIONS, TRACE. Safe methods don't change state; idempotent methods can be retried safely.
- **Status codes**: 1xx informational, 2xx success, 3xx redirection, 4xx client error, 5xx server error. The code classes matter more than the specific codes.
- **Content negotiation**: `Accept`, `Accept-Language`, `Accept-Encoding` headers let clients and servers agree on representation — one URI can serve HTML, JSON, or compressed variants.
- **Caching**: `Cache-Control`, `ETag`, `Last-Modified` enable the entire caching infrastructure — browser caches, CDN caches, proxy caches.

HTTP/2 multiplexed streams over a single TCP connection; HTTP/3 replaced TCP with QUIC (UDP-based, with built-in TLS and better loss recovery) — the transport evolved while the application semantics stayed stable, exactly the layering the Web's design anticipated.

## 16. The Web vs. the Internet vs. the Web platform: a comparison

| Layer | What it is | Key technologies | Analogy |
|-------|-----------|------------------|---------|
| Internet | The physical + logical network | TCP/IP, BGP, DNS, fiber | The roads and addressing system |
| The Web | The hypertext information system on the Internet | URI, HTTP, HTML, browsers | The documents and signage on the roads |
| Web platform | The runtime APIs browsers expose | DOM, fetch, WebSocket, WebAssembly, storage | The vehicles and services available on the roads |

Confusing these layers leads to common errors: "the Internet is down" often means a DNS failure (naming layer) or a CDN outage (content layer), not a physical network failure. "Build a web app" really means "build on the web platform" — which is why the same code runs on phones, desktops, TVs, and increasingly cars and appliances without modification.

## 17. Exercises

1. **URI parsing.** Parse `https://alice:bob@shop.example.co.uk:8443/p/../items?id=42&cur=GBP#reviews` into components. Identify the normalized path, the query parameters, and what the fragment refers to. Why should `alice:bob@` never appear in practice?

2. **Relative resolution.** Given base URI `https://docs.example.com/guide/chapter2.html`, resolve: `./images/fig1.png`, `../assets/style.css`, `//cdn.example.com/lib.js`, `?page=3`, `#section-4`. Explain which are absolute vs relative and which parts are inherited from the base.

3. **HTTP semantics.** For each method (GET, HEAD, POST, PUT, DELETE), state whether it is safe, idempotent, and cacheable by default, and give one appropriate use case. Why is PUT idempotent but POST not?

4. **Hypertext analysis.** Read Vannevar Bush's 1945 essay "As We May Think" (memex) and Ted Nelson's description of Xanadu. Identify which of their ideas the Web implemented, which it ignored, and which it inverted.

5. **Layer attribution.** A user reports "the site won't load." Enumerate the failure points at each layer (DNS, TCP/TLS, HTTP, browser rendering) and describe how you'd isolate which layer failed.

## 18. Further reading

- Berners-Lee, "Information Management: A Proposal," CERN, 1989 — the founding document.
- Berners-Lee, *Weaving the Web* (1999) — memoir of the Web's creation.
- RFC 3986 — URI generic syntax.
- RFC 9110 — HTTP Semantics (current authoritative spec).
- WHATWG URL Standard — the living standard for URL parsing.
- Bush, "As We May Think," *The Atlantic*, 1945 — the memex vision.
- Nelson, *Literary Machines* — the Xanadu manifesto.

## 19. The fragment identifier and client-side navigation

The `#fragment` component of a URI deserves special attention because it operates entirely client-side — it is never sent to the server. Its uses have evolved far beyond the original "scroll to section" purpose:

- **Document navigation**: `#section-id` scrolls to the element with that `id` — the original purpose.
- **History API**: `history.pushState`/`replaceState` manipulate the URL without navigation — the basis of SPA routing. The fragment can encode application state (`#/users/123`) or be avoided entirely with `pushState`.
- **Deep linking**: fragments allow linking to specific states within a page — `#t=30` for video timestamps, `#/settings/profile` for SPA routes.
- **Accessibility**: skip links (`#main-content`) let keyboard users jump past navigation.

The fragment's client-side nature makes it invisible to servers, caches, and analytics — a feature for privacy but a limitation for server-rendered state. Modern SPAs typically use `pushState` for clean URLs and reserve fragments for legacy compatibility or specific use cases.

## 20. The Web's addressing and naming systems

Beyond URIs, the Web relies on several naming and addressing layers:

- **DNS**: translates hostnames (`example.com`) to IP addresses — the Web's directory service. Every HTTP request begins with a DNS lookup (cached, anycast, hierarchical).
- **TLS certificates**: bind hostnames to public keys — the Web's authentication layer. Let's Encrypt (2015) made HTTPS free and automatic, driving HTTPS adoption from ~30% to ~95% of page loads.
- **Cookies**: client-side state storage — the Web's session mechanism. `Set-Cookie` headers create cookies; browsers send them with matching requests. `SameSite` and `Secure` attributes mitigate CSRF and leakage.
- **Web Storage**: `localStorage`/`sessionStorage`/`IndexedDB` — client-side persistence beyond cookies. `localStorage` survives browser restarts; `sessionStorage` is per-tab; `IndexedDB` handles structured data at scale.

These layers stack: DNS resolves the name, TLS authenticates the server, HTTP transfers the resource, cookies/localStorage maintain state, and the browser renders the result. Understanding each layer explains the Web's security model and its failure modes.

## 21. Exercises (continued)

6. **Fragment routing.** Implement a simple SPA router using `hashchange` events and fragment-based routes (`#/home`, `#/about`). Then convert it to use `history.pushState` with `popstate` handling. Compare the UX and SEO implications.

7. **Cookie analysis.** Inspect the cookies set by a website you use regularly. Categorize them: session vs persistent, first-party vs third-party, `Secure`/`HttpOnly`/`SameSite` attributes. Explain what each does and whether it's necessary.

8. **URI normalization.** Given `HTTPS://EXAMPLE.COM:443/a/./b/../c?x=1&x=2#frag`, trace through the WHATWG URL parser step by step: scheme normalization, host lowercasing, port elision, path normalization, query parsing. What does the final URL look like?

9. **Hypertext essay.** Write a 500-word essay arguing whether the Web's simplicity was a feature or a bug. Use specific examples (the fragment limitation, the lack of built-in auth, the statelessness constraint) to support your position.

## 22. The Web's security model: origins and isolation

The Web's most important architectural security decision is the **same-origin policy**: scripts from `https://a.com` cannot read data from `https://b.com`. This isolates sites from each other — a malicious site can't steal your banking session because it can't read cross-origin responses.

Exceptions and extensions:

- **CORS (Cross-Origin Resource Sharing)**: servers opt in to cross-origin reads via `Access-Control-Allow-Origin` headers — enables APIs while keeping the default deny.
- **JSONP** (legacy): script-tag injection bypassed SOP — insecure, deprecated in favor of CORS.
- **PostMessage**: explicit cross-origin messaging between windows/iframes — the safe alternative to shared DOM access.
- **Sandboxed iframes**: `sandbox` attribute restricts iframe capabilities — no scripts, no forms, no same-origin access.
- **COOP/COEP/CORP**: cross-origin isolation headers enable `SharedArrayBuffer` and high-resolution timers — the foundation of Spectre mitigations.

The security model is deliberately conservative: deny by default, explicit opt-in for exceptions. This has held up remarkably well — the Web's security failures are usually implementation bugs (XSS, CSRF) rather than architectural flaws.

## 23. Further reading (continued)

- "Architecting the Web" presentations by Jeni Tennison — web architecture deep dives.
- "HTTP: The Definitive Guide" by David Gourley — classic HTTP reference.
- "URIs, URLs, and URNs" by Kerry Rodden — URI theory.
- web.dev web fundamentals courses — practical web architecture.
- "Resilient Web Design" by Jeremy Keith — building for the web's constraints and progressive enhancement in an imperfect world.
