---
id: web-012
title: "REST APIs: Design Principles, Constraints, and Best Practices"
domain: internet_and_web
subdomain: api_design
abstract: "REST as an architectural style: the six constraints (client-server, stateless, cacheable, layered, uniform interface, code-on-demand), resource modeling, HTTP methods and status codes, HATEOAS, and REST's evolution into practical API design."
keywords: [REST, RESTful API, HTTP methods, stateless, cacheable, uniform interface, HATEOAS, API design]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Fielding, 'Architectural Styles and the Design of Network-based Software Architectures', PhD dissertation, 2000", "RFC 9110 HTTP Semantics", "Richardson Maturity Model", "Microsoft REST API Guidelines"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/12_rest_api.md
document_type: document
last_reviewed: 2026-11-25
---

# REST APIs: Design Principles and Practice

## 1. What REST is

REST (Representational State Transfer) is an **architectural style** for distributed systems, defined by Roy Fielding in his 2000 PhD dissertation. It describes how to design networked applications using HTTP — not a protocol or standard, but a set of constraints that produce scalable, maintainable APIs.

The name is often misused: "REST API" usually means "HTTP API following REST principles" — a pragmatic subset, not Fielding's full vision.

## 2. The six constraints

Fielding's REST has six constraints — an API must satisfy all to be truly RESTful:

### 2.1 Client-server

Separation of concerns: client handles user interface, server handles data storage/logic. Enables independent evolution.

### 2.2 Stateless

Each request contains all information needed — no server-side session state. The server doesn't remember previous requests. Benefits: scalability (any server can handle any request), reliability (no session state to lose).

In practice: authentication tokens (JWT, API keys) carry state — the server validates them without storing session data.

### 2.3 Cacheable

Responses must define themselves as cacheable or not — via `Cache-Control`, `ETag`, `Last-Modified` headers. Enables intermediary caching (CDN, browser) reducing load and latency.

### 2.4 Layered system

Clients can't tell whether they're talking to the origin server or intermediaries (load balancers, caches, proxies). Intermediaries can be added without client changes — enables scaling and security layers.

### 2.5 Uniform interface

The core REST constraint — four sub-constraints:

- **Resource identification**: every resource has a URI — `/users/123`, `/orders/456`.
- **Manipulation through representations**: clients manipulate resources via representations (JSON, XML) — the server returns the resource's state.
- **Self-descriptive messages**: each message includes enough info to process it — media types, HTTP methods.
- **HATEOAS (Hypermedia as the Engine of Application State)**: responses include links to related resources/actions — clients navigate the API dynamically.

HATEOAS is the least-implemented constraint — most "REST" APIs omit hypermedia links, making them "HTTP APIs" rather than fully RESTful.

### 2.6 Code on demand (optional)

Servers can extend client functionality by transferring executable code (JavaScript applets historically; WebAssembly now). This constraint is optional and rarely used.

## 3. Resource modeling

REST APIs are organized around **resources** — nouns representing entities:

```
GET    /users           # list users
GET    /users/123       # get user 123
POST   /users           # create user
PUT    /users/123       # replace user 123
PATCH  /users/123       # partial update user 123
DELETE /users/123       # delete user 123

GET    /users/123/orders    # user's orders (nested resource)
GET    /orders?status=paid  # filtered collection
```

Best practices:

- **Nouns, not verbs**: `/users/123/orders` not `/getUserOrders`.
- **Plural nouns**: `/users` not `/user`.
- **HTTP methods for actions**: GET (read), POST (create), PUT (replace), PATCH (partial update), DELETE (delete).
- **Status codes**: 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Unprocessable Entity, 429 Too Many Requests, 500 Internal Server Error.
- **Versioning**: `/v1/users` or `Accept: application/vnd.api+json;version=1` — URI versioning is most common.

## 4. Richardson Maturity Model

Leonard Richardson's model ranks REST adherence:

- **Level 0**: single endpoint, HTTP POST for everything (RPC-style).
- **Level 1**: resources (URIs) but single method (POST only).
- **Level 2**: resources + HTTP methods + status codes — most "REST APIs" are here.
- **Level 3**: Level 2 + HATEOAS — fully RESTful.

Most production APIs are Level 2 — practical REST without hypermedia. Level 3 is rare because clients typically hardcode endpoints rather than discovering them dynamically.

## 5. REST best practices

### 5.1 Design

- Consistent naming conventions.
- Pagination for collections (`?page=2&limit=20` or cursor-based `?cursor=abc`).
- Filtering, sorting, searching via query parameters.
- Nested resources for relationships — but avoid deep nesting (>2 levels).
- Error responses with consistent format: `{ "error": { "code": "...", "message": "..." } }`.

### 5.2 Security

- HTTPS only — TLS encryption.
- Authentication: API keys, OAuth 2.0, JWT tokens.
- Authorization: check permissions per resource/action.
- Rate limiting: prevent abuse.
- Input validation: sanitize all input.
- CORS: configure allowed origins.

### 5.3 Performance

- Caching: `Cache-Control`, `ETag`, `Last-Modified` — let clients/intermediaries cache.
- Compression: gzip/brotli for JSON responses.
- Pagination: don't return unbounded collections.
- Field selection: `?fields=id,name` — return only needed fields (sparse fieldsets).
- Batch operations: `/users/batch` for multiple operations in one request.

## 6. REST vs alternatives

- **GraphQL**: client specifies exactly what data it needs — single endpoint, flexible queries. Better for complex data graphs; worse for caching and simplicity.
- **gRPC**: binary protocol over HTTP/2 — high performance, type-safe, but not human-readable.
- **WebSockets**: persistent bidirectional connection — real-time, not request/response.
- **RPC-style APIs**: `/api/getUser`, `/api/createOrder` — procedural, not resource-oriented.

REST remains the most common API style for public APIs — simple, HTTP-native, cacheable, and universally supported.

## 7. Common REST anti-patterns

- Using POST for everything (not leveraging HTTP semantics).
- Returning 200 for errors (should use 4xx/5xx).
- No pagination (returning entire collections).
- Inconsistent naming (`/users` vs `/user`, `/getUsers` vs `/users`).
- Exposing internal implementation details (database IDs, internal fields).
- No versioning (breaking changes without migration path).

## 8. Fielding's Six Constraints in Depth

Fielding's dissertation defines REST not as "HTTP + JSON" but as an *architectural style* — a set of constraints that, applied together, yield the properties REST is known for. Each constraint exists to solve a specific distributed-systems problem.

### 8.1 Client-Server

Separation of concerns: the client handles user interface and user state; the server handles data storage and business logic. This decoupling lets each side evolve independently — the client can change its UI without server changes, and the server can scale horizontally without client coordination. It is the foundational constraint all others build on.

### 8.2 Stateless

Each request from client to server must contain all information needed to understand and process it. The server holds **no client session state** between requests — session state lives entirely on the client (cookies, tokens, URLs). This is what enables horizontal scaling: any server instance can handle any request because no instance holds state another needs. The cost: every request carries context (auth tokens, pagination cursors), and "stateful" conveniences like server-side shopping carts require explicit token-passing instead.

### 8.3 Cacheable

Responses must be explicitly labeled as cacheable or non-cacheable via HTTP headers (`Cache-Control`, `ETag`, `Last-Modified`, `Expires`). Caching is essential for scalability: shared caches (CDNs) and private caches (browser) reduce origin load. The constraint requires the *ability* to cache, not that every response must be — `private` and `no-store` are valid labels. This is the constraint most "REST APIs" violate by accident: returning dynamic data without cache headers forces clients to re-fetch everything.

### 8.4 Uniform Interface

The most important and most violated constraint. It has four sub-constraints:

- **Resource identification**: resources are identified by URIs — `/users/42` identifies user 42, not an action.
- **Manipulation through representations**: clients interact with resources via representations (JSON/XML); the server returns representations, clients send representations — never raw database rows.
- **Self-descriptive messages**: each message includes enough information to describe how to process it — media types (`Content-Type`), HTTP methods, status codes.
- **Hypermedia as the engine of application state (HATEOAS)**: responses include links to related resources and available actions, so clients navigate the API dynamically rather than hardcoding endpoints.

Most production APIs implement the first three but skip HATEOAS — the "Richardson Level 2" reality discussed below.

### 8.5 Layered System

Clients cannot tell whether they connect directly to the origin server or to an intermediary (load balancer, CDN, cache). This enables proxies, gateways, and firewalls to be inserted transparently — the same architecture that lets CDNs sit in front of APIs without client changes. The constraint requires intermediaries be optional and invisible to the client.

### 8.6 Code-On-Demand (optional)

Servers can temporarily extend client functionality by transferring executable code (JavaScript applets historically; WebAssembly today). Fielding marked this optional because it reduces visibility and is rarely used in APIs — but it is the constraint that makes REST "RESTful" in the browser context.

## 9. Richardson Maturity Model: How RESTful Is Your API?

Leonard Richardson's maturity model (2008) measures how well an API leverages HTTP semantics — a practical alternative to Fielding's binary "RESTful or not."

### Level 0: The RPC tunnel

Single endpoint (`POST /api`), all operations via method names in the body (`{"method": "getUser", "id": 42}`). HTTP is just a transport — no resource modeling, no status codes, everything returns 200. This is "HTTP as a tunnel," not REST.

### Level 1: Resources

URIs identify resources (`/users/42`), but operations still use POST for everything and responses use a single status code. Improvement: resources exist, but HTTP verbs are unused.

### Level 2: HTTP verbs and status codes

Proper use of `GET`/`POST`/`PUT`/`DELETE` and `200`/`201`/`404`/`500`. This is where most production APIs live — correct HTTP semantics, but no hypermedia. Richardson calls this "HTTP done right" but not full REST.

### Level 3: Hypermedia controls

Responses include links to related resources and actions (`_links` in HAL, `Link` headers, or embedded action descriptors). Clients discover the API dynamically — add a new endpoint and clients find it via links, no code change needed. This is the level Fielding considers true REST, and almost no production API reaches it because the tooling/client complexity is high.

The pragmatic consensus: Level 2 is the sweet spot — correct HTTP semantics without hypermedia overhead. Level 3 is architecturally pure but practically rare.

## 10. HTTP Semantics: Methods, Status Codes, and Headers in Depth

### 10.1 Methods and idempotency

- **GET**: retrieve a representation. Safe (no side effects) and idempotent. Cacheable by default.
- **POST**: create a resource or trigger a non-idempotent operation. Not safe, not idempotent, not cacheable.
- **PUT**: replace a resource at a known URI. Idempotent (PUT /users/42 twice = same result), safe to retry.
- **PATCH**: partial update. Idempotent *if* the patch format is (JSON Merge Patch is; JSON Patch is). Not universally safe to retry without care.
- **DELETE**: remove a resource. Idempotent (DELETE twice = 404 second time, but the resource is gone either way).

Idempotency matters for retries: clients must know whether retrying a failed request is safe. `Idempotency-Key` headers (Stripe's pattern) make POST idempotent for payment operations — the server stores the key and returns the cached response on retry.

### 10.2 Status codes taxonomy

- **2xx Success**: `200 OK` (general), `201 Created` (POST created resource — include `Location` header), `202 Accepted` (async processing started), `204 No Content` (successful but no body — DELETE, PUT).
- **3xx Redirection**: `301 Moved Permanently` (cacheable, method may change to GET), `302 Found` (temporary, method preserved), `304 Not Modified` (conditional GET hit — use `ETag`/`If-None-Match`).
- **4xx Client errors**: `400 Bad Request` (malformed), `401 Unauthorized` (missing/invalid auth — note: technically "unauthenticated"), `403 Forbidden` (authenticated but not allowed), `404 Not Found` (resource doesn't exist — or exists but you can't see it, for security), `409 Conflict` (state conflict — e.g., duplicate email), `422 Unprocessable Entity` (semantically invalid), `429 Too Many Requests` (rate limited — include `Retry-After`).
- **5xx Server errors**: `500 Internal Server Error` (generic), `502 Bad Gateway` (upstream failed), `503 Service Unavailable` (overloaded — include `Retry-After`), `504 Gateway Timeout`.

### 10.3 Content negotiation and media types

`Accept` (client preferences), `Content-Type` (actual body type), `Accept-Encoding` (compression), `Accept-Language` (localization). A well-behaved API supports JSON (`application/json`) as primary, XML as legacy, and uses `406 Not Acceptable` when no supported type matches.

## 11. Caching, Pagination, and Filtering

### 11.1 HTTP caching

- **`Cache-Control`**: `max-age=3600` (fresh for 1h), `no-cache` (revalidate every time), `no-store` (never cache — sensitive data), `private`/`public`/`s-maxage` (CDN-specific).
- **`ETag` + `If-None-Match`**: server returns a validator (hash of representation); client sends it back; if unchanged, server returns `304 Not Modified` — saves bandwidth.
- **`Last-Modified` + `If-Modified-Since`**: older alternative to ETag.

For dynamic APIs, short `max-age` or `no-cache` with ETags is typical — cache at the CDN for static assets, revalidate for dynamic data.

### 11.2 Pagination patterns

- **Offset/limit**: `?page=2&size=20` → `LIMIT 20 OFFSET 20`. Simple but unstable under concurrent writes (items shift between pages) and slow on large offsets (database scans).
- **Cursor/keyset**: `?after=eyJpZCI6NDJ9` — opaque cursor encoding last-seen ID. Stable under writes, fast (uses index), but can't jump to arbitrary page.
- **Cursor + total**: return `next_cursor` + `total_count` for UI that needs page numbers.

### 11.3 Filtering, sorting, sparse fieldsets

- **Filtering**: `?status=active&role=admin` — map to query params, not POST bodies.
- **Sorting**: `?sort=-created_at,name` — `-` prefix for descending.
- **Sparse fieldsets**: `?fields=id,name,email` — return only requested fields, reduces payload (like GraphQL's field selection but simpler).
- **Embedding**: `?include=posts.comments` — return related resources inline, avoiding N+1 client requests.

## 12. Error Handling and API Versioning

### 12.1 Error response format

Consistent error format is critical for client handling. Common patterns:

```json
{
  "error": {
    "code": "USER_NOT_FOUND",
    "message": "User with id 42 does not exist",
    "details": [{"field": "id", "issue": "not found"}],
    "request_id": "req_abc123"
  }
}
```

- `code`: machine-readable error identifier (client switches on this).
- `message`: human-readable (not for parsing).
- `details`: field-level validation errors (like JSON:API's `errors` array).
- `request_id`: correlates client error with server logs.

Always return errors as JSON with proper status codes — never HTML error pages or 200-with-error-body.

### 12.2 Versioning strategies

- **URI versioning**: `/v1/users` — explicit, cacheable, easy to route; most common.
- **Header versioning**: `Accept: application/vnd.myapi.v1+json` — clean URIs, but harder to test/cache.
- **Query param**: `?version=1` — simple, but pollutes URIs.
- **No versioning**: add fields (backward compatible), deprecate old fields with `Sunset`/`Deprecation` headers — the "continuous evolution" approach; works if you never break clients.

The best practice: version only when breaking changes are unavoidable; prefer additive changes (new fields, new endpoints) over modifying existing ones. When versioning, support old versions for a deprecation window (6–12 months) with clear sunset dates.

## 13. Worked Example: Designing a REST API for a Blog

**Resources**: `User`, `Post`, `Comment`, `Tag`.

```
GET    /users/{id}              → user profile
GET    /users/{id}/posts        → user's posts (paginated)
POST   /users                   → create user (201 + Location: /users/42)
PATCH  /users/{id}              → update user fields
DELETE /users/{id}              → delete user (204)

GET    /posts?status=published&tag=rust&sort=-created_at
GET    /posts/{id}              → post + author + comments (embedded)
POST   /posts                   → create post
PUT    /posts/{id}              → replace post
DELETE /posts/{id}              → delete post
POST   /posts/{id}/comments     → add comment (sub-resource creation)

GET    /tags/{name}/posts       → posts by tag
```

**Key decisions**:
- Posts are top-level resources; comments are sub-resources of posts (`/posts/{id}/comments`) — not `/comments?post_id=X` (which would be a filtered collection).
- `GET /posts` supports filtering/sorting/pagination via query params.
- `POST /posts/{id}/comments` creates a comment under a post — the URI reflects the containment.
- `DELETE` returns `204 No Content` (no body needed).
- Errors use the consistent format above; `POST /posts` with invalid data returns `422` with field-level details.

This design follows Level 2 maturity: correct HTTP semantics, resource modeling, no hypermedia — the pragmatic REST sweet spot.

## 14. Exercises and Further Reading

**Exercises.** (a) Classify each operation as safe/idempotent/cacheable: `GET /users`, `POST /users`, `PUT /users/42`, `PATCH /users/42`, `DELETE /users/42`, `POST /users/42/follow`. (b) Design a REST API for a todo app with subtasks, due dates, and sharing — include all endpoints and one example error response. (c) Explain why offset pagination fails under concurrent writes and how cursor pagination solves it. (d) A client sends `Accept: application/xml` but the API only supports JSON — what status code and body should be returned? (e) Compare URI versioning vs header versioning for a public API with 3rd-party consumers.

**Further Reading.** Fielding's dissertation (2000) is the canonical REST definition; *RESTful Web APIs* (Richardson & Ruby) covers practical design; the Richardson Maturity Model paper explains the levels; RFC 9110 (HTTP Semantics) defines method/status/header semantics; Microsoft REST API Guidelines and Google API Design Guide are production-tested style guides.

## 15. REST in Practice: OpenAPI and Tooling

Modern REST APIs are almost always described by an **OpenAPI specification** (formerly Swagger) — a machine-readable YAML/JSON document defining paths, methods, parameters, request/response schemas, and authentication. OpenAPI enables:

- **Code generation**: server stubs and client SDKs generated from the spec.
- **Documentation**: interactive docs (Swagger UI, Redoc) generated automatically.
- **Validation**: request/response validation against the spec.
- **Contract testing**: verify implementations match the spec.

The spec-first workflow — write OpenAPI, generate code, implement — enforces consistency and makes API changes reviewable. Alternatives like RAML and API Blueprint exist but OpenAPI is the de facto standard. For internal APIs, "design-first" (OpenAPI before code) catches design flaws early; for public APIs, it is effectively mandatory.

The deeper lesson is that REST's constraints are not bureaucracy — each one exists because violating it breaks a specific property: statelessness breaks horizontal scaling, cacheability breaks CDN efficiency, and uniform interface breaks client evolvability. "RESTful" done well is invisible infrastructure; done poorly, it is technical debt that compounds with every client. The API is a product; its design decisions have the same longevity as the code that implements it. When REST's constraints are respected, the result is an API that scales, caches, and evolves gracefully — when ignored, it is technical debt that compounds with every client and every consumer it serves today.

## 16. Summary

REST is an architectural style for building scalable, maintainable APIs using HTTP semantics — resources identified by URIs, manipulated via representations, with stateless requests and cacheable responses. Most production APIs implement a pragmatic subset (Richardson Level 2) rather than Fielding's full vision with HATEOAS. Understanding REST means understanding HTTP's design philosophy applied to API architecture — and knowing when alternatives (GraphQL, gRPC) better fit specific needs.
