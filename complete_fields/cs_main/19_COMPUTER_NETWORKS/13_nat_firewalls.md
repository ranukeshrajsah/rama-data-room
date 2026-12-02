---
id: net-013
title: "NAT, Firewalls, and Network Security Perimeter Defense"
domain: computer_networks
subdomain: security
abstract: "Network Address Translation mechanics and variants, stateful vs stateless firewalls, firewall rule design, common attack vectors (scanning, spoofing, DDoS), IDS/IPS, DMZ architecture, and the evolution toward zero-trust networking."
keywords: [NAT, firewall, stateful inspection, DMZ, DDoS, IDS, IPS, zero trust, ingress filtering, port scanning]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["RFC 3022, Traditional IP Network Address Translator", "RFC 2663, IP Network Address Translator (NAT) Terminology and Considerations", "RFC 2973, IPv6 Router Alert Option", "NIST SP 800-41 Rev.1, Guidelines on Firewalls and Firewall Policy", "Kindervag, 'No More Chewy Centers', Forrester, 2010"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/13_nat_firewalls.md
document_type: document
last_reviewed: 2026-11-25
---

# NAT, Firewalls, and Perimeter Defense






## 1. NAT revisited

NAT (RFC 3022) was designed to conserve IPv4 addresses; it became a de-facto security feature by hiding internal topology. Types:

- **Static NAT (1:1)**: one public IP ↔ one private IP — used for servers.
- **Dynamic NAT**: pool of public IPs mapped on demand.
- **PAT/masquerade (N:1)**: many private hosts share one public IP via unique source ports — the home-router default. The NAT device maintains a translation table; inbound packets matching an established flow are translated back.
- **CGNAT (RFC 6598)**: ISP-level NAT using shared `100.64.0.0/10` space.

NAT breaks end-to-end connectivity (embedded IPs, IPsec without NAT-T, some VoIP), complicates troubleshooting, and provides only *accidental* security — it's not a firewall.

### 1.1 NAT traversal

To let inbound connections reach NAT'd hosts: port forwarding (static DNAT rule), UPnP IGD (insecure — lets LAN devices open ports), NAT-PMP, or hole-punching protocols (STUN/TURN/ICE for WebRTC, Tor's rendezvous). Most modern P2P uses these.

## 2. Firewalls

A firewall filters traffic based on rules. Types by capability:

### 2.1 Packet filters (stateless)

ACLs on routers/switches: permit/deny by source/dest IP, port, protocol. Fast, cheap, but no connection awareness — can't distinguish "return traffic of an allowed outbound connection" from "new inbound connection," so stateful rules are usually needed.

### 2.2 Stateful inspection

The firewall tracks connection state (TCP handshake seen, UDP "connections" by first packet) and permits return traffic automatically. Modern firewalls are stateful by default. Stateful inspection handles asymmetric routing poorly and adds latency under load.

### 2.3 Application-layer (proxy/L7) firewalls

Inspect actual application data: HTTP-aware firewalls block SQL injection patterns, malicious URLs, unauthorized file uploads; they can enforce protocol compliance. NGFWs (next-gen) add: user identity integration (LDAP/AD), deep packet inspection, TLS inspection (terminating TLS to inspect content — controversial, breaks certificate pinning), threat intelligence feeds, and IPS.

### 2.4 Firewall rule design

- **Default deny** inbound; explicitly permit required services.
- Order rules most-specific-first; log denies for analysis.
- Segment: don't put everything behind one flat network — VLANs, micro-segmentation.
- The firewall is one layer; it doesn't replace patching, authentication, or monitoring.

## 3. Common attack vectors

- **Port scanning**: SYN scans (half-open), connect scans, UDP scans, FIN/NULL/Xmas scans (evade naive filters). Defenses: rate limiting, tarpits, port knocking (security through obscurity — weak).
- **IP spoofing**: forging source addresses — defeated by ingress filtering (BCP 38: drop packets whose source can't legitimately arrive on that interface).
- **DDoS**: volumetric (UDP floods, amplification — DNS/NTP/memcached), protocol (SYN floods — mitigated by SYN cookies), application-layer (HTTP floods). Defenses: anycast absorption, scrubbing centers, rate limiting, CDN shielding, upstream filtering.
- **MITM**: ARP spoofing on LANs, rogue APs, DNS poisoning — mitigated by encryption (TLS), 802.1X, dynamic ARP inspection.
- **Exploitation of exposed services**: unpatched VPNs, RDP, databases — the #1 breach vector; patching and minimal exposure matter more than firewall cleverness.

## 4. IDS/IPS

- **IDS (intrusion detection)**: monitors traffic, alerts on signatures/anomalies — passive.
- **IPS (intrusion prevention)**: inline, blocks matching traffic — active but can false-positive.

Modern approaches: signature-based (Snort/Suricata), anomaly-based (statistical/ML), and behavioral (UEBA for users/hosts). Encrypted traffic limits visibility — defenders rely on endpoint telemetry (EDR) and metadata analysis (NetFlow, Zeek).

## 5. DMZ and network segmentation

A **DMZ (demilitarized zone)** is a subnet between the internet-facing firewall and the internal network hosting public services (web servers, mail). It's reachable from outside but isolated from internal LANs — compromise of a DMZ host doesn't automatically expose the internal network. Modern equivalent: public cloud VPCs with security groups and private subnets.

## 6. Zero trust

The perimeter model ("inside = trusted") failed because breaches happen inside. **Zero trust** (NIST SP 800-207) assumes breach: verify explicitly (authN/authZ on every request), least privilege, assume breach (micro-segmentation, continuous monitoring). Implementation: identity-aware proxies, mTLS everywhere, software-defined perimeters, beyondcorp-style access brokers. Firewalls still exist but enforce identity- and context-based policies rather than network-location-based ones.

## 7. IPv6 and the perimeter question

IPv6 changes the calculus for NAT and firewalls: the vast address space makes scanning impractical, so "security through obscurity" provides weak protection. More importantly, IPv6 networks often have global addresses on every device — the "hidden behind NAT" assumption disappears. Firewalls must therefore do real filtering rather than relying on address hiding. IPv6 also introduces ICMPv6 as mandatory infrastructure — filtering it breaks neighbor discovery and SLAAC, requiring different firewall rules than IPv4.

## 8. Zero trust in practice

Zero-trust implementations typically include:

- **Identity-aware proxies**: authenticate users/devices before any network access — BeyondCorp model.
- **mTLS everywhere**: service-to-service authentication via certificates.
- **Micro-segmentation**: fine-grained network policies per workload.
- **Continuous verification**: re-authenticate based on risk signals.
- **Device posture**: check device health/compliance before granting access.

The perimeter firewall doesn't disappear — it becomes one layer in a defense-in-depth strategy where every request is authenticated and authorized regardless of network location.

## 9. Monitoring the perimeter

- **NetFlow/IPFIX/sFlow**: flow records (who talked to whom, how much) — the backbone of traffic analysis.
- **Zeek/Suricata**: protocol-aware traffic analysis.
- **Honeypots/honeynets**: decoys that detect and study attackers.
- **SIEM**: correlation of firewall/IDS/endpoint logs.

## 10. Firewall architectures

Modern firewall deployments:

- **Edge firewall**: perimeter defense — filters internet-to-internal traffic.
- **Internal firewall**: segments internal networks — east-west traffic control.
- **Host firewall**: per-server protection — iptables/nftables, Windows Firewall.
- **Cloud firewall**: security groups, network ACLs — cloud-native equivalents.
- **Web application firewall (WAF)**: application-layer protection — OWASP rules, bot detection, rate limiting.

Defense in depth requires multiple layers — no single firewall suffices.

## 11. Summary

NAT solved IPv4 scarcity and incidentally hid topology; firewalls filter and inspect traffic at boundaries; DMZs isolate public services; IDS/IPS detect and block; zero-trust architectures replace implicit trust with continuous verification. No single control suffices — defense in depth, patching, and monitoring remain the unglamorous foundation.

## 12. NAT mechanics and its variants

Network Address Translation rewrites IP addresses (and usually ports) in packet headers as traffic crosses a boundary:

- **Static NAT / 1:1**: one inside address ↔ one outside — preserves end-to-end semantics for servers; used for DMZ publishing.
- **Dynamic PAT (NAT overload)**: many inside hosts share one outside IP via port multiplexing — the dominant home/enterprise mechanism. The NAT device maintains a translation table mapping (inside IP:port ↔ outside IP:port ↔ destination); outbound packets create entries, inbound replies match them.
- **CGNAT (RFC 6598)**: ISPs NAT at carrier scale using 100.64.0.0/10 — doubles NAT layers for subscribers; breaks end-to-end protocols that can't traverse two NATs.
- **NAT64/DNS64**: translates IPv6↔IPv4 — lets IPv6-only clients reach IPv4-only servers (covered in IPv6 treatise).
- **NAPT vs NAPT444**: multiple NAT layers compound the problems — each layer adds a translation table and another point of failure.

NAT's costs: breaks end-to-end addressing (peers can't initiate inbound connections), breaks some protocols (FTP's embedded IPs — hence ALG helpers; SIP/RTP — hence SIP ALG which often *breaks* things), complicates logging (translated addresses), and adds a single point of failure + attack surface (NAT devices are targets — UPnP IGD abuse, NAT slipstreaming).

## 13. Firewall architectures and rule design

Firewalls enforce policy at layers 3–7:

- **Stateless packet filters**: match header fields (src/dst IP, port, protocol, flags) per packet — fast, but can't track connections; SYN-flood vulnerable.
- **Stateful inspection**: track connection state (the 5-tuple + sequence numbers); allow return traffic automatically — the modern default. State table exhaustion is the DoS vector; SYN cookies and state limits mitigate.
- **Proxy firewalls**: terminate and re-originate connections — deep application awareness, protocol sanitization, but latency and complexity.
- **Next-gen firewalls (NGFW)**: add application identification, IPS, TLS inspection, URL filtering, user identity — converging network and security functions.

Rule design principles: **default deny** (explicitly permit what's needed); **least privilege** (narrow source/destination/port); **rule ordering matters** (first match wins); **log everything you can** (rules without logging are blind spots); **test changes** (a bad rule can take down production silently). The classic mistakes: overly broad permits ("any any"), rules that permit what was meant to deny due to ordering, and never removing obsolete rules.

**DMZ architecture**: public-facing services sit in a demilitarized zone — a separate network segment with restricted access to internal resources; the firewall enforces DMZ↔internal rules explicitly. Modern variant: micro-segmentation — many small zones with policy between them, replacing the coarse LAN/WAN/DMZ model.

## 14. NAT mechanics: a worked translation

Consider a home network `192.168.1.0/24` behind a PAT router with public IP `203.0.113.7`. Host `192.168.1.10:51234` opens a TCP connection to `198.51.100.20:443`.

**Outbound**: the router rewrites the packet:

```
Before:  src=192.168.1.10:51234  dst=198.51.100.20:443  SYN
After:   src=203.0.113.7:62001   dst=198.51.100.20:443  SYN
         (and inserts table entry: 192.168.1.10:51234 ↔ 203.0.113.7:62001 ↔ 198.51.100.20:443)
```

Port 62001 was chosen from the NAT pool (~49,000 usable ports per public IP). **Inbound reply**: `src=198.51.100.20:443 dst=203.0.113.7:62001 SYN-ACK` matches the table entry → translated back to `192.168.1.10:51234` and forwarded inside. The server never learns the private address — the end-to-end argument is violated deliberately.

**Port exhaustion** is PAT's scaling limit: ~49k concurrent outbound connections per public IP. CGNAT multiplies this by giving each subscriber a private address behind the ISP's NAT — a subscriber behind CGNAT who is *also* behind home NAT has two translation layers ("double NAT"), each with its own table and failure modes.

**NAT ALG (Application Layer Gateway)**: helpers that parse and rewrite embedded IP/port fields inside application payloads — FTP (PORT/PASV commands), SIP/RTP (SDP bodies), H.323, some gaming protocols. ALGs are a notorious source of bugs: SIP ALG in consumer routers routinely corrupts VoIP calls, which is why the standard advice is "disable SIP ALG." The deeper lesson: NAT's header rewriting is only safe for protocols that keep addresses exclusively in IP/port headers — anything embedding addresses in payloads breaks or needs an ALG.

## 15. NAT traversal and hole punching

When a host behind NAT wants inbound connections without port forwarding:

- **STUN** (Session Traversal Utilities for NAT): client discovers its public IP:port as seen by a STUN server — the first step of ICE.
- **TURN** (Traversal Using Relays around NAT): relay server forwards media when direct P2P fails — costs bandwidth but guarantees connectivity.
- **ICE** (Interactive Connectivity Establishment): orchestrates candidate gathering (host, server-reflexive via STUN, relay via TURN) and connectivity checks — the framework WebRTC uses.
- **Hole punching**: two NAT'd peers coordinate (via a signaling channel) to send UDP packets to each other's public mappings simultaneously — the NATs create outbound mappings that inbound packets then match. Works for UDP (endpoint-independent mappings); fails for symmetric NATs where each destination gets a different external port.
- **NAT-PMP / PCP**: protocols letting a LAN client explicitly request a port mapping from the NAT — the controlled alternative to UPnP IGD.

**NAT types** (the taxonomy that determines traversability): *Full Cone* (any external host can send to the mapped port), *Restricted Cone* (only to the internal host's IP), *Port-Restricted Cone* (only to the specific external IP:port the internal host contacted), *Symmetric* (mapping varies per destination — hardest to traverse). Most home NATs are port-restricted cone; carrier-grade NATs trend symmetric.

## 16. Firewall state and rule evaluation

A stateful firewall's connection table parallels NAT's translation table:

```
State table entry:
  proto | src ip:port | dst ip:port | state | timeout | bytes/packets | policy
```

States: NEW (first packet seen — evaluated against rules), ESTABLISHED (bidirectional flow confirmed — TCP via SYN/ACK handshake, UDP via first-packet-both-ways), RELATED (associated connection — FTP data channel, ICMP errors), INVALID (drops everything — TCP packets out of window, fragments anomalies). The classic stateful firewall insight: **return traffic is permitted implicitly** because it matches an existing table entry — no rule needed. This is why "allow outbound 443, deny all inbound" works: replies to outbound HTTPS match established entries.

**Failure modes**: state table exhaustion (SYN flood or many short connections fill the table — mitigated by state limits, aggressive UDP timeouts, SYN cookies); asymmetric routing (return packets arrive at a different firewall that has no state — common in multi-homed/DC designs); TCP flag anomalies (a SYN+ACK without prior SYN is INVALID — dropped by default on good firewalls).

**Rule evaluation** is typically first-match-wins top-down; implicit deny at the bottom. Logging happens per-rule; the highest-value logs are on deny rules (they reveal scanning and misconfiguration) and on permit rules to unexpected destinations (data exfiltration).

## 17. Deep packet inspection and TLS inspection

L7 firewalls can decrypt TLS to inspect content — **TLS inspection** or **SSL bump**. The firewall holds a subordinate CA certificate installed on endpoints; it terminates TLS from the client, inspects plaintext, and re-encrypts toward the server (or proxies onward). This breaks: certificate pinning (mobile apps, browsers' pin lists), mTLS client auth (the firewall can't present the client's cert), ECH (Encrypted Client Hello hides SNI the firewall needs to select the right cert), and end-to-end security assumptions — the firewall becomes a MITM by design. Deployment is therefore restricted to managed corporate endpoints; it is inappropriate for privacy-sensitive or high-assurance traffic.

**Metadata analysis without decryption**: even with TLS everywhere, defenders extract signal from flow metadata — destination IPs/ASNs, packet sizes and timing, DNS queries (if visible), TLS handshake parameters (cipher suites, extensions, cert sizes — JA3/JA4 fingerprints identify clients and malware families). Encrypted traffic hasn't blinded network defense; it has moved the analysis from payload to metadata and endpoint telemetry.

## 18. DDoS defense architecture

Volumetric attacks exceed link capacity — only upstream absorption helps:

- **Anycast scrubbing**: attack traffic routed to nearest scrubbing center, cleaned, forwarded — Cloudflare/Akamai/Prolexic model. Works because anycast makes "nearest" ambiguous — attack and legitimate traffic both get distributed.
- **Rate limiting**: token-bucket per source/prefix/destination at edge — cheap, always-on, but can't distinguish attack from flash crowds without behavioral signals.
- **SYN cookies**: stateless SYN-ACK generation — the server encodes connection state in the initial sequence number (a hash of client IP/port + secret + timestamp) instead of allocating a half-open entry; a completing handshake proves the client received the SYN-ACK. Eliminates SYN-flood state exhaustion at the cost of losing TCP options during the handshake.
- **Protocol attacks**: DNS amplification (small query → large response, spoofed source), NTP monlist, memcached UDP — mitigated by BCP 38 ingress filtering (drop spoofed sources), disabling open resolvers/monlist, response rate limiting.
- **Application-layer attacks** (HTTP floods): hardest to filter — look like legitimate requests; defended by behavioral analysis, JS challenges (proof-of-work), and autoscaling origin capacity.

The economic reality: DDoS defense is a cat-and-mouse market where attackers rent botnets by the hour and defenders pay for always-on absorption capacity — the asymmetry (attack cost << defense cost) is structural.

## 19. Zero trust: principles and mechanics

Zero trust (NIST SP 800-207) replaces "trusted inside, untrusted outside" with "never trust, always verify":

1. **All resources accessed securely regardless of location** — no implicit trust from network position.
2. **Per-session, per-request authorization** — each request authenticated and authorized against policy.
3. **Least privilege access** — just-in-time, just-enough credentials.
4. **Assume breach** — micro-segmentation limits blast radius; continuous monitoring detects lateral movement.

**Implementation stack**: identity provider (OIDC/SAML) as root of trust → device posture checks (disk encryption, patch level, EDR health) → policy engine evaluates (user, device, resource, context) → proxy/broker enforces (identity-aware proxy for HTTP, service mesh mTLS for east-west, SDP gateways for network access). BeyondCorp (Google, 2014 papers) is the canonical public case study: employee access to internal apps moved from VPN to per-request authenticated proxies keyed on device + user identity.

**What changed vs the perimeter model**: the firewall still exists but enforces identity/context policy rather than network-location policy; "inside the LAN" confers zero trust; lateral movement is assumed and bounded by micro-segmentation and continuous verification.

## 20. Exercises

1. **PAT port math.** A CGNAT ISP shares one public IPv4 across 10,000 subscribers, each behind home NAT sharing another public IP. Estimate the maximum concurrent outbound TCP connections per subscriber assuming ~49k usable ports and realistic distribution. What breaks first?

2. **SYN cookie design.** Design a SYN cookie: what must the encoded initial sequence number contain, and what does the server lose by using it?

3. **Firewall rule audit.** Given rules `permit tcp any any 443`, `deny tcp any any any`, `permit udp any any 53`, identify: (a) can an external host initiate TCP to port 80? (b) can it initiate UDP to port 53? (c) does outbound UDP 53 work and do replies return?

4. **NAT traversal.** Two peers behind symmetric NATs want a UDP call. Why does hole punching fail? What does TURN cost and when is it the only option?

5. **Zero-trust migration.** A company has flat LAN + perimeter firewall. List the concrete steps to reach zero-trust posture, ordered by dependency.

## 21. Further reading

- RFC 3022/2663 — NAT terminology and traditional NAT; RFC 6598 — CGNAT address space.
- RFC 5389 (STUN), RFC 8656 (TURN), RFC 8445 (ICE) — NAT traversal stack.
- NIST SP 800-41r1 (firewall guidelines), NIST SP 800-207 (zero trust), RFC 7126 (threat landscape).
- RFC 6056/6146/6147 — NAT64/DNS64 for IPv6 transition.
- Kindervag, "No More Chewy Centers" (Forrester, 2010) — the zero-trust origin paper.

## 22. IPv6 and the new perimeter reality

IPv6 changes firewall and NAT assumptions fundamentally:

- **No NAT requirement**: IPv6's address space is large enough that every device can have a globally routable address — NAT becomes optional, not necessary. This means the "hidden behind NAT" security assumption disappears: firewalls must do real filtering, not rely on address obscurity.
- **ICMPv6 is mandatory**: Neighbor Discovery (NDP — replaces ARP), SLAAC, Path MTU Discovery, and MLD all use ICMPv6 — filtering it breaks basic connectivity. IPv6 firewall rules must permit specific ICMPv6 types (Neighbor Solicitation/Advertisement, Router Solicitation/Advertisement, Echo Request/Reply) while blocking others (redirects can be attack vectors).
- **Address stability**: IPv6 privacy extensions (RFC 4941) and temporary addresses rotate interface identifiers — firewall rules keyed on IPv6 addresses need to track prefixes or use IPv6-aware identity, not individual addresses.
- **SLAAC security**: rogue Router Advertisements can hijack IPv6 default routes — networks need RA Guard (802.1X-based) to validate router advertisements, analogous to DHCP snooping for IPv4.
- **Extension headers**: IPv6 routing headers, hop-by-hop options, and fragmentation headers create new evasion vectors — firewalls must parse extension header chains to find the real transport header; attackers hide TCP/UDP behind long chains.

## 23. The firewall is necessary but not sufficient

The uncomfortable truth of perimeter security: firewalls, NAT, and even zero-trust architectures are layers in a defense-in-depth strategy, not complete solutions. The breach vectors that matter most — phishing, credential theft, supply-chain compromise, insider threat — operate *above* the network layer entirely. A perfectly configured firewall doesn't stop a user from entering credentials on a phishing site; zero-trust mTLS doesn't prevent a compromised service account from exfiltrating data it's authorized to access.

The network perimeter controls remain essential for: blocking automated scanning and exploitation, containing lateral movement, enforcing compliance boundaries, and providing the telemetry (NetFlow, Zeek, firewall logs) that feeds detection and response. But they are the *floor* of security, not the ceiling — the ceiling is endpoint security, identity governance, secure development, and user awareness.
