---
id: sp-02-toyhttp
title: "Project 02 — toyhttp: minimal HTTP application server"
domain: software_projects
subdomain: web_and_networking
abstract: "A tiny route-table HTTP server on ThreadingHTTPServer demonstrating request dispatch, headers, JSON bodies, and error handling."
keywords: [http, web server, python, threading, json]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["project source code in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/54_SOFTWARE_PROJECTS/02_toyhttp/README.md
document_type: index
last_reviewed: 2026-11-24
---

# toyhttp


## Requirements
Python 3.9+ stdlib only (`http.server`, `json`).

## Architecture
- `toyhttp.py` — `MiniApp` route table `(METHOD, path) -> fn(headers, body)`;
  `make_handler` adapts it to `BaseHTTPRequestHandler`;
  `serve(app, host, port)` runs it on a daemon thread.
- Handlers return `(status, headers, body)`; strings are auto-encoded.

## Design notes
- Query strings are stripped for routing (`/json?x=1` → `/json`).
- Handler exceptions become HTTP 500 without killing the server.
- `Content-Length` is always set; HEAD supported.

## Limitations
- Single-process, thread-per-connection; no keep-alive tuning, TLS, auth,
  routing wildcards, or middleware.
- No request body size limit (Content-Length trusted).
- Built on `http.server`, which the docs warn is not production-hardened.

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: tests pass on 2026-11-24 (anaconda Python 3.14).

## Roadmap
- Path parameters (`/users/{id}`), static file serving, middleware hooks.
- Optional TLS via `ssl.wrap_socket`, graceful shutdown, access log.

## Verification audit (2026-11-24)
6/6 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
