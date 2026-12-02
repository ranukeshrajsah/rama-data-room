---
id: lab04
title: "Lab 04 — Mini Network Stack"
domain: practical_laboratories
subdomain: computer_networks
abstract: "Build a TCP echo client/server over Python sockets to observe the socket API underlying the network stack, then inspect packets with a sniffer extension."
keywords: [sockets, tcp, networking, client-server, lab]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["mini_network.py in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/60_PRACTICAL_LABORATORIES/lab04_mini_network/LAB.md
document_type: document
last_reviewed: 2026-11-24
---

# Lab 04 — Mini Network Stack




## 1. Title
Mini Network Stack.

## 2. Objective
Demonstrate connection-oriented communication: socket creation, bind,
listen, accept, connect, send, recv — the userspace API over TCP/IP.

## 3. Theory
- TCP provides reliable ordered byte stream (RFC 9293): 3-way handshake,
  sequence/ack numbers, retransmission, flow control.
- Python `socket` maps to BSD sockets; `SOCK_STREAM` = TCP.
- Loopback (127.0.0.1) exercises full stack minus physical NIC.

## 4. Prerequisites
Basic Python threading; read 19_COMPUTER_NETWORKS intro.

## 5. Environment
Python 3.9+ stdlib. Verified `/opt/anaconda3/bin/python3`.

## 6. Tools
`mini_network.py`; `socket`, `threading`. Optional: `tcpdump`/Wireshark
for packet inspection (extension).

## 7. Source code
`lab04_mini_network/mini_network.py` — `run_server`/`run_client`/`main`.

## 8. Instructions
1. `cd lab04_mini_network`
2. `/opt/anaconda3/bin/python3 mini_network.py`
3. Server runs in thread; client sends `hello network`, gets `echo:` prefix.

## 9. Expected behavior
Single echoed reply printed; assertion passes; process exits cleanly.

## 10. Test cases
- Reply equals `b"echo:hello network"`.
- Empty message edge case (recv returns b"" → server echoes prefix only).
- Multiple sequential connections (extend server loop).

## 11. Expected output
`server reply: b'echo:hello network'` + `Mini network stack check passed.`

## 12. Performance analysis
Loopback RTT ~ tens of µs; dominated by syscall/context-switch overhead,
not network. Thread-per-connection fine for demo; production uses
epoll/kqueue or async.

## 13. Common errors
- `recv` may return partial data — must loop until expected length/close.
- Forgetting `listen()` before `accept()` → connection refused.
- Port already in use → `SO_REUSEADDR` or bind port 0 (as here).
- Blocking calls hang without timeout — always set timeout in demos.

## 14. Debugging
- `ss -tlnp` / `netstat` to see listening socket.
- `tcpdump -i lo port <port>` to observe SYN/ACK/data/FIN.
- Reduce to single-threaded sequential client-then-server for clarity.

## 15. Security
- Loopback only here; never bind 0.0.0.0 without auth in real services.
- Plain TCP has no encryption — use TLS for sensitive data.
- Demonstrates why transport security must be layered (TLS record layer).

## 16. Extensions
- HTTP/1.0 request parsing over this socket (see toyhttp project).
- UDP variant (`SOCK_DGRAM`) showing datagram semantics + loss.
- Raw packet crafting with Scapy to see Ethernet/IP/TCP headers.

## 17. Exercises
1. Measure loopback RTT distribution (1000 pings via socket timestamps).
2. Implement a simple length-prefixed protocol on top of the stream.
3. Make the server handle N concurrent clients with threads.

## 18. References
- RFC 9293 (TCP), RFC 793 lineage; Stevens, TCP/IP Illustrated Vol.1.
- 19_COMPUTER_NETWORKS, 20_INTERNET_AND_WEB corpus sections.
- toyhttp project in 54_SOFTWARE_PROJECTS/02.

## Verification audit (2026-11-24)
2/2 tests pass (tests/test_mini_network.py). Verified 2026-11-24.
