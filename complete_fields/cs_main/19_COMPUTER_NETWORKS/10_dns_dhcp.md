---
id: net-010
title: "DNS and DHCP: Name Resolution and Dynamic Address Configuration"
domain: computer_networks
subdomain: application_layer
abstract: "The Domain Name System (RFC 1034/1035, DNSSEC RFC 4033–4035) — resolution mechanics, record types, resolver hierarchy, caching, and security — together with DHCP (RFC 2131, DHCPv6 RFC 8415) for dynamic IPv4/IPv6 address assignment."
keywords: [DNS, RFC 1035, DHCP, RFC 2131, resolver, authoritative server, DNSSEC, record types, DHCPv6, lease, PXE]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["RFC 1034, Domain Names — Concepts and Facilities", "RFC 1035, Domain Names — Implementation and Specification", "RFC 2181, Clarifications to the DNS Specification", "RFC 4033/4034/4035, DNS Security Extensions (DNSSEC)", "RFC 2131, Dynamic Host Configuration Protocol", "RFC 8415, DHCP for IPv6"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/10_dns_dhcp.md
document_type: document
last_reviewed: 2026-11-25
---

# DNS and DHCP

## 1. DNS: translating names to addresses

DNS (RFC 1034/1035, 1987) maps human-readable names to IP addresses and other data. It is a hierarchical, distributed, cached database — deliberately not a single central server.

### 1.1 The hierarchy

- **Root** (`.`): 13 logical root server identities (operated by 12+ organizations, anycasted to hundreds of instances worldwide).
- **TLDs**: `.com`, `.org`, country codes (`.uk`, `.jp`), and newer gTLDs (`.dev`, `.app`).
- **Second-level and below**: `example.com`, `www.example.com` — zones delegated to authoritative nameservers.

Each zone is administered by its owner via registrar/delegation (NS records). Resolution flows down the hierarchy: query root → referral to TLD → referral to authoritative → answer.

### 1.2 Resolution: iterative vs recursive

- **Recursive resolver** (typically the ISP or a public resolver like 8.8.8.8/1.1.1.1): the client asks once; the resolver iteratively queries root → TLD → authoritative on the client's behalf and caches the result.
- **Iterative resolution**: authoritative servers return referrals ("ask this server"), not answers — this distributes load and avoids single points of failure.

Stub resolvers (in OSes) usually forward to a recursive resolver. Caching resolvers hold answers per TTL (time-to-live) in each record — the reason DNS changes take time to propagate and why low TTLs are used before migrations.

### 1.3 Record types

| Type | Purpose | Example |
|---|---|---|
| A | IPv4 address | `example.com → 93.184.216.34` |
| AAAA | IPv6 address | `example.com → 2606:2800:220:1:...` |
| CNAME | Canonical name alias | `www → example.com` |
| MX | Mail exchange (with preference) | `example.com MX 10 mail.example.com` |
| NS | Nameserver for zone | `example.com NS ns1.example.com` |
| TXT | Arbitrary text (SPF, DKIM, verification) | `v=spf1 include:_spf.google.com ~all` |
| SOA | Zone authority (serial, timers) | zone metadata |
| PTR | Reverse lookup (in-addr.arpa/ip6.arpa) | `34.216.184.93.in-addr.arpa` |
| SRV | Service location (port + target) | `_sip._tcp.example.com` |
| CAA | CA authorization for certificates | which CAs may issue |
| DS/DNSKEY/RRSIG/NSEC | DNSSEC records | see below |

### 1.4 DNSSEC

DNSSEC (RFC 4033–4035) adds cryptographic authentication: zones sign records (RRSIG), publish keys (DNSKEY), and establish a chain of trust from the root via DS records. It proves data *authenticity and integrity* — it does **not** encrypt (DNS remains plaintext observable). Validation is done by the resolver, not the stub.

### 1.5 DNS security problems

- **Cache poisoning / Kaminsky attack** (2008): guessing transaction IDs + source ports to inject forged answers — mitigated by 0x20 randomization, source-port randomization, and DNSSEC.
- **DNS amplification DDoS**: spoofed-source queries to open resolvers generate large responses toward victims — mitigated by BCP 38, response rate limiting, and protocol hardening.
- **Privacy**: plaintext DNS reveals browsing to on-path observers; mitigations are DoH (DNS over HTTPS, RFC 8484) and DoT (DNS over TLS, RFC 7858) — both encrypt to the resolver but centralize trust in the resolver operator.
- **DNS rebinding**: malicious domains resolving to internal IPs to bypass same-origin policy — mitigated by resolver pinning and browser defenses.

### 1.6 Modern DNS operations

Anycast deployment (same IP announced from many locations → routes to nearest instance) makes root/TLD and public resolvers fast globally. EDNS(0) (RFC 6891) extends DNS for larger UDP payloads (DNSSEC responses exceed 512 bytes), DNS cookies for spoofing resistance, and padding for traffic analysis resistance. mDNS (RFC 6762) handles `.local` link-local resolution without a server; LLMNR is Windows' insecure fallback (disable it — spoofing risk).

## 2. DHCP: automatic address configuration

DHCP (RFC 2131; predecessor BOOTP RFC 951) automates what would otherwise be manual IP configuration — essential for networks of thousands of devices.

### 2.1 The DORA exchange

1. **Discover**: client broadcasts `DHCPDISCOVER` (UDP 68→67).
2. **Offer**: server(s) respond `DHCPOFFER` with proposed address, mask, gateway, DNS, lease time.
3. **Request**: client broadcasts `DHCPREQUEST` selecting one offer (others withdraw).
4. **Acknowledge**: server sends `DHCPACK` with the lease.

Renewal happens at T1 (typically 50% of lease) unicast to the leasing server; rebinding at T2 (87.5%) broadcasts if the server is unreachable. Expired leases return addresses to the pool.

### 2.2 What DHCP provides

IP address, subnet mask, default gateway, DNS servers, domain name, lease duration, and arbitrary options (NTP servers, WPAD — beware, PXE boot parameters, SIP servers). DHCPv6 (RFC 8415) parallels this for IPv6, working alongside SLAAC: SLAAC handles address autoconfiguration, DHCPv6 supplies options or stateful assignment, and **Prefix Delegation** (IA_PD) lets an ISP delegate prefixes to customer routers.

### 2.3 DHCP security

- **Rogue DHCP servers** hand out malicious gateways/DNS — mitigated by DHCP snooping (802.1X infrastructure) which validates DHCP on access ports.
- **Starvation attacks** exhaust address pools with forged MACs — mitigated by port security and rate limiting.
- No authentication in base DHCP; DHCPv6 adds Authentication option (RFC 3315) using the DHCPv6 Authentication Protocol.
- PXE boot over DHCP is a pre-OS attack surface — secure boot and measured boot mitigate.

### 2.4 Related protocols

- **ARP/ND**: after DHCP gives an IP, ARP/ND resolve it to a MAC.
- **BOOTP**: predecessor, static host table.
- **RARP**: reverse ARP — dead.
- **PPP/DHCP interplay**: PPP links often use IPCP instead of DHCP.

## 3. DNS resolver infrastructure

The DNS resolver ecosystem is a critical piece of Internet infrastructure:

- **Recursive resolvers**: ISP-provided, public (Google 8.8.8.8, Cloudflare 1.1.1.1, Quad9 9.9.9.9), and enterprise resolvers. They cache aggressively — TTLs in records control cache lifetime.
- **Authoritative servers**: run by domain owners — ns1.example.com etc. Often hosted by DNS providers (Route53, Cloudflare DNS, NS1).
- **Root/TLD servers**: 13 logical root identities (a.root-servers.net through m.root-servers.net) operated by 12 organizations, anycasted to hundreds of instances; ~1,500 TLD authoritative servers.

Resolver performance matters: a slow resolver adds latency to every new connection. Techniques: prefetching, connection reuse (keep-alive to resolvers), and Happy Eyeballs-style parallel A/AAAA queries.

## 4. mDNS and local resolution

**mDNS (RFC 6762)** resolves `.local` names on the local link without a DNS server — used by printers, AirPlay, Chromecast, and service discovery. It uses multicast (224.0.0.251:5353) instead of unicast DNS. **LLMNR** is Windows' insecure fallback — it should be disabled because it enables spoofing attacks on networks without DNS.

## 5. How they fit together

Boot sequence on a typical host: link up → DHCPDISCOVER → address+gateway+DNS → ARP for gateway → DNS query for needed names → traffic flows. Failures at each stage have distinct symptoms: no IP (DHCP/server issue), IP but no name resolution (DNS), resolution but no connectivity (gateway/firewall), intermittent (lease renewal issues). Understanding this chain is the first diagnostic step in any "can't reach the Internet" scenario.

## 6. DNS operations and troubleshooting

Common DNS issues and diagnostics:

- **Resolution failure**: `dig`, `nslookup`, `host` — check if resolution works at all.
- **Slow resolution**: `dig +stats` shows query time; check resolver latency.
- **Wrong answer**: `dig @server` tests specific resolver; check for cache poisoning.
- **NXDOMAIN**: domain doesn't exist — check for typos, expired domains.
- **TTL issues**: `dig` shows TTL — low TTLs propagate changes faster.

DHCP troubleshooting: `dhclient -v` (verbose), check lease files (`/var/lib/dhcp/`), verify DHCP server reachability, check for rogue servers.

## 7. Summary

DNS is the Internet's distributed naming system — hierarchical, cached, and increasingly encrypted and authenticated. DHCP is the glue that makes networks self-configuring. Together they convert raw IP connectivity into usable, addressable infrastructure; both are routine attack surfaces (poisoning, rogue servers, amplification) demanding the mitigations described above.

## 8. DNS resolution in detail: the lookup walk

When a stub resolver needs `www.example.com`, the process is a hierarchy of delegations:

1. **Stub → recursive resolver**: the OS asks its configured resolver (typically the router or ISP's resolver) — this is the "recursive" server that does the work.
2. **Cache check**: the resolver checks its cache; a hit (respecting TTL) ends the query. Negative caching (RFC 2308) remembers NXDOMAIN/NODATA too.
3. **Iterative resolution**: on a miss, the resolver queries the **root servers** (13 logical anycast clusters, ~1,000+ instances) for `com.` → receives the TLD nameserver addresses. Queries `com.` nameservers for `example.com.` → receives the authoritative nameserver. Queries the authoritative server for `www.example.com` → gets the final A/AAAA/CNAME answer.
4. **Caching and return**: each answer is cached with its TTL; the stub gets the final response.

**Record types** matter: A/AAAA (addresses), CNAME (alias), MX (mail), NS (delegation), SOA (zone authority), TXT (SPF/DKIM/verification), SRV (service location), CAA (certificate authorities allowed), DNSSEC records (RRSIG, DNSKEY, DS). **CNAME at apex** is forbidden — use ALIAS/ANAME or A records at zone apex.

**DNSSEC** (RFC 4033-4035) adds cryptographic authentication: zones are signed, resolvers validate RRSIGs against DNSKEY/DS chains to the root. It prevents cache poisoning and zone tampering but not confidentiality or DDoS — hence the separate encryption efforts: **DoT** (DNS over TLS, port 853), **DoH** (DNS over HTTPS, port 443), **DoQ** (DNS over QUIC, RFC 9250). The encryption debate is real: DoH bypasses local network policy and monitoring, which operators dislike.

## 9. DHCP mechanics and failure modes

DHCP (RFC 2131, updated by RFC 3315 for v6) automates address assignment:

- **DORA**: Discover (broadcast) → Offer (server proposes lease) → Request (client accepts) → ACK (server confirms). All UDP, broadcast before the client has an address.
- **Relay agents**: DHCP servers serve a local broadcast domain; `ip helper-address` on routers forwards requests as unicast to a central server — the standard enterprise design.
- **Leases and renewal**: leases have TTLs; clients renew at T1 (50% of lease) unicast to the server, rebind at T2 (87.5%) via broadcast. Short leases enable mobility; long leases reduce churn.
- **Options**: subnet mask, router, DNS servers, domain name, NTP, custom vendor options (option 43 for VoIP phones, etc.).

Failure modes: **rogue DHCP servers** (unauthorized server hands out bad leases — detect via DHCP snooping); **exhaustion** (pool too small for device count); **address conflicts** (static assignment colliding with pool); **relay misconfiguration** (giaddr wrong → wrong scope). DHCPv6 follows the same pattern with multicast and rapid-commit options.

**BOOTP** is the ancestor — DHCP is BOOTP plus leases, options, and relay support; the protocol numbers (67/68) remain BOOTP's.

## 10. The DNS wire format

Every DNS message — query or response, UDP or TCP — shares a 12-byte header:

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                      ID (16 bits)                             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|QR|   Opcode  |AA|TC|RD|RA| Z |   RCODE   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    QDCOUNT (questions)                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    ANCOUNT (answers)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    NSCOUNT (authority)                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    ARCOUNT (additional)                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

- **ID**: 16-bit transaction ID matching query to response — the field Kaminsky-style poisoning attacks had to guess.
- **Flags**: QR (query vs response), Opcode (QUERY/STATUS/NOTIFY/UPDATE), AA (authoritative answer), TC (truncated → retry over TCP), RD/RA (recursion desired/available), RCODE (NOERROR, FORMERR, SERVFAIL, NXDOMAIN, NOTIMP, REFUSED).
- **Sections**: Question (the qname/qtype/qclass being asked), Answer, Authority (usually the zone's NS/SOA records), Additional (glue records — addresses for nameservers named within the zone).

Names are encoded as a sequence of length-prefixed labels (`3www7example3com0`) terminated by a zero byte — the "presentation format" `www.example.com.` is just for humans. **Compression pointers** (two high bits set, remaining 14 bits an offset) let a message reference earlier occurrences of a name — critical because DNSSEC signatures cover canonical wire format, and pointers must be handled carefully (a resolver bug in pointer handling has historically been an attack surface).

DNS runs over UDP port 53 by default because queries are small and latency-sensitive; responses exceeding the negotiated size (512 bytes traditionally, ~1232–4096 with EDNS(0)) set the TC bit and are retried over TCP port 53. TCP is also required for zone transfers (AXFR/IXFR) and large DNSSEC-signed zones.

## 11. Resolver behavior in practice

A recursive resolver's algorithm is worth stating precisely:

```
resolve(name, type):
    if cached(name, type) fresh per TTL: return cached
    if cached negative (NXDOMAIN/NODATA) fresh: return negative
    server = root hint address
    loop:
        response = query(server, name, type, RD=0)   # iterative
        if response has answer: cache each RR with TTL; return
        if response has referral (NS + glue in authority/additional):
            server = pick(nameserver); continue
        if NXDOMAIN/SERVFAIL: cache negative briefly; return
```

Key subtleties: **glue records** are A/AAAA records for in-bailiwick nameservers included in the additional section — without them a resolver couldn't reach the nameserver it was just referred to. **qname minimization** (RFC 7816) reduces privacy leakage by sending only the labels needed at each step (`com.` first, then `example.com.`) instead of the full name to every server. **0x20 randomization** mixes case into queries (`WwW.eXaMpLe.CoM`) and verifies the response echoes it — raising the entropy an attacker needs for cache poisoning far above the 16-bit transaction ID alone. Modern resolvers also use **DNS cookies** (RFC 7873) — a client/server MAC that proves the querier isn't spoofed — and **Aggressive NSEC/NSEC3 caching** (RFC 8198) to synthesize negative answers locally from cached denial-of-existence proofs.

**Prefetching and serve-stale**: resolvers may re-query popular names before TTL expiry (prefetch) and, when upstream servers fail, serve expired-but-cached data (serve-stale) — a resilience feature standardized in RFC 8767 that keeps the web up during authoritative-server outages.

## 12. DoH, DoT, and DoQ: the encryption layer

- **DoT (RFC 7858)**: DNS over TLS on port 853 — one dedicated port, TLS 1.2/1.3, preserves the "DNS is its own protocol" model; enterprises can firewall it distinctly.
- **DoH (RFC 8484)**: DNS over HTTPS on port 443 — reuses HTTP/2 or HTTP/3 infrastructure, blends into normal web traffic (harder to block, but also harder for networks to distinguish from browsing).
- **DoQ (RFC 9250)**: DNS over QUIC — inherits QUIC's 0-RTT/1-RTT and connection migration; avoids head-of-line blocking on lossy paths.

All three encrypt between stub and resolver, but **trust moves to the resolver operator**: a DoH provider sees every name you look up. Oblivious DoH (RFC 9230) splits the resolver into a proxy (sees client IP) and target (sees query but not client) to reduce that concentration — still an emerging deployment.

## 13. DHCP in more depth

**Message details.** DHCP messages are fixed-format BOOTP payloads plus a variable-length options field. Options are TLV-encoded (code, length, value); option 53 is `DHCP Message Type` (1=Discover, 2=Offer, 3=Request, 5=ACK, 6=NAK, 7=Release, 8=Inform). Option 55 lists the client's requested options; option 61 is the client identifier (usually the MAC); option 50 requests a specific address (used on renewal). The `giaddr` field carries the relay agent's address so the server knows which scope/pool to draw from.

**Race conditions and declines.** Two servers may offer simultaneously; the client picks one and may send a `DHCPDECLINE` if it detects the address is already in use (ARP probe). Servers mark declined addresses and avoid re-offering them — a mechanism that interacts badly with buggy clients that decline spuriously.

**DHCPv6 differences (RFC 8415).** Clients multicast to `ff02::1:2`; servers reply multicast or unicast. Identity associations (IA_NA for addresses, IA_PD for prefix delegation) replace the single lease concept — a client can hold multiple addresses and delegate whole prefixes to downstream routers. DHCPv6 can coexist with SLAAC: SLAAC handles address autoconfiguration (stateless), DHCPv6 supplies DNS/search-domain options or performs stateful assignment. `dhcpv6` Rapid Commit (option 14) collapses Solicit/Advertise/Request/Reply into two messages for faster startup.

**Lease-time economics.** Short leases (minutes) suit dynamic environments (guest Wi-Fi, dense Wi-Fi with client steering) but generate churn traffic and risk mass-expiry events; long leases (days) suit stable infrastructure. T1=0.5×lease, T2=0.875×lease are the standard renewal/rebind fractions. A subtle failure: if the lease expires while the client still believes it has the address (server unreachable past T2), the client must stop using the address — rogue re-assignment by another client then causes conflicts detectable only via IPv4 ARP probing or IPv6 DAD.

**PXE and option 66/67.** Preboot eXecution Environment boots machines over the network: DHCP options 66 (TFTP server name) and 67 (boot filename) tell the client where to fetch its boot image. Combined with iPXE and secure-boot chains this is how datacenters provision thousands of machines — and why DHCP is treated as a pre-OS attack surface requiring snooping and option-82 (relay agent information) validation.

## 14. Diagnostic playbook

A structured approach to "name or address broken":

| Symptom | Likely layer | First checks |
|---|---|---|
| No IP address | DHCP | Link state, `dhclient -v`, rogue-server detection, pool exhaustion |
| Has IP, no DNS | DNS | `dig @resolver`, upstream reachability, DHCP option 6 contents |
| DNS resolves, no connectivity | L3/L4 | Default gateway ARP/ND entry, firewall rules, upstream link |
| Works briefly, dies later | Lease renewal | T1/T2 timing, server reachability at renewal, clock skew |
| Intermittent resolution | Caching/TTL | TTL values, negative caching, resolver load, serve-stale behavior |
| Specific domain fails | Authoritative zone | `dig @authoritative`, DNSSEC validation status, lame delegation |

Tools: `dig`/`kdig` (DNS), `dhcpdump`/`dhclient -v` (DHCP), `arp-scan`/`ip neigh` (L2/L3 binding), `ss -lunp 'sport = :53'` (local resolver state). Packet captures on UDP 53/67 reveal the full exchange — invaluable when clients misbehave.

## 15. Exercises

1. **Trace a lookup.** Using `dig +trace www.example.com`, identify each server the query visits and which section (answer/authority/additional) each response populates. Why does the final answer come from the authoritative server rather than the TLD?

2. **TTL arithmetic.** A record has TTL=300 and is cached at t=0. At t=290 a change is made at the authoritative server. When will a resolver that cached at t=0 see the new value? What TTL would you choose for a planned migration?

3. **DHCP renewal.** A client has a 1-hour lease. At what times does it attempt unicast renewal vs broadcast rebind? What happens if both fail and the lease expires?

4. **Poisoning defense.** Explain why 0x20 randomization raises the attacker's guessing space beyond the 16-bit transaction ID, and why DNSSEC makes the attack unnecessary-but-still-useful.

5. **DHCPv6 design.** Why does DHCPv6 need multicast discovery instead of broadcast, and what does Prefix Delegation let an ISP do that DHCPv4 cannot?

## 16. Further reading

- RFC 1034/1035 — the original DNS specifications; RFC 2181 for clarifications; RFC 2308 for negative caching.
- RFC 4033–4035 (DNSSEC), RFC 5155 (NSEC3), RFC 9276 (NSEC3 guidance) — DNS security.
- RFC 8484 (DoH), RFC 7858 (DoT), RFC 9250 (DoQ), RFC 9230 (Oblivious DoH).
- RFC 2131 (DHCPv4), RFC 3315/8415 (DHCPv6), RFC 3319/3646 (DNS/search-domain options).
- Albitz & Liu, *DNS and BIND* — the standard operational reference.
