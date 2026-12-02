---
id: cs-007
title: "Network Security: Segmentation, TLS, Firewalls, and Zero Trust Networking"
domain: cybersecurity
subdomain: network_security
abstract: "Network-layer security: network segmentation and zones, TLS/SSL protocols and PKI, firewalls and next-generation firewalls, IDS/IPS, VPNs, DNS security, and the transition from perimeter-based to zero-trust network architectures."
keywords: [network security, TLS, firewall, IDS IPS, segmentation, zero trust, DNS security, VPN]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["NIST SP 800-41 firewall guidance", "RFC 8446 TLS 1.3", "RFC 1035 DNS", "NIST SP 800-207 Zero Trust", "CIS Controls v8"]
evidence_class: officially_specified
related: [cs-001, cs-009]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/07_network_security.md
document_type: document
last_reviewed: 2026-11-25
---

# Network Security

The network is where attackers move laterally and where data transits. Network security combines segmentation, encryption, monitoring, and architectural principles to protect data in motion and limit blast radius.

## 1. Network Segmentation and Zones

### 1.1 Security zones

Divide the network into zones with different trust levels:

- **DMZ**: public-facing services (web servers, mail gateways) — isolated from internal network.
- **Internal zones**: user networks, server networks, management networks.
- **Critical assets**: databases, domain controllers — maximum isolation.

### 1.2 Segmentation techniques

- **VLANs**: logical separation at layer 2 — cheap but can be bypassed if misconfigured.
- **Subnets/VPCs**: layer 3 separation — routing controls between segments.
- **Microsegmentation**: host-to-host policies — zero trust applied to network (treatise below).
- **Network ACLs/SGs**: cloud-native segmentation — AWS security groups, Azure NSGs.

### 1.3 East-west vs. north-south

- **North-south**: traffic crossing the perimeter (internet↔internal) — traditional firewall focus.
- **East-west**: internal lateral movement — often unmonitored; microsegmentation addresses this.

## 2. TLS/SSL

Transport Layer Security encrypts data in transit:

- **TLS 1.3** (RFC 8446, 2018): removed insecure cipher suites, faster handshake (1-RTT vs 2-RTT), forward secrecy mandatory, encrypted handshake metadata. The current standard.
- **Handshake**: certificate exchange → key exchange (ECDHE) → session keys derived — protects against eavesdropping and tampering.
- **Certificate validation**: chain of trust to CA, hostname verification, revocation checking (OCSP/CRL).
- **Perfect forward secrecy (PFS)**: ephemeral key exchange — compromise of long-term keys doesn't expose past sessions.
- **Common misconfigurations**: expired certificates, weak cipher suites, missing HSTS, certificate pinning issues.

## 3. Firewalls and NGFW

- **Packet filtering**: allow/deny by IP/port/protocol — basic, fast, stateless or stateful.
- **Stateful inspection**: track connection state — more secure than stateless.
- **Application-layer filtering**: identify application (not just port) — block specific apps regardless of port.
- **NGFW features**: IDS/IPS integration, SSL inspection, URL filtering, threat intelligence feeds, user identity awareness.
- **WAF** (Web Application Firewall): HTTP-specific — OWASP Top 10 protection, virtual patching.

## 4. IDS and IPS

- **IDS** (Intrusion Detection System): monitors traffic, alerts on suspicious activity — passive, no blocking.
- **IPS** (Intrusion Prevention System): active — blocks malicious traffic inline.
- **Detection methods**: signature-based (known attacks), anomaly-based (statistical deviations), behavior-based (UEBA — user/entity behavior analytics).
- **Placement**: network taps, SPAN ports, inline for IPS.
- **Modern approaches**: NDR (Network Detection and Response) — combines IDS with forensic analysis and automated response.

## 5. DNS Security

DNS is critical infrastructure — attacks include cache poisoning, tunneling, DGA (domain generation algorithms).

- **DNSSEC**: cryptographic signing of DNS records — prevents spoofing/poisoning (adoption limited by complexity).
- **DoH/DoT**: DNS over HTTPS/TLS — encrypts DNS queries — privacy but complicates security monitoring.
- **DNS filtering**: block malicious domains at resolver — Cisco Umbrella, Cloudflare Gateway.
- **Monitoring**: DNS logs reveal C2 communications, data exfiltration patterns.

## 6. VPNs and Secure Remote Access

- **IPsec VPN**: site-to-site and remote access — encrypted tunnels.
- **SSL/TLS VPN**: web-based, easier deployment — OpenVPN, WireGuard (modern, simpler, faster).
- **Zero trust replaces VPN**: identity-based access without network-level trust — treatise below.

## 7. Zero Trust Networking

NIST SP 800-207 defines zero trust: no implicit trust based on network location.

**Core principles**:
- **Never trust, always verify**: every request authenticated and authorized.
- **Assume breach**: design for attacker already inside.
- **Least privilege**: minimal access, just-in-time elevation.
- **Microsegmentation**: fine-grained network policies.
- **Continuous evaluation**: risk signals (device posture, user behavior, threat intel) inform access decisions.

**Implementation**: Software-Defined Perimeter (SDP), identity-aware proxies, BeyondCorp (Google's model), ZTNA (Zero Trust Network Access) products — replaces VPN with identity-based access.

## 8. Network Monitoring and Detection

- **NetFlow/sFlow/IPFIX**: flow data — who talked to whom, when, how much.
- **Packet capture**: Wireshark/tcpdump for deep inspection.
- **Network TAPs/SPAN**: mirror traffic to monitoring tools.
- **SIEM integration**: network events feed centralized correlation (treatise 16).

## 9. Summary

Network security combines segmentation (zones, VLANs, microsegmentation), encryption (TLS 1.3, VPNs), perimeter controls (firewalls, WAF, IDS/IPS), DNS security, and the architectural shift to zero trust — where identity replaces network location as the trust boundary. Defense in depth applies: no single control suffices.

## 10. TLS 1.3 Handshake Deep Dive

Understanding the TLS handshake reveals what it actually protects:

**TLS 1.2 handshake** (2-RTT):
1. ClientHello: supported cipher suites, random, extensions.
2. ServerHello: chosen cipher, random, certificate.
3. ServerKeyExchange: ECDHE parameters (for PFS).
4. ServerHelloDone.
5. ClientKeyExchange: ECDHE public key.
6. ChangeCipherSpec + Finished (encrypted).
7. Server ChangeCipherSpec + Finished.

**TLS 1.3 handshake** (1-RTT, encrypted after ServerHello):
1. ClientHello: key_share (ECDHE public key), supported groups, extensions.
2. ServerHello: chosen group, key_share, **encrypted extensions** (ALPN, SNI now encrypted).
3. Encrypted handshake: Certificate, CertificateVerify, Finished — all encrypted.
4. Application data.

**Key improvements in TLS 1.3**:
- **Forward secrecy mandatory**: ephemeral ECDHE only — no RSA key transport, no static DH.
- **Faster**: 1-RTT vs 2-RTT; 0-RTT for resumed connections (with replay risk caveats).
- **Encrypted handshake**: certificate and most metadata hidden from passive observers.
- **Removed weak algorithms**: no RC4, 3DES, MD5, SHA-1, RSA key exchange, static DH.
- **Simplified**: fewer cipher suites, clearer security properties.

**What TLS protects**: confidentiality (encryption), integrity (AEAD), authenticity (certificate chain). **What it doesn't**: endpoint compromise, malicious servers with valid certs, traffic analysis (timing, size), application-layer attacks within the encrypted channel.

**Certificate validation**: chain of trust from leaf → intermediate → root CA; hostname verification (CN/SAN); revocation (OCSP stapling, CRL); CT logs (Certificate Transparency) detect misissued certs.

## 11. Firewall Architecture Patterns

Firewalls aren't just devices — they're architectural patterns:

**Packet filtering** (layer 3/4): allow/deny by IP, port, protocol. Fast but stateless — can't distinguish "response to allowed request" from "new unsolicited connection" without state tracking.

**Stateful inspection** (layer 3/4): tracks connection state — allows return traffic for established connections, blocks unsolicited inbound. The baseline for modern firewalls.

**Application-layer filtering** (layer 7): identifies the actual application (HTTP, DNS, SSH) regardless of port — can block specific apps, inspect content, enforce protocol compliance.

**NGFW (Next-Generation Firewall)**: combines traditional firewall with:
- IDS/IPS integration
- SSL/TLS inspection (decrypt, inspect, re-encrypt)
- URL filtering and web categorization
- Threat intelligence feeds (known-bad IPs, domains)
- User identity awareness (tie traffic to user, not just IP)
- Application control (allow/block specific apps)

**WAF (Web Application Firewall)**: HTTP-specific — sits in front of web apps, inspects requests for OWASP Top 10 patterns, provides virtual patching for known vulnerabilities. Deployment modes: reverse proxy, transparent bridge, cloud-based (Cloudflare, AWS WAF).

**Firewall placement patterns**:
- **Edge firewall**: perimeter — internet-facing, highest exposure.
- **Internal firewall**: between zones (DMZ ↔ internal, user ↔ server).
- **Host firewall**: on individual servers/hosts — defense in depth.
- **Cloud firewall**: security groups, NACLs, Azure NSGs — native cloud segmentation.

## 12. IDS/IPS Detection Methods

**Signature-based detection**: match traffic against known attack patterns (Snort rules, Suricata rules). Effective for known attacks, useless for zero-days and novel techniques. Fast, low false-positive.

**Anomaly-based detection**: statistical baseline of normal behavior — flag deviations. Catches unknown attacks but high false-positive rate; requires tuning period.

**Behavior-based / UEBA** (User and Entity Behavior Analytics): model typical user/entity behavior — flag unusual actions (login from new country, bulk data access at odd hours). Machine learning-driven; effective for insider threats and compromised credentials.

**Heuristic/hybrid**: combine methods — signature for known, anomaly for unknown, behavior for context.

**IDS vs. IPS**:
- **IDS** (Intrusion Detection): monitors, alerts — passive, no traffic blocking. Placement: SPAN port, network TAP.
- **IPS** (Intrusion Prevention): monitors, blocks — active, inline. Placement: between firewall and internal network, or inline with traffic path.

**Modern NDR** (Network Detection and Response): combines network monitoring with forensic analysis, threat hunting, and automated response — the evolution of IDS/IPS for cloud and hybrid environments.

## 13. DNS Security Deep Dive

DNS is critical infrastructure — attacks exploit its trust model:

**Cache poisoning**: attacker injects false DNS records into resolver cache — users directed to malicious IPs. Kaminsky attack (2008) exploited birthday-paradox randomization weakness; fixed by DNSSEC and source port randomization.

**DNS tunneling**: encode data in DNS queries/responses — bypasses firewall (DNS usually allowed outbound). Detection: unusual query volume, long subdomain names, TXT record abuse.

**DGA (Domain Generation Algorithm)**: malware generates thousands of domain names algorithmically — hard to blocklist. Detection: ML models identify DGA patterns (high entropy, consonant clusters).

**DNSSEC** (DNS Security Extensions): cryptographic signing of DNS records — RRSIG records prove authenticity. Prevents spoofing/poisoning but doesn't encrypt (anyone can still see queries).

**DoH/DoT** (DNS over HTTPS/TLS): encrypts DNS queries — privacy benefit but complicates security monitoring (can't inspect queries at network level). DoH uses HTTPS (port 443), DoT uses dedicated port 853.

**DNS filtering**: block malicious domains at resolver — Cisco Umbrella, Cloudflare Gateway, NextDNS. Works at DNS query time — before connection attempt.

**Monitoring**: DNS logs reveal C2 communications, data exfiltration, beaconing patterns — feed into SIEM for correlation.

## 14. Zero Trust Architecture Patterns

NIST SP 800-207 defines zero trust: no implicit trust based on network location.

**Core tenets**:
- **Never trust, always verify**: every request authenticated and authorized, regardless of source.
- **Assume breach**: design for attacker already inside — limit blast radius.
- **Least privilege**: minimal access, just-in-time elevation.
- **Microsegmentation**: fine-grained network policies per workload.
- **Continuous evaluation**: risk signals (device posture, user behavior, threat intel) inform access decisions in real-time.

**Implementation patterns**:

**Software-Defined Perimeter (SDP)**: "dark cloud" — services invisible until authenticated. SDP controller brokers connections; no network-level access without identity verification.

**Identity-Aware Proxy (IAP)**: Google's BeyondCorp model — every request authenticated via IdP, authorized via policy, proxied to backend. No VPN, no network trust.

**ZTNA (Zero Trust Network Access)**: commercial products (Zscaler, Palo Alto Prisma, Cloudflare Access) — replace VPN with identity-based access. User → IdP auth → policy check → proxied connection to specific app.

**mTLS everywhere**: mutual TLS between services — both client and server authenticate with certificates. Service mesh (Istio, Linkerd) automates certificate management.

**Policy engine**: centralized policy decision point evaluates signals — user identity, device posture, location, time, threat intel — and grants/denies access dynamically.

## 15. Network Monitoring and Detection

**Flow data** (NetFlow, sFlow, IPFIX): who talked to whom, when, how much — metadata without payload. Baseline for anomaly detection, capacity planning, security monitoring.

**Packet capture**: Wireshark, tcpdump — deep inspection for forensics, troubleshooting, attack analysis. Requires SPAN port or TAP for visibility.

**SIEM integration**: network events (firewall logs, DNS queries, IDS alerts, NetFlow anomalies) feed centralized correlation — detect multi-stage attacks spanning multiple systems.

**Threat hunting**: proactive search for indicators of compromise — query NetFlow for unusual connections, DNS for DGA patterns, TLS for certificate anomalies.

**Deception technology**: honeypots, honeytokens — fake services/credentials that alert when touched. Low false-positive, high signal.

## 16. Exercises

1. **TLS analysis**: Capture a TLS 1.3 handshake with Wireshark. Identify ClientHello, ServerHello, encrypted extensions, and the certificate exchange. What's visible vs. encrypted?
2. **Firewall design**: Design firewall rules for a three-tier web app (web → app → database). What's allowed between tiers? What about internet → web?
3. **IDS tuning**: Your IDS generates 500 alerts/day, 95% false positives. How do you tune? What's your acceptable false-positive rate?
4. **DNS investigation**: You see DNS queries to `a3f9k2.example.com`, `b7x2m1.example.com`, `c9p4q8.example.com` — all TXT records, ~1000/hour. What's happening? How do you respond?
5. **Zero trust design**: Your company has 500 users, 50 apps, hybrid cloud/on-prem. Design a zero-trust architecture — what components, what policies, what migration path?

## 17. Further Reading

- NIST SP 800-41 — Guidelines on Firewalls and Firewall Policy.
- RFC 8446 — TLS 1.3 specification.
- NIST SP 800-207 — Zero Trust Architecture.
- "Network Security: Private Communication in a Public World" by Kaufman, Perlman, Speciner.
- CIS Controls v8 — network security controls.
- MITRE ATT&CK — network-related techniques for detection engineering.
- "The Web Application Hacker's Handbook" — network-layer attack perspective.

## 18. Network Protocol Security Analysis

Understanding protocol-level vulnerabilities reveals attack vectors invisible at application layer.

**TCP/IP stack attacks**:
- **SYN flood**: exhaust connection table with half-open connections — mitigated by SYN cookies, rate limiting.
- **TCP hijacking**: predict sequence numbers, inject packets — mitigated by TCP timestamps, ISN randomization.
- **IP spoofing**: forge source IP — mitigated by ingress filtering (BCP38), uRPF.
- **ICMP attacks**: Smurf (amplified ping), ICMP redirect — mitigated by rate limiting, filtering.

**ARP attacks**: ARP spoofing/poisoning — attacker associates their MAC with victim's IP, intercepts traffic. Mitigated by dynamic ARP inspection (DAI), static ARP entries, 802.1X.

**VLAN hopping**: attacker jumps between VLANs via double-tagging (802.1Q) or switch spoofing — mitigated by native VLAN separation, port security, private VLANs.

**STP attacks**: Spanning Tree Protocol manipulation — attacker becomes root bridge, intercepts traffic. Mitigated by BPDU guard, root guard, loop guard.

**DHCP attacks**: rogue DHCP server gives malicious gateway/DNS — mitigated by DHCP snooping, Option 82, port security.

**Wireless attacks**: evil twin (fake AP), deauth attacks, KRACK ( WPA2 key reinstallation), FragAttacks — covered in treatise 18.

## 19. Encrypted Traffic Analysis

TLS encryption hides content but not metadata — traffic analysis remains possible:

**What TLS hides**: payload content, URLs (mostly — SNI leaks hostname unless ECH), headers.

**What TLS reveals**: destination IP, port, timing, packet sizes, connection patterns, certificate details, SNI (unless encrypted). Traffic analysis can infer: which services used, when, how much data, communication patterns.

**Encrypted Client Hello (ECH)**: emerging extension encrypts SNI — prevents hostname leakage to network observers. Deployment ongoing.

**Traffic analysis techniques**:
- **Flow analysis**: NetFlow metadata reveals communication patterns — who talks to whom, when, how much.
- **Timing analysis**: infer actions from request/response timing — "user logged in" vs. "user browsed."
- **Size analysis**: infer content from packet sizes — video streaming vs. file download vs. web browsing.
- **Certificate transparency**: CT logs publicly list all issued certificates — reveals internal domains, subdomains.

**Defenses**: traffic padding (constant-size packets), cover traffic (dummy connections), onion routing (Tor), ECH for SNI, padding at application layer.

## 20. Network Segmentation Patterns

**Perimeter segmentation**: DMZ for public services, internal zones for different trust levels.

**Microsegmentation**: host-to-host or workload-to-workload policies — zero trust applied to network. Tools: VMware NSX, Illumio, Guardicore, cloud-native security groups.

**Air gap**: physical isolation — strongest but erodes through supply chain, maintenance access, human couriers.

**Data diodes**: one-way network devices — data can flow out but not in. Used for high-security environments (nuclear, defense).

**Jump boxes/bastion hosts**: hardened gateway for admin access — all admin traffic flows through monitored jump box.

**Screened subnet**: dual-firewall architecture — outer firewall (less restrictive), DMZ, inner firewall (more restrictive) — defense in depth.

## 21. Incident Response at Network Layer

Network incidents require specific response capabilities:

**Detection**: IDS/IPS alerts, NetFlow anomalies, DNS anomalies, TLS certificate anomalies, user reports.

**Containment**: isolate affected hosts (network quarantine), block C2 domains/IPs, sinkhole malicious traffic, disable compromised accounts.

**Eradication**: remove malware, patch vulnerabilities, close attack vectors.

**Recovery**: restore from clean backups, monitor for reinfection, validate controls.

**Forensics**: packet captures (PCAP), NetFlow records, firewall logs, DNS logs — reconstruct attack timeline, identify patient zero, determine scope.

**Lessons learned**: update firewall rules, segmentation policies, detection signatures — feed back into threat model.

## 22. Exercises (Continued)

6. **Protocol attack**: Research and explain one protocol-level attack (e.g., ARP spoofing, DHCP starvation, STP manipulation). How do you detect and prevent it?
7. **Traffic analysis**: Given NetFlow data showing connections to unusual destinations at unusual times, how do you investigate? What additional data do you need?
8. **Segmentation design**: Design network segmentation for a company with public web app, internal ERP, developer environments, and executive laptops. What zones, what firewalls?
9. **Encrypted traffic**: Your DLP can't inspect TLS traffic. How do you balance security monitoring vs. privacy? What are the options?
10. **Incident response**: Your IDS alerts on C2 beaconing to known malware domain. Walk through the response — detection, containment, eradication, recovery.

## 23. Emerging Network Security Technologies

**SASE** (Secure Access Service Edge): converged network + security — combines SD-WAN, SWG (Secure Web Gateway), CASB (Cloud Access Security Broker), ZTNA into single cloud service. Replaces traditional VPN + firewall + proxy stack.

**SSE** (Security Service Edge): SASE without the WAN optimization component — pure security services (SWG, CASB, ZTNA) delivered from cloud.

**eBPF-based security**: extended Berkeley Packet Filter enables kernel-level observability and enforcement without kernel modules — tools like Cilium, Tetragon, Falco use eBPF for network policy, runtime security, threat detection. Low overhead, programmable.

**Quantum-safe networking**: post-quantum key exchange (Kyber, Dilithium) protects against harvest-now-decrypt-later attacks — adversaries recording encrypted traffic today to decrypt when quantum computers arrive. Hybrid classical+quantum TLS deployments underway.

**Confidential computing**: hardware-based trusted execution environments (Intel TDX, AMD SEV-SNP, ARM CCA) — encrypt VM memory, attest to remote parties. Enables processing sensitive data in untrusted cloud environments.

## 24. Network Security Metrics

Measure network security effectiveness:

- **Mean time to detect** (MTTD): time from intrusion to detection — target: <24 hours for critical.
- **Mean time to respond** (MTTR): time from detection to containment — target: <4 hours.
- **Firewall rule coverage**: % of traffic inspected by NGFW vs. bypassed.
- **TLS adoption**: % of traffic encrypted, % using TLS 1.3, certificate expiry monitoring.
- **Vulnerability exposure**: internet-facing services with known CVEs — target: 0 critical.
- **DNS security**: DNSSEC validation rate, malicious domain block rate, DNS tunneling detection.
- **Microsegmentation coverage**: % of workloads with explicit network policies.
- **Zero trust maturity**: % of access via ZTNA vs. VPN, MFA coverage, device posture enforcement.

These metrics feed the security operations center dashboard — trends matter more than point-in-time values. Improving MTTD and MTTR indicates detection and response capability; declining exposed vulnerabilities indicates patching effectiveness; rising zero trust adoption indicates architectural maturity.
