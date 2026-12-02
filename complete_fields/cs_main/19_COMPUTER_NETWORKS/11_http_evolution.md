---
id: net-011
title: "HTTP: The Hypertext Transfer Protocol — Evolution from 0.9 to HTTP/3"
domain: computer_networks
subdomain: application_layer
abstract: "HTTP's history and technical evolution: HTTP/0.9 and 1.0 simplicity, HTTP/1.1's persistent connections and pipelining problems (RFC 7230 series), HTTP/2's binary multiplexed framing (RFC 7540), HTTP/3 over QUIC (RFC 9114), and the semantic model of methods, headers, status codes, and content negotiation that underlies the web."
keywords: [HTTP, RFC 7230, RFC 7540, RFC 9114, HTTP/2, HTTP/3, methods, status codes, headers, persistent connections, multiplexing]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["RFC 1945, Hypertext Transfer Protocol — HTTP/1.0", "RFC 2616, Hypertext Transfer Protocol — HTTP/1.1 (obsoleted by RFC 7230–7235)", "RFC 7540, Hypertext Transfer Protocol Version 2 (HTTP/2)", "RFC 9110, HTTP Semantics; RFC 9112, HTTP/1.1; RFC 9113, HTTP/2; RFC 9114, HTTP/3", "Fielding et al., 'Hypertext Transfer Protocol — HTTP/1.1', 1999"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/11_http_evolution.md
document_type: document
last_reviewed: 2026-11-25
---

# HTTP: The Protocol of the Web

## 1. Origins and design philosophy

HTTP began at CERN (Tim Berners-Lee, 1989–1991) as a simple protocol for fetching hypertext documents. Its design reflects the web's stateless, document-centric origins: each request is independent, carries everything needed, and returns a self-describing response. HTTP is an *application-layer* protocol — it rides on TCP (or QUIC for HTTP/3) and is itself transport-agnostic in principle (it has run over other carriers).

## 2. The message model

Every HTTP exchange has a **request** and a **response**:

- **Request line**: `METHOD SP request-target SP HTTP-version CRLF`
- **Headers**: `field-name: field-value` lines, terminated by an empty line.
- **Body**: optional entity body (length via `Content-Length` or chunked `Transfer-Encoding`).

Responses: `HTTP-version SP status-code SP reason-phrase`, headers, body.

### 2.1 Methods

Safe/idempotent semantics matter for caching, retries, and prefetching:

| Method | Safe | Idempotent | Purpose |
|---|---|---|---|
| GET | yes | yes | Retrieve representation |
| HEAD | yes | yes | GET without body |
| POST | no | no | Submit data / trigger processing |
| PUT | no | yes | Replace representation at URI |
| DELETE | no | yes | Remove resource |
| PATCH | no | no | Partial update (RFC 5789) |
| OPTIONS | yes | yes | Discover capabilities |
| TRACE/CONNECT | — | — | Diagnostics / tunneling (CONNECT enables HTTPS proxies) |

### 2.2 Status codes

Classes: 1xx informational (100 Continue, 101 Switching Protocols), 2xx success (200 OK, 201 Created, 204 No Content, 206 Partial Content), 3xx redirection (301 Moved Permanently, 302 Found, 304 Not Modified, 307/308 preserving method), 4xx client error (400, 401 Unauthorized, 403 Forbidden, 404, 405, 409 Conflict, 410 Gone, 418, 422, 429 Too Many Requests), 5xx server error (500, 501, 502 Bad Gateway, 503, 504 Gateway Timeout). The semantics live in RFC 9110; implementations vary.

### 2.3 Key headers

`Host` (mandatory in 1.1 — enables virtual hosting), `Content-Type`/`Accept` (media type negotiation), `Content-Length`/`Transfer-Encoding`, `Cache-Control`/`ETag`/`Last-Modified` (caching), `Location` (redirects), `Cookie`/`Set-Cookie` (state), `Authorization`, `User-Agent`, `Referer`, `Accept-Encoding` (gzip/br compression), `Connection`/`Keep-Alive` (1.1 connection management), `Upgrade`/`Sec-WebSocket-*` (protocol switching).

## 3. HTTP/0.9 and HTTP/1.0

HTTP/0.9 (1991): one-line `GET /path`, raw HTML response, no headers, no status codes, no methods other than GET. HTTP/1.0 (RFC 1945, 1996) added: methods (POST, HEAD), headers, status codes, version negotiation, and media types — but each request still required a new TCP connection (the "three-way handshake + TCP teardown per resource" problem). A page with 50 resources meant 50 TCP connections.

## 4. HTTP/1.1 (RFC 7230–7235, 2014; consolidated in RFC 9112)

HTTP/1.1's defining feature: **persistent connections** — keep the TCP connection open for multiple request/response pairs, amortizing handshake cost. Additional features:

- `Host` header requirement (one IP hosts many sites — virtual hosting).
- Chunked transfer encoding for streaming without known length.
- Cache-control directives formalizing intermediary behavior.
- Content negotiation (Accept, Accept-Language, Accept-Encoding).
- Pipelining: send multiple requests without waiting — *defined but broken in practice* (head-of-line blocking at TCP level; intermediaries mishandled it; browsers never shipped it).

Workarounds for 1.1's serialization: browsers opened **6 parallel TCP connections per origin** and techniques like domain sharding (now harmful — each origin pays TLS+connection setup costs).

## 5. HTTP/2 (RFC 7540, 2015; RFC 9113)

HTTP/2 replaced the text protocol with a **binary framing layer** multiplexing streams over one TCP connection:

- **Frames**: HEADERS, DATA, SETTINGS, PING, GOAWAY, PRIORITY, RST_STREAM, PUSH_PROMISE, CONTINUATION, WINDOW_UPDATE.
- **Streams**: independent request/response pairs within the connection, each with flow control; interleaved frames on the wire.
- **HPACK** (RFC 7541): header compression via static/dynamic tables — HTTP headers repeat massively, so HPACK cuts bytes substantially (and is mandatory for h2 security, since compression-based attacks like CRIME apply to header values).
- **Server push**: server sends resources proactively — deployed poorly (browsers deprioritized it; rarely used).

HTTP/2 fixed HTTP/1.1's *head-of-line at the HTTP layer* but not at TCP: a single lost TCP packet still stalls all streams (the motivation for HTTP/3). Prioritization schemes (RFC 9218, extensible priorities) let clients hint which streams matter.

Deployment: mandatory TLS for browsers (h2 requires TLS 1.2+ in practice, ALPN negotiation). Today h2 carries the majority of encrypted web traffic.

## 6. HTTP/3 (RFC 9114, 2022)

HTTP/3 runs HTTP semantics over **QUIC** instead of TCP:

- Eliminates TCP head-of-line blocking — QUIC streams mean a lost packet only stalls its own stream.
- 1-RTT (0-RTT resumption) handshake vs TCP+TLS's 2-RTT.
- Connection migration for mobile networks.
- QPACK header compression (RFC 9204), similar to HPACK but designed for UDP's reordering.
- Same methods, headers, status codes — HTTP semantics (RFC 9110) are transport-independent by design.

QUIC datagrams (RFC 9221) additionally enable unreliable HTTP/3 datagrams for real-time media. HTTP/3 deployment is growing but trails h2; it requires UDP reachability (some networks block/throttle UDP 443).

## 8. HTTP caching model

HTTP's caching semantics are among its most consequential features:

- **Cache-Control directives**: `max-age`, `no-cache` (revalidate), `no-store` (never cache), `private`/`public`, `must-revalidate`, `s-maxage` (shared caches), `stale-while-revalidate`, `stale-if-error`.
- **Validators**: `ETag` (entity tag — content hash) and `Last-Modified` enable conditional requests: `If-None-Match`/`If-Modified-Since` return `304 Not Modified` — cheap revalidation.
- **Vary**: tells caches which request headers affect the response (`Vary: Accept-Encoding`, `Vary: User-Agent`) — prevents serving wrong cached variants.
- **Age**: how long a cached response has been stored.

CDNs exploit this aggressively: edge caches serve static assets with long `max-age` plus fingerprinted filenames (`app.a1b2c3.js`), while HTML gets `no-cache` for freshness. Understanding cache headers is essential for web performance and correctness.

## 9. Content negotiation

HTTP is **stateless** — each request independent; sessions are built via cookies/tokens. It provides no built-in ordering, reliability, or security — those come from TCP/QUIC (reliability) and TLS (security). HTTP does define cacheability semantics: responses are cacheable unless marked otherwise; `Cache-Control`, `ETag`, `Last-Modified`, `Vary`, `Age` govern shared and private caches (browsers, CDNs).

## 10. HTTP semantics vs transport

HTTP's power comes from separating semantics (what the request means) from transport (how bytes move). The same HTTP semantics run over TCP (HTTP/1.1, HTTP/2) or QUIC (HTTP/3) — methods, headers, status codes are transport-independent. This separation is why HTTP/3 could be deployed without changing applications: the semantics stayed constant while the transport improved.

This design principle — separate concerns, allow transport substitution — is a lesson for protocol designers: stable semantics enable transport evolution.

## 11. Related protocols

- **WebSocket** (RFC 6455): HTTP Upgrade to a persistent bidirectional channel — see web treatise.
- **HTTP/2 push**, **Server-Sent Events**: server-initiated delivery over HTTP.
- **gRPC**: HTTP/2-based RPC framework.
- **WebTransport** (W3C): QUIC-based datagram+stream transport for web apps.
- **CONNECT** method: HTTP tunneling for HTTPS proxies and WebSocket over proxies.

## 9. Practical notes

- Always serve HTTPS; h2/h3 require it.
- HTTP/1.1 keep-alive, HTTP/2 multiplexing, and HTTP/3 0-RTT each change connection economics — a "slow" page is often a connection-establishment problem, not bandwidth.
- Debugging: browser devtools (h2/h3 visible), `curl --http2/--http3`, `nghttp`, `qlog` for QUIC.
- Middleboxes still mangle HTTP/1.1 (proxies assume connection-per-request semantics); h2/h3's encryption reduces interference.

## 10. Summary

HTTP evolved from a one-line document fetcher to a sophisticated, transport-independent semantic layer: persistent connections (1.1), binary multiplexing (2), and QUIC-native transport (3). The methods, status codes, and header semantics of RFC 9110 remain the constant; the wire protocol beneath has been rebuilt twice to escape TCP's limitations. Understanding HTTP means understanding that the protocol carries *semantics* — the transport beneath is swappable.

## 11. HTTP semantics: methods, status codes, headers

RFC 9110 (the consolidated HTTP Semantics spec, 2022) defines the vocabulary every version shares:

- **Methods**: GET (safe, idempotent read), HEAD (headers only), POST (process, non-idempotent — form submits, API writes), PUT (idempotent replace), DELETE (idempotent remove), PATCH (partial update, RFC 5789), OPTIONS (capabilities/CORS preflight), TRACE (echo — rarely enabled). Safe methods don't change state; idempotent methods can be retried safely.
- **Status codes**: 1xx informational (100 Continue, 103 Early Hints), 2xx success (200 OK, 201 Created, 204 No Content, 206 Partial Content for ranges), 3xx redirection (301 permanent, 302 temporary, 304 Not Modified, 307/308 preserve method), 4xx client errors (400, 401 auth required, 403 forbidden, 404, 405, 409 conflict, 410 gone, 418 I'm a teapot — RFC 2324 easter egg, 429 too many requests, 451 unavailable for legal reasons), 5xx server errors (500, 502 bad gateway, 503 unavailable + Retry-After, 504 gateway timeout).
- **Headers**: representation headers (Content-Type, Content-Length, Content-Encoding, ETag, Last-Modified), request context (Host — mandatory in HTTP/1.1, User-Agent, Accept, Cookie), caching (Cache-Control, Age, Vary), negotiation (Accept-Language, Accept-Encoding), and conditional requests (If-None-Match, If-Modified-Since → 304).

Conditional requests and ETags are the caching workhorses: a client sends If-None-Match with a stored ETag; the server returns 304 (no body) if unchanged — saving bandwidth. This is the mechanism behind efficient revalidation.

## 12. Content negotiation and representation

HTTP separates *resource* from *representation*: the same URI can return HTML, JSON, or an image depending on headers. `Accept` (media types), `Accept-Language`, `Accept-Encoding` (gzip/br/zstd) let clients express preferences; the server picks via content negotiation (server-driven via headers, or agent-driven via 300 Multiple Choices / 406). `Vary` tells caches which request headers affect the response — a Vary: Accept-Encoding cache stores separate compressed/uncompressed copies.

`Content-Type` identifies the representation (text/html, application/json, image/webp); `Content-Encoding` identifies applied transforms (gzip, br, zstd — applied to the representation, not the resource). `Content-Range`/`Accept-Ranges` enable resumable downloads (206 Partial Content) — critical for large files.

## 13. Cookies, sessions, and HTTP's statelessness

HTTP is deliberately stateless — each request is independent. Sessions are layered on via **cookies** (RFC 6265): the server sets `Set-Cookie: name=value; Secure; HttpOnly; SameSite=Lax; Max-Age=...`; the browser echoes it on subsequent requests to the domain/path scope. Cookies enable login sessions, shopping carts, personalization — but carry security weight:

- **Secure**: HTTPS only; **HttpOnly**: invisible to JavaScript (XSS protection); **SameSite**: CSRF mitigation (Lax/Strict); **__Host-/__Secure- prefixes**: stricter scoping rules.
- **Session fixation/hijacking**: session IDs in cookies must be rotated on login and transmitted only over TLS.
- **Third-party cookies**: cross-site tracking — increasingly blocked by browsers (Safari ITP, Firefox ETP, Chrome's Privacy Sandbox).

Alternative state mechanisms: URL tokens (signed JWTs in Authorization headers — stateless APIs), server-side session stores keyed by opaque IDs, and Web Storage (localStorage/sessionStorage — not sent to server, XSS-exposed). Modern SPAs typically use Bearer tokens rather than cookies for API auth — avoiding CSRF entirely but requiring CORS and XSS defenses.

## 14. HTTP/1.1 mechanics in detail

**Connection lifecycle.** After the TCP handshake, the client sends a request; the server responds; the connection stays open (`Keep-Alive: timeout=5` by default semantics) for reuse. The client signals no-more-requests with `Connection: close` or the server does. Idle connections are the norm — browsers hold ~6 per origin.

**Chunked transfer encoding.** When the response length isn't known upfront (streaming, SSE), HTTP/1.1 uses `Transfer-Encoding: chunked`: body divided into `<hex-length>\r\n<data>\r\n` segments, terminated by `0\r\n\r\n`. This replaced HTTP/1.0's "close connection to signal end" hack.

**Pipelining.** The client may send request N+1 before response N completes — the server must respond in order. This is legal but was never deployed: a single lost packet or slow response stalls all subsequent requests (head-of-line), intermediaries mishandled it, and buggy implementations poisoned connection reuse. Browsers instead open parallel connections — the workaround that motivated HTTP/2.

**Range requests.** `Range: bytes=0-1023` + `Accept-Ranges: bytes` yields `206 Partial Content` with `Content-Range` — the basis for resumable downloads, media seeking, and CDN cache-fill optimization. Multiple ranges can be requested but servers often ignore them.

## 15. HTTP/2 wire format

HTTP/2 replaces the text header block with a binary framing layer. Every frame on the wire:

```
+-----------------------------------------------+
| Length (24) | Type (8) | Flags (8) | Stream ID (31) |
+-----------------------------------------------+
|                   Frame Payload               |
+-----------------------------------------------+
```

- **Stream ID**: 31-bit identifier; stream 0 is connection-level (SETTINGS, PING, GOAWAY), odd IDs client-initiated, even server-initiated (push).
- **Frame types**: DATA (application bytes, subject to flow control), HEADERS (HPACK-compressed header block, possibly with CONTINUATION frames if it exceeds one frame), PRIORITY/RST_STREAM (deprecated by RFC 9218's priority header), SETTINGS (connection parameters — initial window, max frame size, push enable), PING (keepalive/liveness), GOAWAY (graceful shutdown — last processed stream ID), WINDOW_UPDATE (flow control), PUSH_PROMISE.

**HPACK compression.** HTTP headers repeat heavily (`:method: GET`, `user-agent: ...` on every request). HPACK (RFC 7541) encodes headers as indexes into a static table (61 common entries), a dynamic table (recently seen headers per connection), and literal-with-incremental-indexing — cutting header bytes by ~80–90% on typical traffic. The dynamic table is per-connection state both endpoints maintain identically.

**Flow control.** Two windows per stream plus one per connection limit buffered-but-unread data — preventing a fast sender overwhelming a slow receiver's memory. WINDOW_UPDATE frames replenish credit.

**Priorities.** RFC 7540's tree-based PRIORITY frames were poorly implemented; RFC 9218 replaced them with a client-sent `Priority` *header* (urgency 0–7, incremental boolean) — simpler and actually deployed.

## 16. HTTP/3 and QPACK

HTTP/3 (RFC 9114) maps HTTP semantics onto QUIC streams:

- **Control stream** (unidirectional): carries SETTINGS, GOAWAY.
- **QPACK encoder/decoder streams** (unidirectional, paired): maintain the dynamic table — because QUIC packets can arrive out of order, QPACK uses explicit encoder instructions rather than relying on in-order delivery like HPACK does.
- **Request streams** (bidirectional, client-initiated): HEADERS + DATA + trailers.
- **Server push**: deprecated in HTTP/3 (browsers had already abandoned it).
- **Datagrams** (RFC 9297): unreliable, unordered delivery for latency-critical data — WebTransport builds on this.

Because QUIC already provides stream multiplexing, reliability, and encryption, HTTP/3 needs no separate framing layer for those concerns — the mapping is nearly one-to-one. The performance wins compound: 0-RTT/1-RTT handshake, per-stream loss isolation, connection migration, and no TCP head-of-line blocking anywhere in the stack.

## 17. A version-by-version comparison

| Feature | HTTP/0.9 | HTTP/1.0 | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---|---|---|---|---|---|
| Methods | GET only | GET/POST/HEAD | Full set + PATCH/OPTIONS | Same semantics | Same semantics |
| Headers | None | Yes | Yes + Host required | HPACK binary | QPACK binary |
| Connection reuse | No | No | Persistent + pipelining (unused) | Multiplexed streams | Multiplexed QUIC streams |
| Transport | TCP | TCP | TCP | TCP (TLS required) | QUIC (UDP) |
| Head-of-line blocking | N/A | Per-connection | Per-connection | At TCP layer | Eliminated |
| Handshake cost | 1 TCP | 1 TCP | 1 TCP (+TLS) | +TLS | Integrated TLS 1.3 |
| Push | No | No | No | PUSH_PROMISE (rarely used) | Removed |
| Typical deployment | Historical | Historical | Still common | Majority of encrypted web | Growing |

The pattern: semantics (RFC 9110) stayed constant while the wire format and transport were rebuilt twice — each rebuild targeting a specific bottleneck (connection setup → serialization → TCP head-of-line).

## 18. Conditional requests: a worked example

A client caches `style.css` with `ETag: "a1b2c3"`. On revisit:

1. Client sends `GET /style.css` with `If-None-Match: "a1b2c3"`.
2. Server hashes current content → same ETag → responds `304 Not Modified` with no body.
3. Client uses cached copy. Cost: one round trip, ~300 bytes — versus re-downloading 50 KB.

If content changed, server returns `200 OK` with new ETag. `If-Modified-Since` works similarly with timestamps but is less precise (1-second granularity, clock dependence). Conditional requests are why `Cache-Control: no-cache` does *not* mean "don't cache" — it means "cache but revalidate every time" — a frequent source of confusion.

## 19. Exercises

1. **Connection counting.** A page references 40 resources on one origin. Under HTTP/1.1 with 6 parallel connections, how many sequential "waves" of requests are needed if each resource takes equal time? How does HTTP/2 change this?

2. **HPACK sizing.** Estimate the header-block size for a typical request under HTTP/1.1 text vs HTTP/2 HPACK. Why does header compression matter more under encryption?

3. **Status-code selection.** Design responses for: a created resource (201), an unchanged cached resource (304), a rate-limited client (429 + Retry-After), a moved API endpoint (308 vs 301 — why does method preservation matter?).

4. **Pipelining autopsy.** Explain precisely why HTTP/1.1 pipelining failed despite being specified — identify the three independent failure modes.

5. **HTTP/3 mapping.** Which HTTP/2 frames have no HTTP/3 equivalent, and why? (Hint: think about what QUIC already provides.)

## 20. Further reading

- RFC 9110 (HTTP Semantics), RFC 9112 (HTTP/1.1), RFC 9113 (HTTP/2), RFC 9114 (HTTP/3) — the current consolidated specifications.
- RFC 7541 (HPACK), RFC 9204 (QPACK), RFC 9218 (extensible priorities), RFC 9297 (HTTP Datagrams).
- Fielding et al., "Hypertext Transfer Protocol — HTTP/1.1," RFC 2616 — the original REST-enabling spec.
- Grigorik, *High Performance Browser Networking* — the standard practical reference for how browsers actually use HTTP.

## 21. WebSockets, SSE, and beyond-HTTP protocols

HTTP's request/response model doesn't fit all real-time needs; several protocols extend it:

- **WebSocket (RFC 6455)**: begins as HTTP with `Upgrade: websocket` + `Sec-WebSocket-Key`; the server responds 101 and the connection becomes a persistent bidirectional channel with its own framing (opcode-based text/binary messages, ping/pong control frames, masking for client→server). Runs over TCP (or TLS). The standard for chat, gaming, live dashboards — though QUIC-native alternatives are emerging.
- **Server-Sent Events (SSE)**: one-directional server→client push over ordinary HTTP — the server holds the response open and streams `data:` events. Simple (works with fetch/EventSource), auto-reconnects, but HTTP/1.1 connection limits apply; HTTP/2 multiplexing removes that constraint.
- **WebTransport (W3C/IETF)**: QUIC-based datagram+stream transport for browsers — supports unreliable datagrams (ideal for game state) and reliable streams, with built-in congestion control and connection migration. The successor to WebSocket for latency-critical web apps.
- **gRPC**: HTTP/2-based RPC — binary protobuf serialization, bidirectional streaming, code generation for many languages. Dominant for service-to-service communication.
- **CONNECT and tunneling**: HTTP CONNECT establishes a TCP tunnel through a proxy — the mechanism behind HTTPS proxying and some VPN-over-HTTP designs.

## 22. HTTP performance rules of thumb

The accumulated wisdom for fast HTTP:

- **Minimize round trips**: every new connection costs TCP+TLS handshakes; reuse connections (keep-alive, multiplexing) and eliminate redirects (each 301/302 costs a full RTT chain).
- **Reduce bytes**: compress (gzip/br/zstd via `Accept-Encoding`), minify, use modern formats (WebP/AVIF for images, woff2 for fonts), fingerprint assets for immutable caching.
- **Prioritize critical resources**: preload hints (`<link rel=preload>`), fetchpriority attribute, Early Hints (103) let servers start pushing resources before the HTML finishes.
- **Avoid head-of-line**: HTTP/2+ multiplexing eliminates HTTP-layer HOL; HTTP/3 eliminates transport-layer HOL — but only if deployed end-to-end.
- **Cache aggressively**: static assets with `Cache-Control: public, max-age=31536000, immutable` + fingerprinted names; HTML with `no-cache` for freshness.
- **Monitor real metrics**: Core Web Vitals (LCP, INP, CLS) measure user experience — lab metrics (Lighthouse) miss field conditions; RUM (Real User Monitoring) is ground truth.

The protocol gives you the tools; performance is the discipline of using them correctly.
