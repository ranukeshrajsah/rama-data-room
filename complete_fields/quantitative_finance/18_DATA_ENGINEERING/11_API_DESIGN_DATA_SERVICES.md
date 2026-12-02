---
title: "11 — API Design for Data Services"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/11_API_DESIGN_DATA_SERVICES.md
document_type: document
last_reviewed: 2024-01-15
---
# 11 — API Design for Data Services

## 11.1 API design principles for data services

Data services expose data to applications, analysts, and other services. API design must balance: performance (low latency, high throughput), usability (intuitive, well-documented), flexibility (handle diverse query patterns), and governance (access control, rate limiting, audit logging).

## 11.2 REST APIs

REST (Representational State Transfer) is the most common API style:

- **Resources:** nouns (datasets, tables, records) identified by URIs.
- **HTTP methods:** GET (read), POST (create), PUT (update), DELETE (remove).
- **Stateless:** each request is independent — no server-side session.
- **JSON:** standard data format for request/response.

**Example: market data API**
```http
GET /api/v1/instruments
GET /api/v1/instruments/AAPL
GET /api/v1/prices/AAPL?start=2024-01-01&end=2024-01-31&interval=1d
GET /api/v1/trades?symbol=AAPL&date=2024-01-15&limit=1000
```

**Response:**
```json
{
  "symbol": "AAPL",
  "interval": "1d",
  "data": [
    {"date": "2024-01-01", "open": 185.0, "high": 187.5, "low": 184.0, "close": 186.5, "volume": 50000000},
    ...
  ]
}
```

### 11.2.1 REST best practices

- **Pagination:** `?limit=1000&offset=0` or cursor-based (`?cursor=abc123`).
- **Filtering:** `?symbol=AAPL&date=2024-01-15`.
- **Sorting:** `?sort=date&order=desc`.
- **Field selection:** `?fields=symbol,price,volume`.
- **Rate limiting:** `X-RateLimit-Limit`, `X-RateLimit-Remaining` headers.
- **Versioning:** `/api/v1/`, `/api/v2/` — never break existing clients.
- **Error handling:** consistent error format with error codes.

### 11.2.2 REST limitations

- **Chatty:** multiple requests for complex queries.
- **Over-fetching:** returns more data than needed.
- **Under-fetching:** requires multiple requests for related data.
- **No real-time:** polling required for updates — use WebSockets or SSE.

## 11.3 gRPC

gRPC is a high-performance RPC framework:

- **Protocol Buffers:** binary serialization — 5-10x faster than JSON.
- **HTTP/2:** multiplexing, streaming, header compression.
- **Strong typing:** schema-first, generated code.
- **Streaming:** unary, server-streaming, client-streaming, bidirectional.

**Example:**
```protobuf
service MarketData {
  rpc GetPrices(GetPricesRequest) returns (PriceStream);
  rpc SubscribePrices(PriceSubscription) returns (stream Price);
}

message GetPricesRequest {
  string symbol = 1;
  string start_date = 2;
  string end_date = 3;
}
```

**In finance:** gRPC for low-latency market data distribution, internal microservice communication, high-frequency trading systems.

### 11.3.1 gRPC vs. REST

| Feature | REST | gRPC |
|---|---|---|
| Serialization | JSON | Protocol Buffers |
| Performance | Good | Excellent |
| Streaming | Limited | Native |
| Browser support | Excellent | Limited (grpc-web) |
| Human-readable | Yes | No (binary) |
| Tooling | Universal | Protobuf tooling |

## 11.4 GraphQL

GraphQL provides a query language for APIs:

- **Client-specified queries:** clients request exactly the data they need.
- **Single endpoint:** one endpoint for all queries.
- **Strong typing:** schema defines available data.
- **Introspection:** clients can discover the schema.

**Example:**
```graphql
query {
  instrument(symbol: "AAPL") {
    name
    prices(start: "2024-01-01", end: "2024-01-31", interval: "1d") {
      date
      close
      volume
    }
  }
}
```

**In finance:** GraphQL for flexible analytical queries, frontend dashboards, exploratory analysis.

### 11.4.1 GraphQL vs. REST

- **Flexibility:** GraphQL clients specify exact fields — no over/under-fetching.
- **Complexity:** nested queries can be expensive — need query complexity limits.
- **Caching:** harder to cache than REST — need persisted queries.
- **Learning curve:** steeper than REST.

## 11.5 WebSockets and Server-Sent Events

For real-time data:

- **WebSockets:** bidirectional, full-duplex — for interactive applications.
- **Server-Sent Events (SSE):** server-to-client only — simpler, works over HTTP.

**In finance:** WebSockets for real-time price updates, order status, risk alerts.

## 11.6 API gateways and management

- **API gateway:** single entry point — routing, authentication, rate limiting, monitoring.
- **Kong, Apigee, AWS API Gateway:** managed API gateways.
- **OpenAPI/Swagger:** API documentation and code generation.
- **Postman/Insomnia:** API testing and documentation.

## 11.7 Data API patterns

### 11.7.1 Query APIs

For analytical queries:

- **SQL-over-HTTP:** expose SQL queries via API — flexible but requires SQL knowledge.
- **Query builders:** structured query parameters — safer but less flexible.
- **Predefined queries:** fixed set of queries — simplest but least flexible.

### 11.7.2 Bulk data APIs

For large data transfers:

- **File downloads:** Parquet, CSV, Avro files — efficient for bulk.
- **Streaming APIs:** chunked transfer encoding — for very large responses.
- **Pagination:** cursor-based for consistent pagination.

### 11.7.3 Real-time APIs

For streaming data:

- **WebSocket streams:** real-time price updates, order events.
- **Kafka consumers:** subscribe to Kafka topics — for high-throughput.
- **SSE:** server-sent events — simpler than WebSockets.

## 11.8 References

- Richardson, L. & Ruby, S. (2007). *RESTful Web Services*. O'Reilly.
- Google gRPC documentation: https://grpc.io/docs
- GraphQL specification: https://spec.graphql.org
- OpenAPI specification: https://spec.openapis.org
- Postman: https://www.postman.com
- Kong: https://konghq.com
