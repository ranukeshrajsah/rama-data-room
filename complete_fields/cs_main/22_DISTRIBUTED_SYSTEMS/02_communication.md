---
id: ds-02-communication
title: "Communication in Distributed Systems"
domain: distributed-systems
subdomain: communication
description: "How nodes in a distributed system communicate: message passing fundamentals, remote procedure calls (RPC), serialization, synchronous vs asynchronous communication, connection management, timeouts and retries, idempotency, backpressure, and the evolution from raw sockets to modern RPC frameworks (gRPC, Thrift, REST)."
abstract: "This treatise examines the communication substrate of distributed systems. It covers message passing basics (unicast, multicast, broadcast), serialization formats (binary vs text, schema evolution), synchronous vs asynchronous communication patterns, RPC mechanics (stubs, marshaling, network transparency), connection management (keep-alive, pooling, TLS), failure handling (timeouts, retries, circuit breakers), backpressure and flow control, and modern frameworks (gRPC with HTTP/2, Thrift, REST/JSON, message queues). It discusses the trade-offs between simplicity and performance, and provides practical guidance for building reliable communication layers."
keywords: [RPC, message passing, serialization, gRPC, Thrift, communication, timeouts, retries, backpressure]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Tanenbaum & Van Steen — Distributed Systems, Ch. 4"
  - "gRPC documentation; Apache Thrift documentation"
  - "Fielding — 'Architectural Styles and the Design of Network-based Software Architectures', 2000"
evidence_class: widely_accepted_practice
related: [ds-01-foundations, ds-03-message-queues, ds-13-observability]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/02_communication.md
document_type: document
last_reviewed: 2026-11-25
---

# Communication in Distributed Systems





## 1. Message Passing Fundamentals

Nodes communicate by sending messages over networks. Messages have:
- **Source and destination**: addresses (IP:port, service name).
- **Payload**: serialized data.
- **Metadata**: message ID, timestamp, correlation ID, headers.

### 1.1 Communication Patterns

- **Unicast**: one-to-one (most common).
- **Multicast**: one-to-many (group membership).
- **Broadcast**: one-to-all (rare in WAN; common in LAN).
- **Anycast**: one-to-nearest (used in DNS, CDNs).
- **Geocast**: one-to-geographic-region.

### 1.2 Synchronous vs Asynchronous

**Synchronous (blocking)**: sender waits for response before continuing. Simple semantics but vulnerable to latency and failure.

**Asynchronous (non-blocking)**: sender sends and continues; response arrives later via callback/future/polling. Better for latency hiding and decoupling.

Modern systems often use **half-synchronous**: async I/O with futures/promises (Node.js, asyncio), or reactive streams (RxJava, Project Reactor).

## 2. Serialization

Converting objects to bytes for transmission. Critical for performance and compatibility.

### 2.1 Formats

- **Binary**: protobuf, Thrift, Avro, MessagePack, CBOR. Compact, fast, schema-aware.
- **Text**: JSON, XML, YAML. Human-readable, verbose, slower.
- **Hybrid**: Protocol Buffers with JSON mapping, Smile (binary JSON).

### 2.2 Schema Evolution

Schemas change over time; serialization must handle:
- **Adding fields**: new readers ignore unknown fields; old readers use defaults.
- **Removing fields**: reserve field numbers; don't reuse.
- **Renaming fields**: wire format uses field numbers, not names (protobuf).
- **Changing types**: avoid; use new field numbers.

Protobuf/Thrift/Avro handle this via field IDs and schema registries; JSON requires conventions (ignore unknown, versioned APIs).

### 2.3 Performance

Binary serialization is 5–10× faster and smaller than JSON. For high-throughput systems, binary is mandatory. For public APIs, JSON is common for readability.

## 3. Remote Procedure Calls (RPC)

RPC makes remote calls look like local function calls. Mechanics:

1. **Interface definition**: service methods with typed parameters/returns (protobuf, Thrift, IDL).
2. **Code generation**: client stub (sends request) and server stub (dispatches to implementation).
3. **Marshaling**: serialize arguments to bytes.
4. **Transport**: send over network (TCP, HTTP/2, UDP).
5. **Unmarshaling**: deserialize on server.
6. **Execution**: invoke method.
7. **Response**: serialize return value, send back.
8. **Return**: deserialize on client.

### 3.1 RPC Semantics

- **At-most-once**: request sent once; no retry; may be lost.
- **At-least-once**: retry until ack; may be delivered multiple times.
- **Exactly-once**: effectively impossible; achieved via idempotency + deduplication.

### 3.2 Modern RPC Frameworks

**gRPC** (Google):
- HTTP/2 transport: multiplexing, streaming, flow control.
- Protocol Buffers: binary, schema evolution.
- Four call types: unary, server-streaming, client-streaming, bidirectional.
- Used by: Kubernetes, etcd, many microservices.

**Apache Thrift** (Facebook):
- Multiple transports (TCP, HTTP, in-memory).
- Multiple protocols (binary, compact, JSON).
- Language support: C++, Java, Python, Go, etc.

**REST/JSON**:
- HTTP verbs: GET, POST, PUT, DELETE.
- Stateless; cacheable; human-readable.
- Slower than binary RPC; good for public APIs, browser clients.

**GraphQL**:
- Client specifies needed fields; single endpoint.
- Good for frontend flexibility; can be inefficient for backend-to-backend.

## 4. Connection Management

### 4.1 Connection Establishment

- **TCP handshake**: 1-RTT (or 0-RTT with TCP Fast Open).
- **TLS handshake**: 1-2 RTTs; session resumption reduces to 0-RTT.
- **HTTP/2**: multiplexes multiple streams over one connection.

### 4.2 Connection Pooling

Creating connections is expensive (TCP + TLS handshake). Pools reuse connections:
- **Client-side**: HTTP client pools, gRPC channels.
- **Server-side**: accept queues, worker pools.
- **Database**: PgBouncer, HikariCP.

### 4.3 Keep-Alive

HTTP keep-alive reuses connections for multiple requests. gRPC HTTP/2 streams multiplex over one connection. Timeouts prevent stale connections.

## 5. Failure Handling

### 5.1 Timeouts

Every remote call needs a timeout. Without timeout, a hung server blocks the client forever. Timeout values: connect timeout (TCP/TLS), request timeout (total), idle timeout (keep-alive).

### 5.2 Retries

Retry transient failures (network errors, 5xx, timeouts). Must be **idempotent** or use idempotency keys. Exponential backoff with jitter prevents thundering herd.

```python
# Retry with exponential backoff
def call_with_retry(fn, max_retries=3):
    for i in range(max_retries):
        try:
            return fn()
        except TransientError:
            sleep(2**i + random())  # exponential backoff + jitter
    raise
```

### 5.3 Circuit Breakers

Prevent cascading failures: if a service fails repeatedly, circuit opens and calls fail fast without attempting. After timeout, circuit half-opens to test recovery. Libraries: Resilience4j, Polly, Hystrix (deprecated).

### 5.4 Bulkheads

Isolate resources: separate thread pools, connection pools, or bulkheads per dependency. Prevents one slow dependency from exhausting all resources.

## 6. Backpressure and Flow Control

When producer outpaces consumer, system must apply backpressure:

- **TCP flow control**: receiver window limits sender.
- **HTTP/2 flow control**: per-stream and connection-level windows.
- **Application-level**: bounded queues, rate limiting, shedding load.

Reactive streams (RxJava, Project Reactor, Akka Streams) implement backpressure via `request(n)` signals.

## 7. Message Queues and Brokers

For decoupled, asynchronous communication, message queues/brokers sit between producers and consumers:

- **Kafka**: distributed log; high throughput; pub/sub + queuing; replay.
- **RabbitMQ**: AMQP; flexible routing; queues, exchanges, bindings.
- **SQS/SNS (AWS)**: managed; simple API; at-least-once.
- **NATS**: lightweight; pub/sub + request/reply.
- **Pulsar**: multi-tenant; tiered storage; geo-replication.

See treatise 03 for detailed message queue coverage.

## 8. Service Discovery and Load Balancing

Distributed systems need to find service instances:

- **DNS**: simple; slow updates; used by Kubernetes ExternalName, Consul DNS.
- **Service registry**: etcd, Consul, ZooKeeper store service→instance mappings.
- **Client-side load balancing**: client picks instance from registry (Ribbon, gRPC load balancing).
- **Server-side load balancing**: proxy/LB picks instance (Envoy, HAProxy, cloud LB).

## 9. Practical Considerations

- **Latency budget**: end-to-end latency = sum of network hops + processing. Minimize hops; colocate services.
- **Payload size**: large payloads need compression, chunking, or object storage references.
- **Versioning**: APIs evolve; support multiple versions; deprecate gracefully.
- **Observability**: distributed tracing (OpenTelemetry), metrics, logging—essential for debugging.
- **Security**: mTLS for service-to-service; auth tokens; network policies.

## 10. Summary

Communication is the lifeblood of distributed systems. Message passing provides the primitives; RPC provides the abstraction; serialization determines efficiency; failure handling determines reliability. Modern frameworks (gRPC, Thrift) provide efficient binary RPC; message queues provide decoupling; service meshes provide observability and security. The key principles: assume failure, design for retries and timeouts, use idempotency, apply backpressure, and instrument everything.

## 11. The RPC Call Lifecycle in Detail

A synchronous RPC hides substantial machinery behind a function call. Making that machinery explicit is essential for debugging and for choosing correct timeouts.

### 11.1 Anatomy of a Call

Given a call `result = client.GetUser(id)`, the full path is:

1. **Stub serialization**: the client stub marshals `id` into a request buffer using the configured codec (protobuf binary, Thrift compact, JSON).
2. **Header construction**: the transport adds metadata—method path, message length, content type, and any application headers (auth tokens, trace context).
3. **Transport write**: bytes go into the kernel send buffer, then onto the wire. For HTTP/2, the stream is assigned a stream ID and flow-control window is checked.
4. **Network transit**: routing, queuing, serialization/deserialization at each hop. This is where most latency accumulates and where most loss occurs.
5. **Server accept**: the listener accepts the connection (or reuses an existing pooled connection), the HTTP/2/gRPC server demultiplexes the stream to the registered handler.
6. **Server unmarshaling**: the request buffer is decoded into a typed message; the handler is invoked.
7. **Handler execution**: application logic runs—database queries, downstream calls, computation. This time counts against the caller's timeout.
8. **Response marshaling**: return value encoded; status and trailers appended.
9. **Response transit**: back through the network to the client.
10. **Client unmarshal + return**: stub decodes the response and returns to application code—or throws if the status is non-OK.

Every one of these steps can fail or stall. The client's timeout budget must cover the *entire* path, and any timeout shorter than the slowest legitimate step causes spurious failures.

### 11.2 Streaming RPCs

Unary calls (request → response) dominate, but gRPC supports four patterns:

- **Unary**: one request, one response.
- **Server streaming**: one request, a stream of responses. Used for change feeds, large result sets, progress reports.
- **Client streaming**: stream of requests, one response. Used for uploads, batched ingestion.
- **Bidirectional**: both sides stream concurrently. Used for chat, collaborative editing, live pipelines.

HTTP/2 multiplexing makes streaming cheap at the transport level—many streams share one TCP connection—but each stream still consumes flow-control window and server goroutine/handler resources.

## 12. Serialization Deep Dive

### 12.1 The Wire Format Matters

Serialization cost is often 20–50% of RPC latency for small messages. Key metrics:

- **Encoding speed**: CPU time to serialize.
- **Decoding speed**: CPU time to deserialize.
- **Size**: bytes on the wire; affects network time and bandwidth.
- **Allocations**: heap churn from temporary buffers; matters for GC-heavy languages (JVM, Go).
- **Schema coupling**: how tightly producer and consumer must agree on structure.

| Format | Encoding | Decoding | Size | Schema evolution | Notes |
|---|---|---|---|---|---|
| protobuf | fast | fast | smallest | good (field numbers) | needs `.proto` IDL; no self-describing |
| Thrift compact | fast | fast | small | good | similar to protobuf; multiple protocols |
| Avro | fast | fast | small | good (schema registry) | embeds schema ID; good for Kafka |
| MessagePack | medium | medium | medium | weak | binary JSON-like; no schema |
| JSON | slow | slow | largest | weak | universal; human-readable; debugging |
| CBOR | medium | medium | medium | weak | binary JSON; IETF standard |

For internal service-to-service traffic, protobuf or Avro is the default choice. JSON remains appropriate for public APIs, browser clients, and any interface where human readability or language neutrality outweighs the performance cost.

### 12.2 Schema Evolution Rules

The golden rules, stated precisely:

1. **Never reuse a field number.** Protobuf/Thrift identify fields by number on the wire; reusing a number for a different meaning silently corrupts data across version skew.
2. **Never change a field's wire type.** `int32` and `int64` have different encodings; changing type breaks old readers.
3. **Add new fields with new numbers.** Old readers skip unknown fields; new readers use defaults for missing fields.
4. **Deleting a field**: mark it reserved (protobuf `reserved 5, 8;`) so future fields never reuse the number.
5. **Renaming is free** on the wire (names aren't transmitted) but still requires updating all code.

Avro handles evolution differently: it stores the writer's schema ID and can resolve against reader schemas via a registry; compatibility modes (backward, forward, full) are enforced at registration time.

### 12.3 Zero-Copy and Direct Buffers

High-performance systems avoid the serialize-then-copy pattern. gRPC and Netty use **direct buffers** (off-heap memory) so the kernel can DMA data directly into the receive buffer without a user-space copy. Protobuf can serialize into a preallocated `CodedOutputStream` wrapping a direct buffer, eliminating intermediate copies. For very large payloads, the pattern shifts to **zero-copy references**: send a small message containing an object-store URL rather than the bytes themselves.

## 13. Timeouts, Retrals, and Idempotency

### 13.1 The Timeout Hierarchy

Production RPC stacks layer multiple timeouts, each guarding a different failure:

- **Connect timeout**: how long to wait for TCP/TLS handshake. Typically 1–5s. A slow connect usually means the target is unreachable or overloaded.
- **Request timeout**: total time for the call including server processing. This is the user-visible deadline. Must exceed the server's own processing budget.
- **Idle timeout**: how long a pooled connection can sit unused before being closed. Prevents stale connections to load balancers that silently dropped them.
- **Server-side timeout**: the server should enforce its own deadline slightly *shorter* than the client's, so the server aborts work rather than completing after the client has given up (which wastes resources and confuses retries).

A common bug: setting only a client timeout without a server timeout. The server keeps working on requests nobody will read, consuming CPU and database connections.

### 13.2 Retry Safety

Retries are safe only if the operation is **idempotent**: executing it twice produces the same result as once. Categories:

- **Naturally idempotent**: `GET`, `PUT`, `DELETE` (in REST semantics), reads of any kind.
- **Idempotent by key**: `POST /payments` with an `Idempotency-Key` header—the server stores the first response keyed by that ID and replays it on retries. Stripe popularized this pattern.
- **Not idempotent**: `POST /orders` without a key, increment operations, any "create" that generates a new ID.

For non-idempotent operations, the correct pattern is to make them idempotent: assign a client-generated UUID as the idempotency key, have the server deduplicate on it, and return the stored response on replay. This converts at-least-once transport into exactly-once *effect*.

### 13.3 Exponential Backoff with Jitter

The canonical retry formula: delay $= \min(cap, base \times 2^{attempt}) + \text{jitter}$, where jitter is uniform in $[0, delay)$. The jitter is essential: without it, all clients that failed simultaneously retry simultaneously, recreating the thundering herd. AWS's "full jitter" strategy ($delay = \text{random}(0, \min(cap, base \times 2^{attempt}))$) spreads retries uniformly and is the recommended default. Equal jitter and decorrelated jitter variants trade off aggressiveness for spread.

### 13.4 Circuit Breakers and Bulkheads

A circuit breaker wraps calls to a dependency with three states:

- **Closed**: calls pass through; failures are counted.
- **Open**: after $N$ failures in a window, calls fail immediately without attempting; a cooldown timer runs.
- **Half-open**: after cooldown, allow a probe call; success closes the circuit, failure reopens it.

Bulkheads complement breakers by *preventing* resource exhaustion rather than detecting it: give each dependency its own thread pool, connection pool, or semaphore. If the payments service hangs, only the payments bulkhead saturates; the rest of the system keeps working.

## 14. Choosing a Communication Pattern

| Requirement | Best fit | Why |
|---|---|---|
| Synchronous query/response, low latency | Unary gRPC | minimal overhead, typed contracts |
| Public API, browser clients | REST/JSON | universality, debuggability |
| Large or variable payloads | HTTP with object-store refs | avoids bloating messages |
| Fire-and-forget, buffering spikes | Message queue | decouples producer from consumer |
| Event fan-out to many consumers | Pub/sub (Kafka, NATS) | one publish, many subscribers |
| Long-running workflow | Saga/orchestrator | durable execution, compensation |
| Streaming telemetry | gRPC bidi or dedicated protocol | low overhead, backpressure |

## 15. Exercises

1. **Timeout budget.** A call chain goes client → gateway → service A → service B → database. Database p99 is 50ms, service B adds 20ms, service A adds 10ms, gateway adds 5ms. What client timeout should you set? What server-side timeouts? Justify each.

2. **Idempotency design.** Design an idempotent `POST /orders` endpoint: specify the request schema (idempotency key, payload), the server-side dedup table schema, the replay behavior, and the TTL policy for stored responses.

3. **Backoff calculation.** With base 100ms, cap 30s, full jitter, compute the expected delay at attempts 1, 2, 3, 5, 8. How does the distribution change with equal jitter?

4. **Serialization migration.** Your service currently sends JSON and you want to switch to protobuf. Describe the deployment sequence that avoids downtime: how do producers and consumers handle mixed formats during rollout? What does the schema registry provide?

5. **Flow control.** A producer publishes to Kafka at 100K msg/s but a consumer processes 20K msg/s. Describe what happens: where does backpressure manifest, what metrics indicate it, and what are three remediation strategies?

## 16. Further Reading

- Kleppmann, *Designing Data-Intensive Applications*, Ch. 2 — encoding and evolution.
- gRPC documentation and the HTTP/2 RFC 7540 — transport mechanics.
- Richardson, *Microservices Patterns*, Ch. 3 — remote procedure invocation patterns.
- Fielding, "Architectural Styles and the Design of Network-based Software Architectures" (2000) — REST.
- Netflix Hystrix/Resilience4j documentation — circuit breaker and bulkhead patterns.

## 17. Worked Example: Debugging a Slow RPC Chain

Suppose a user reports that checkout takes 8 seconds. The call chain: browser → API gateway → order service → payment service → payment provider. Tracing (OpenTelemetry) shows:

- Gateway → order service: 50ms
- Order service → payment service: 6.8s (p99)
- Payment service → provider: 1.2s
- Provider processing: ~800ms typical

The payment service is the bottleneck. Deeper inspection shows it's making synchronous calls to the provider with a 10s timeout, no retries, and no circuit breaker. When the provider has a bad minute, all payment calls hang for the full timeout.

**Fixes applied**:
1. Reduce payment service timeout to 3s (provider p99 is 1.5s; 3s gives headroom).
2. Add circuit breaker: after 5 failures in 30s, open circuit for 30s; calls fail fast with 503.
3. Add retry with exponential backoff for transient provider errors (429, 503, timeouts).
4. Make payment calls idempotent: pass `Idempotency-Key` to provider; dedupe on retry.
5. Add bulkhead: separate thread pool for payment calls so payment slowness doesn't starve other order service work.

Result: checkout p99 drops to 2.1s; provider outages cause fast failures instead of cascading hangs.

## 18. Communication Anti-Patterns

- **Chatty protocols**: many small RPCs per operation; each adds RTT. Fix: batch, co-locate, or use streaming.
- **Synchronous chains**: A calls B calls C calls D; latency accumulates; one failure cascades. Fix: async where possible, timeouts at each hop.
- **Unbounded retries**: retry forever; amplifies load during outages. Fix: max retries, circuit breaker, backoff.
- **Missing idempotency**: retry non-idempotent operations; duplicates corrupt state. Fix: idempotency keys.
- **No timeout**: calls hang forever; threads pile up. Fix: always set timeouts.
- **Oversized payloads**: MB-sized messages through RPC; serialization overhead, memory pressure. Fix: chunk, compress, or use object storage references.
- **Tight coupling**: synchronous dependency on every call; one service down takes all down. Fix: async, caching, circuit breakers, graceful degradation.
