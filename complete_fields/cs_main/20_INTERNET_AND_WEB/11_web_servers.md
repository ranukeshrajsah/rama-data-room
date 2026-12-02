---
id: web-011
title: "Web Servers and Application Servers: From Static Files to Dynamic Apps"
domain: internet_and_web
subdomain: infrastructure
abstract: "Server-side web architecture: web servers (nginx, Apache, Caddy) serving static content and reverse-proxying, application servers (Node.js, Tomcat, Gunicorn), the request lifecycle, load balancing, and modern deployment patterns (containers, serverless)."
keywords: [web server, nginx, Apache, application server, reverse proxy, load balancer, Node.js, Tomcat, Gunicorn, deployment]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["nginx documentation", "Apache HTTP Server documentation", "Node.js documentation", "RFC 2616/7230 HTTP", "Kubernetes documentation"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/11_web_servers.md
document_type: document
last_reviewed: 2026-11-25
---

# Web Servers and Application Servers

## 1. The server-side landscape

A web application has two halves: the client (browser) and the server. The server receives HTTP requests, processes them (business logic, database queries), and returns responses. This involves multiple layers:

- **Web server**: handles HTTP protocol — static files, SSL termination, reverse proxying.
- **Application server**: runs application code — business logic, frameworks.
- **Database**: persistent data storage.
- **Cache**: Redis, Memcached — fast in-memory data.

## 2. Web servers

Web servers specialize in HTTP protocol handling and static content:

### 2.1 nginx

The dominant modern web server/reverse proxy:

- Event-driven, asynchronous architecture — handles thousands of concurrent connections efficiently.
- Static file serving, reverse proxy, load balancing, SSL termination.
- Module ecosystem: ngx_http_* modules for various features.
- Used as: standalone web server, reverse proxy before app servers, CDN edge server.

Key config: `server` blocks (virtual hosts), `location` blocks (URL routing), `upstream` blocks (load balancing), `proxy_pass` (reverse proxy).

### 2.2 Apache HTTP Server

The original web server (1995):

- Process/thread-based (mpm_prefork, mpm_event) — historically less efficient than nginx but more flexible.
- .htaccess per-directory config — convenient but slower.
- Module system: mod_php (PHP in-process), mod_proxy, mod_ssl, etc.
- Still widely deployed, especially for PHP applications (WordPress, Drupal).

### 2.3 Caddy

Modern web server with automatic HTTPS:

- Automatic TLS certificate provisioning (Let's Encrypt) — zero-config HTTPS.
- Simple config syntax (Caddyfile).
- HTTP/2, HTTP/3 support.
- Growing adoption for simplicity.

## 3. Application servers

Application servers run application code — frameworks and runtimes:

### 3.1 Node.js

JavaScript runtime for server-side:

- Event-driven, non-blocking I/O — excellent for I/O-bound workloads (APIs, real-time).
- npm ecosystem — largest package registry.
- Frameworks: Express, Fastify, NestJS, Koa.
- Single-threaded event loop — CPU-bound tasks need worker threads or clustering.

### 3.2 Java/JVM servers

- **Tomcat**: servlet container — runs Java servlets/JSP.
- **Jetty**: lightweight servlet container.
- **Undertow**: WildFly's web server.
- Frameworks: Spring Boot, Jakarta EE — enterprise Java.

### 3.3 Python servers

- **Gunicorn**: WSGI server — pre-fork workers, production-ready.
- **uWSGI**: WSGI server with more features.
- **uvicorn**: ASGI server — async Python (FastAPI, Starlette).
- Frameworks: Django, Flask, FastAPI.

### 3.4 Ruby/PHP/Go servers

- **Puma/Unicorn**: Ruby Rack servers (Rails).
- **php-fpm**: PHP FastCGI process manager.
- **Go net/http**: Go's built-in HTTP server — production-ready without external server.

## 4. The request lifecycle

A typical web request flow:

1. **Client**: browser sends HTTP request.
2. **Load balancer/CDN**: routes to a server (may terminate TLS, cache static content).
3. **Web server**: nginx/Apache receives request — serves static files or proxies to app server.
4. **App server**: application code runs — business logic, database queries, template rendering.
5. **Database/cache**: data retrieval.
6. **Response**: HTML/JSON/etc. returned up the chain.
7. **Client**: browser renders/displays.

## 5. Load balancing

Multiple app servers behind a load balancer distribute traffic:

- **Algorithms**: round-robin, least-connections, IP hash, weighted.
- **Health checks**: remove unhealthy servers from rotation.
- **Session affinity**: sticky sessions (route same client to same server) — needed for in-memory sessions; avoided by externalizing sessions (Redis).
- **TLS termination**: load balancer handles SSL, backend uses HTTP — or end-to-end TLS.

## 6. Deployment patterns

### 6.1 Traditional

- Bare metal or VMs running web + app servers.
- Manual deployment or basic CI/CD.

### 6.2 Containers

- **Docker**: package app + dependencies into containers.
- **Kubernetes**: orchestrate containers — scaling, self-healing, service discovery.
- Benefits: consistency, portability, scalability.

### 6.3 Serverless

- **AWS Lambda, Azure Functions, Google Cloud Functions**: run code without managing servers.
- Pay per invocation — cost-effective for variable workloads.
- Cold starts — latency penalty for infrequent invocations.
- Frameworks: Serverless Framework, SST, AWS SAM.

### 6.4 PaaS

- **Heroku, Render, Railway, Fly.io**: managed platforms — deploy code, platform handles infrastructure.
- Balance between control and convenience.

## 7. Performance considerations

- **Caching**: Redis/Memcached for session/data caching; CDN for static assets.
- **Database optimization**: indexing, query optimization, connection pooling.
- **Horizontal scaling**: more servers vs bigger servers — usually horizontal.
- **Async processing**: background jobs (Sidekiq, Celery, Bull) for slow operations.
- **Monitoring**: APM tools (New Relic, Datadog, Sentry) for performance visibility.

## 8. Security

- **TLS**: always HTTPS — certificates via Let's Encrypt or commercial CA.
- **Input validation**: sanitize user input — prevent injection attacks.
- **Authentication**: secure session management, OAuth/JWT.
- **Rate limiting**: prevent abuse.
- **Security headers**: CSP, HSTS, X-Frame-Options.
- **Dependency scanning**: npm audit, Snyk — vulnerable packages.

## 9. The modern stack

Typical modern web app:

- **Frontend**: React/Vue/Svelte SPA or static site.
- **CDN**: Cloudflare, Fastly — edge caching, DDoS protection.
- **API**: Node.js/Go/Python backend — REST/GraphQL.
- **Database**: PostgreSQL, MySQL, MongoDB.
- **Cache**: Redis.
- **Queue**: Redis/RabbitMQ/Kafka for async jobs.
- **Infrastructure**: Kubernetes, Docker, cloud provider.

## 10. HTTP Versions and What Servers Actually Implement

A web server's job starts with speaking HTTP correctly — and the protocol has evolved through three generations that change connection handling fundamentally.

### 10.1 HTTP/1.1: the request/response baseline

HTTP/1.1 (RFC 9112) uses one request per connection at a time, with `Keep-Alive` allowing sequential reuse. Its famous limitation is **head-of-line blocking**: a slow response stalls all subsequent requests on the same connection, which is why browsers open ~6 parallel connections per origin. Features like `Transfer-Encoding: chunked` (streaming), `Content-Length` (framing), `Range` requests (resumable downloads), and `Expect: 100-continue` (large upload handshakes) all come from this era.

### 10.2 HTTP/2: multiplexing

HTTP/2 (RFC 9113) replaces the text protocol with a binary framing layer: a single TCP connection carries many concurrent **streams**, each an independent request/response. Multiplexing eliminates head-of-line blocking at the HTTP layer — but TCP head-of-line blocking remains: packet loss stalls all streams. HTTP/2 adds header compression (HPACK), server push (largely abandoned in practice), and stream prioritization. Adoption required TLS (browsers refused cleartext h2), which accelerated HTTPS ubiquity.

### 10.3 HTTP/3: QUIC and UDP

HTTP/3 (RFC 9114) runs over QUIC (RFC 9000), which itself runs over UDP. QUIC provides independent streams *inside* the transport, so packet loss blocks only the affected stream — finally solving transport-level head-of-line blocking. It also integrates TLS 1.3 (0-RTT resumption), connection migration (survives Wi-Fi→cellular IP changes), and faster handshake. Web servers implement HTTP/3 via QUIC libraries (quiche, ngtcp2, MsQuic); support is now baseline-available in all major browsers.

### 10.4 Server-side implications

The protocol version a server supports determines its connection model: HTTP/1.1 needs many connections and threads/epoll; HTTP/2 needs stream state management; HTTP/3 needs UDP socket handling and QUIC state machines. nginx supports h2 and h3 (via the `http3` directive); Caddy supports both automatically; Apache added h2 in 2.4.17 and h3 experimentally. A production server today terminates TLS, speaks h2/h3 to clients, and may speak h1 to legacy backends — protocol translation is a core reverse-proxy function.

## 11. Worker Models: How Servers Handle Concurrency

### 11.1 Process-based (prefork)

Apache's traditional `mpm_prefork` spawns multiple child processes, each handling one connection at a time. Simple and robust — a crash kills one process — but memory-heavy: each process has its own address space, limiting scale to dozens/hundreds of processes. PHP's shared-nothing model made prefork natural.

### 11.2 Thread-based

`mpm_worker`/`mpm_event` use multiple processes each containing a thread pool — cheaper per connection than processes, still bounded. The `event` MPM is Apache's most scalable: a listener thread distributes connections to worker threads, and keep-alive connections in "waiting" state consume almost no thread time.

### 11.3 Event-driven (single/few processes)

nginx pioneered the **epoll/kqueue event loop** model: a small number of worker processes (ideally one per CPU core), each an event loop handling thousands of connections with non-blocking I/O. A connection costs only a file descriptor and a small state struct — not a thread. This is why nginx excels at serving static files and proxying: its entire architecture is built around "accept connection → read request → write response → keep state minimal."

### 11.4 Async runtimes (application servers)

Node.js uses libuv's event loop; Go uses goroutines multiplexed onto OS threads by the runtime; Python's asyncio uses an event loop over non-blocking sockets; modern Java servers (Netty, Undertow) use NIO. The common insight: **I/O-bound workloads want async/concurrency-light models; CPU-bound workloads want multiple processes/threads** — which is why production stacks separate "web server that handles 10k connections" from "app server that does expensive work."

## 12. The Reverse Proxy Pattern in Depth

### 12.1 What a reverse proxy does

A reverse proxy sits in front of backend servers and terminates client connections. Its functions:

- **TLS termination**: holds certificates, decrypts HTTPS, forwards HTTP internally — centralizes certificate management and enables HTTP/2 to clients while backends speak HTTP/1.1.
- **Load balancing**: distributes requests across backend instances.
- **Static file serving**: serves cached/static content directly, offloading app servers.
- **Caching**: caches GET responses (with `proxy_cache` in nginx, respecting `Cache-Control`).
- **Security**: rate limiting, IP filtering, request size limits, hiding internal topology.
- **Protocol adaptation**: h2/h3 to clients, h1/uDS to backends; WebSocket upgrade passthrough.

### 12.2 nginx as the canonical reverse proxy

nginx's configuration model is declarative: `server` blocks define virtual hosts, `location` blocks define path-based routing, `upstream` blocks define backend pools. A typical production config:

```nginx
upstream app_backend {
    least_conn;
    server 10.0.0.1:8080;
    server 10.0.0.2:8080;
    server 10.0.0.3:8080 backup;
}
server {
    listen 443 ssl http2;
    location /static/ { alias /var/www/static/; expires 30d; }
    location /api/ {
        proxy_pass http://app_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_read_timeout 60s;
    }
}
```

### 12.3 Path routing and header forwarding

Reverse proxies must correctly forward `Host`, `X-Forwarded-For`/`X-Real-IP`, `X-Forwarded-Proto`, and `X-Forwarded-Host` so backends know the original client. Misconfigured forwarding breaks auth cookies, generates wrong absolute URLs, and corrupts rate-limit IPs — a common production bug. nginx's `$proxy_add_x_forwarded_for` appends rather than overwrites, preserving the chain.

## 13. Load Balancing Algorithms

### 13.1 Static algorithms

- **Round robin**: distribute sequentially — simple, fair if requests are uniform, bad if request costs vary.
- **Weighted round robin**: assign weights by capacity — handles heterogeneous backends.
- **IP hash / source hash**: route by client IP — gives session affinity without cookies, but uneven distribution behind NAT.

### 13.2 Dynamic algorithms

- **Least connections**: route to the backend with fewest active connections — better when request costs vary; nginx's `least_conn` is popular.
- **Least response time**: route to the backend with lowest observed latency — accounts for both load and speed; used by cloud LBs (AWS ALB target-group algorithms include `least_outstanding_requests`).
- **Random with two choices**: pick two random backends, route to the less loaded — achieves near-least-connections with O(1) overhead; used by some modern LBs.

### 13.3 Health checking

Load balancers must know which backends are alive. **Active health checks** send periodic probe requests (`GET /health`) and mark backends down on failure — standard in AWS ALB/NLB, nginx `health_check` (commercial), Kubernetes liveness/readiness probes. **Passive checks** track connection errors/timeouts and eject bad backends automatically. Kubernetes' readiness probe is the modern standard: a pod only receives traffic when `/health` returns 200, enabling zero-downtime deploys.

## 14. Connection Handling and Keep-Alive

### 14.1 Keep-Alive and connection reuse

HTTP/1.1 defaults to `Connection: keep-alive`: the TCP connection stays open for multiple sequential requests, amortizing TCP+TLS handshake cost. `Keep-Alive: timeout=N` header tells the server how long to hold idle connections; servers also enforce max-requests-per-connection to bound state. HTTP/2 and HTTP/3 make this moot — one connection carries all requests.

### 14.2 Connection limits and queueing

Every server has `worker_connections` (nginx), `MaxRequestWorkers` (Apache), or equivalent limits. When connections exceed capacity, new ones queue or are refused — the classic "503 Service Unavailable" or connection timeout. Tuning these limits against expected concurrency is a core capacity-planning task; the relationship is `max_concurrent_requests ≈ worker_connections / requests_per_connection`.

### 14.3 Slow clients and timeouts

A slow client (slowloris attack or just bad network) can hold a connection and a thread. Defenses: `client_body_timeout`, `client_header_timeout`, `send_timeout`, and request rate limits — all configurable in nginx/Apache. HTTP servers must bound time spent waiting for request headers/body or they become trivially DoS-able.

## 15. Deployment Patterns

### 15.1 Traditional

Single server running web server + app server + database. Simple, but no redundancy — the "pet server" model.

### 15.2 Separated tiers

Web server (nginx) → app server(s) (Node/Java/Python) → database(s). The standard three-tier model: web tier handles HTTP/static, app tier runs business logic, data tier persists. Enables independent scaling — scale app tier horizontally behind a load balancer without touching the web tier.

### 15.3 Containerized

Docker containers package app server + dependencies; Kubernetes orchestrates replicas, load balancing (via Service/Ingress), health checking (readiness/liveness probes), and rolling deploys. The container is the deployment unit; the pod is the scheduling unit; the service provides stable DNS/LB.

### 15.4 Serverless

AWS Lambda, Cloudflare Workers, Vercel Functions: run code per-request without managing servers. Cold starts (first invocation latency) are the trade-off; mitigated by provisioned concurrency and lightweight runtimes. Best for spiky, event-driven workloads; less suited for sustained high-throughput or long-running connections (though Lambda supports WebSockets via API Gateway now).

## 16. Worked Example: Capacity Planning a Web Server

Given: 10,000 requests/second, average response size 50 KB, 70% static files (served by nginx), 30% dynamic (proxied to Node backend). Average response time 50 ms.

1. **Static throughput**: 7,000 req/s × 50 KB = 350 MB/s outbound — within a single 10 Gbps NIC (1.25 GB/s) but tight; two NICs or a CDN recommended.
2. **Dynamic load**: 3,000 req/s × 50 ms = 150 concurrent backend requests — need ≥150 Node workers (or async handles thousands on one process since Node is async; a single Node process handles thousands of concurrent connections if CPU allows).
3. **Connection model**: HTTP/2 → ~1 connection per client; 10k clients ≈ 10k connections; nginx handles this trivially (event loop, no per-connection thread).
4. **Health checks**: 1 active check/sec per backend is negligible; 3 backends × 1 req/s = 3 req/s overhead.

The exercise shows the web server's role is mostly I/O and connection management — the app server's role is CPU/business logic. Separating them lets each scale independently.

## 17. Exercises and Further Reading

**Exercises.** (a) Compare the connection-handling cost of `mpm_prefork` (100 processes × 1 connection each) vs nginx event loop (4 workers × 25,000 connections each) — memory and context-switch implications. (b) Given three backends with response times 10 ms, 20 ms, 40 ms and equal request rates, compute the load distribution under round-robin vs least-response-time. (c) Explain why HTTP/3 over QUIC eliminates head-of-line blocking where HTTP/2 over TCP cannot. (d) Design a health-check strategy for a 3-node Kubernetes deployment with zero-downtime rolling updates. (e) A reverse proxy must forward client IP correctly; describe the header chain and a common misconfiguration.

**Further Reading.** *High Performance Browser Networking* (Grigorik) covers HTTP protocol details; nginx's official docs are the authoritative reference for configuration; the Kubernetes docs cover readiness/liveness probes; AWS ALB/NLB documentation covers managed load balancing; RFC 9110–9114 define HTTP semantics and versions.

## 18. Choosing a Web Server

| Server | Model | Strengths | Typical role |
|---|---|---|---|
| nginx | Event-driven, C | Static files, reverse proxy, high concurrency | Front-tier LB/proxy |
| Apache httpd | Prefork/thread/event MPMs, C | .htaccess flexibility, module ecosystem | Traditional hosting, shared |
| Caddy | Event-driven, Go | Automatic HTTPS, simple config | Modern small/medium deployments |
| HAProxy | Event-driven, C | TCP/HTTP LB, extreme scale | Dedicated load balancer |
| Traefik/Envoy | Cloud-native proxies | Kubernetes-native, dynamic config | Service mesh / ingress |
| IIS | Windows, thread pool | .NET integration, Windows shops | Microsoft enterprise |

The choice is rarely about raw speed — all event-driven servers handle tens of thousands of connections — but about **operational fit**: config syntax preference, ecosystem (modules vs plugins), TLS automation, and whether you need a pure LB (HAProxy/Envoy) vs a web server that also serves files (nginx/Caddy).

## 19. Common Production Pitfalls

- **Buffering everything**: a proxy that buffers full responses destroys streaming/SSE/WebSocket latency — `proxy_buffering off` or equivalent is required for real-time endpoints.
- **Missing `X-Forwarded-*` headers**: backends see the proxy IP, breaking rate limits, geo-IP, and audit logs.
- **Timeout mismatch**: proxy `proxy_read_timeout` shorter than app timeout causes 504s under load; they must be aligned.
- **No health checks**: a crashed backend keeps receiving traffic until the LB's passive detection kicks in — active probes are essential.
- **Single points of failure**: one nginx, one LB, one database — production needs redundancy at every tier.
- **TLS at the wrong layer**: terminating TLS at the LB but not between LB and backend exposes internal traffic; mTLS or re-encryption is needed for sensitive hops.

These pitfalls share a theme: the boundary between "web server" and "app server" is where most production bugs live — misconfigured timeouts, missing headers, and buffering assumptions cause subtle failures that only appear under load. The web server is not just a file server; it is the front door that must be configured with the same care as the application it protects — and its operational characteristics (connection model, timeout defaults, header forwarding) determine whether the whole system scales or falls over. Mastering these details is what separates a demo that works from a service that survives production traffic — and the same principles apply whether you choose nginx, Caddy, a managed load balancer, or serverless.

## 11. Summary

Web servers handle HTTP protocol and static content; application servers run business logic; together they form the server-side of web applications. The architecture has evolved from monolithic servers to distributed, containerized, serverless systems — but the fundamental request/response model remains. Understanding this stack explains how web applications are built, deployed, and scaled.
