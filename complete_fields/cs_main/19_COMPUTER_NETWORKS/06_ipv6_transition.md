---
id: net-006
title: "IPv6: The 128-Bit Address Space, Neighbor Discovery, and Transition Mechanisms"
domain: computer_networks
subdomain: network_layer
abstract: "IPv6 as specified in RFC 8200: 128-bit addressing, hexadecimal notation and prefix structure, elimination of NAT, stateless and DHCPv6 autoconfiguration, Neighbor Discovery Protocol, ICMPv6, extension headers, and coexistence mechanisms (dual-stack, tunneling, NAT64/DNS64)."
keywords: [IPv6, RFC 8200, Neighbor Discovery, SLAAC, DHCPv6, ICMPv6, dual-stack, NAT64, 6to4, Teredo, transition]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["RFC 8200, Internet Protocol, Version 6 (IPv6) Specification", "RFC 4861, Neighbor Discovery for IP version 6 (IPv6)", "RFC 4862, IPv6 Stateless Address Autoconfiguration", "RFC 8415, DHCP for IPv6 (DHCPv6)", "RFC 6052/6146, IPv6 Addressing of IPv4/IPv6 Translators and DNS64/NAT64", "RFC 2460 obsoleted by RFC 8200"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/06_ipv6_transition.md
document_type: document
last_reviewed: 2026-11-25
---

# IPv6






## 1. Why IPv6 exists

IPv4's 32-bit space (~4.3 billion addresses) is exhausted; IPv6 (RFC 8200, obsoleting RFC 2460) defines 128-bit addresses — ~3.4×10^38, enough for ~5×10^28 addresses per person on Earth. IPv6 was standardized in 1998 and deployment has been gradual: dual-stack and translation coexist with native IPv6, which now carries a substantial and growing share of global traffic (Google/Cloudflare IPv6 adoption statistics have shown majority-IPv6 client bases in some networks since ~2020).

## 2. Address structure and notation

128 bits = 8 groups of 16 bits, written as hexadecimal separated by colons:

`2001:0db8:85a3:0000:0000:8a2e:0370:7334`

Compression rules:

- Leading zeros in each group may be omitted (`2001:db8:...`).
- One run of zero groups collapses to `::` (`2001:db8:85a3::8a2e:370:7334`); only one `::` per address.
- IPv4-mapped/compatible forms exist (`::ffff:192.0.2.1`); IPv4-embedded forms used by translators.

Address types:

- **Unicast** — single interface; scope can be link-local, unique-local, or global.
- **Anycast** — delivered to the nearest member of a group (used by DNS root servers, CDNs).
- **Multicast** — group delivery; replaces broadcast entirely. Well-known groups: `ff02::1` all-nodes, `ff02::2` all-routers.

Global unicast addresses are typically `2000::/3`. The current allocation model (RFC 6177, RFC 6177/RFC 4291 lineage) gives end sites a /48 or /56 prefix — effectively unlimited subnetting.

Special ranges: `::1/128` loopback, `fe80::/10` link-local, `fc00::/7` unique-local (RFC 4193, the IPv6 analog of RFC 1918), `ff00::/8` multicast, `2001:db8::/32` documentation.

## 3. Header simplifications

IPv6 fixed a 40-byte base header with a streamlined field set:

- Removed: header checksum (now handled end-to-end by upper layers — TCP/UDP checksums are mandatory in IPv6), fragmentation fields, options.
- Added: 128-bit addresses, flow label (20 bits for QoS/ECMP hashing without deep parsing), hop limit.
- **Extension headers** carry optional features in a chain: Hop-by-Hop Options, Routing, Fragment, Destination Options, AH/ESP (IPsec), Mobility. Routers skip non-fragment extension headers quickly; only the Hop-by-Hop header must be examined by every router — a deliberate performance choice.

Fragmentation was removed from routers: hosts fragment or, preferably, use Path MTU Discovery with Packetization Layer PMTUD (RFC 8201). Oversized packets are dropped, not fragmented, in transit.

## 4. Address autoconfiguration

IPv6 eliminates DHCP as the only mechanism:

### 4.1 SLAAC (RFC 4862)

Routers advertise their prefix in **Router Advertisements** (ICMPv6 type 134). Hosts combine the advertised prefix with their interface identifier (derived from MAC via modified EUI-64, or a random identifier per RFC 8981 for privacy) to form a global address — no server needed. The **Router Solicitation** message prompts immediate advertisements. SLAAC also provides default-router and DNS-server information via RDNSS options (RFC 8106).

### 4.2 DHCPv6 (RFC 8415)

For cases SLAAC can't handle — stateful address assignment, prefix delegation for routers, arbitrary options — DHCPv6 operates over UDP 546/547 with multicast. **Prefix Delegation** lets an ISP delegate a /56 or /48 to a customer router, which then SLAACs its own LANs — this is how residential IPv6 works.

### 4.3 Privacy extensions (RFC 8981)

Temporary random addresses rotate periodically to prevent tracking via stable interface identifiers; stable-privacy addresses (RFC 7217) balance privacy and reachability.

## 5. Neighbor Discovery Protocol (RFC 4861)

NDP replaces ARP and adds router discovery, all via ICMPv6 multicast:

- **Neighbor Solicitation/Advertisement**: address resolution (IPv6's ARP).
- **Router Solicitation/Advertisement**: default router discovery and prefix advertisement.
- **Redirect**: informs hosts of better first-hop routers.
- **Duplicate Address Detection (DAD)**: a node joining a network verifies its tentative address is unused before activating it — an improvement over IPv4 where duplicate addresses cause subtle failures.

NDP requires link-local addresses (`fe80::/10`) on every interface — assigned automatically from the interface identifier.

## 6. ICMPv6

ICMPv6 (RFC 4443) is integral to IPv6, not optional: it carries NDP, PMTUD, echo (ping), and error reporting. Unlike IPv4, ICMPv6 messages cannot be freely filtered without breaking the protocol — a common operational mistake that causes "IPv6 works until it doesn't."

## 7. Transition and coexistence

Native IPv6 deployment coexists with IPv4 via:

- **Dual-stack**: hosts and networks run both protocols; applications choose (Happy Eyeballs, RFC 8305, races IPv6 and IPv4 connections to avoid v6-only stalls).
- **6to4/Teredo**: tunneling mechanisms embedding IPv4 in IPv6 (largely deprecated — 6to4 anycast relay `192.88.99.1` was withdrawn in RFC 7526).
- **NAT64 + DNS64** (RFC 6146/6052/6147): translates IPv6 packets to IPv4 at a stateful translator, letting v6-only clients reach v4-only servers — common in mobile networks.
- **464XLAT** (RFC 6877): combines NAT64 with a local translation layer for v6-only mobile clients.
- **DS-Lite** (RFC 6333): ISP-side IPv4-over-IPv6 tunneling to share IPv4 addresses.

## 8. Security properties

- Vast address space makes scanning impractical (security through obscurity is weak but real — IPv6 hosts aren't found by sequential scans; attackers use the same discovery mechanisms defenders do).
- IPsec was designed into IPv6 (extension headers for AH/ESP) though deployment is optional.
- NDP is secured by SEND (RFC 3971, cryptographic address ownership) — rarely deployed; NDP spoofing remains a risk analogous to ARP spoofing.
- Extension-header-based attacks (fragmentation, routing-header abuse — e.g., the 2020 IPv6 routing-header DoS, CVE-2020-16898 on Windows) led to filtering best practices (RFC 9099).

## 9. IPv6 addressing architecture in practice

Real IPv6 deployments reveal patterns worth understanding:

- **Global unicast `2000::/3`**: the only globally routable unicast space. RIRs allocate `/32` to LIRs (large ISPs), who delegate `/48` or `/56` to customers — customers then subnet freely within their allocation.
- **Link-local `fe80::/10`**: every interface has one automatically — used for NDP, routing protocols, and as a fallback. Link-local addresses are not routable beyond the link but appear in every packet capture.
- **Unique-local `fc00::/7`**: private addressing analogous to RFC 1918 — for internal networks that don't need global reachability.
- **Multicast `ff00::/8`**: replaces broadcast — well-known groups (`ff02::1` all nodes, `ff02::2` all routers) plus application-specific groups.

A typical host has multiple addresses: link-local (always), SLAAC global (from router advertisements), DHCPv6-assigned, and temporary privacy addresses (RFC 8981) that rotate for tracking resistance.

## 10. IPv6 transition status

As of the mid-2020s, IPv6 adoption varies dramatically by region and network type: mobile networks and some ISPs have high IPv6 client penetration (Google's IPv6 statistics show majority-v6 in some countries), while many enterprise networks remain IPv4-only. The transition is a decades-long process — dual-stack will likely persist for years. Operational implications: every network needs both protocols working correctly, and "IPv6 broken" is a common source of subtle failures (ICMPv6 filtered, SLAAC misconfigured, DNS returning unreachable v6 addresses).

## 11. Operational realities

IPv6 changes several debugging habits: no broadcast (use multicast captures), link-local addresses in every capture, larger headers affecting MTU-sensitive protocols, and different firewall rule syntax. Misconfigured IPv6 — especially filtering ICMPv6 — is a leading cause of partial connectivity failures in dual-stack networks.

## 12. IPv6 security considerations

IPv6 changes the security landscape:

- **Address scanning**: vast address space makes sequential scanning impractical — but attackers use the same discovery mechanisms (NDP, DNS, certificate transparency logs).
- **NDP spoofing**: neighbor discovery is vulnerable to spoofing — SEND (RFC 3971) provides cryptographic protection but is rarely deployed.
- **Extension header attacks**: routing headers, fragment headers, hop-by-hop options — attack surface; filtering best practices in RFC 9099.
- **ICMPv6 filtering**: must be done carefully — blocking required types breaks the protocol.
- **Privacy addresses**: temporary addresses (RFC 8981) complicate tracking but also complicate legitimate monitoring.

## 13. Summary

IPv6 fixes IPv4's address exhaustion with a 128-bit space, simplifies the header, removes NAT dependence, and builds autoconfiguration and neighbor discovery into the protocol. Its transition is a decades-long dual-stack project; understanding SLAAC, NDP, and translation mechanisms is essential for operating modern networks where IPv6 and IPv4 coexist everywhere.

## 14. The IPv6 header in detail

The IPv6 header is fixed at 40 bytes — no options field, no checksum, no fragmentation by routers:

- **Version (4b)**: always 6.
- **Traffic Class (8b)**: QoS/DSCP markings (formerly TOS).
- **Flow Label (20b)**: identifies flows for ECMP hashing and QoS without parsing upper layers — a feature IPv4 lacked.
- **Payload Length (16b)**: excludes the 40-byte header; jumbograms use a hop-by-hop option.
- **Next Header (8b)**: like IPv4's protocol field — 6=TCP, 17=UDP, 58=ICMPv6, 0=hop-by-hop options, 43=routing, 44=fragment, 51=AH, 50=ESP, 59=no next header.
- **Hop Limit (8b)**: replaces TTL.
- **Source/Destination (128b each)**.

Extension headers chain off Next Header: hop-by-hop options (must be examined by every router), routing header (source routing — largely deprecated for security), fragment header, AH/ESP for IPsec, destination options. The fixed header shrinks router work; the chain adds flexibility but also attack surface (fragmentation and routing-header abuse are why RFC 9099 documents filtering best practices).

## 15. Neighbor Discovery and SLAAC mechanics

NDP replaces ARP and adds router discovery — all via ICMPv6:

- **Router Solicitation/Advertisement**: hosts discover routers; RAs carry prefix information, MTU, and flags.
- **Neighbor Solicitation/Advertisement**: address resolution (replaces ARP) using solicited-node multicast groups — each IPv6 address maps to a deterministic multicast MAC, so resolution traffic doesn't flood the LAN.
- **Redirect**: routers inform hosts of better first hops.
- **Duplicate Address Detection (DAD)**: a node tentatively configures an address, sends NS for it; any answer means conflict.

**SLAAC** (RFC 4862): hosts autoconfigure a /64 interface identifier — either EUI-64 derived from the MAC (with U/L bit flipped) or a random 64-bit value per RFC 8981 (privacy extensions, now default-on). Combined with the /64 prefix from the RA, the host is fully configured with no DHCP server — though DHCPv6 is still used for DNS search domains and non-address options.

## 16. IPv6 addressing architecture

IPv6's 128-bit space is organized deliberately:

- **Global unicast 2000::/3**: the routable Internet space. Allocations follow RIR policy: /32 to RIRs/large holders, /48 typically to sites (a /48 gives 65,536 /64 subnets — deliberately generous).
- **Unique Local Addresses fc00::/7**: private addressing, roughly analogous to RFC 1918 but with a global-ID design reducing collision risk.
- **Link-local fe80::/10**: every interface auto-configures one; mandatory for NDP and often sufficient for single-link networks.
- **Multicast ff00::/8**: replaces broadcast entirely — scoped multicast (interface, link, site, global) with well-known groups (all-nodes ff02::1, all-routers ff02::2, solicited-node derived from unicast address).
- **Anycast**: any unicast address can be announced from multiple locations — same trick as IPv4 but integral to the design (DNS root, CDN).

Notably absent: broadcast. IPv6 eliminated the broadcast storm failure mode entirely — a quiet architectural improvement with real operational consequences.

## 17. The transition toolkit, concretely

Dual-stack is the default: run IPv4 and IPv6 side by side, prefer IPv6 when available (Happy Eyeballs, RFC 8305, races both stacks with ~250ms stagger to avoid slow-IPv6 fallback delays). When dual-stack isn't possible:

- **NAT64 + DNS64** (RFC 6052/6147): synthesizes IPv6 addresses embedding IPv4 literals; a NAT64 translator forwards to IPv4-only servers. Lets IPv6-only clients reach IPv4-only content — the mechanism that makes IPv6-only mobile networks viable.
- **464XLAT** (RFC 6877): combines CLAT (customer-side translator on the device) with NAT64 for end-to-end IPv6 on IPv4-only access networks.
- **MAP-T / MAP-E** (RFC 7597/8519): stateless translation mapping IPv4 ports into IPv6 address space — used by some ISPs and 464XLAT deployments.
- **Teredo/6to4** (RFC 4380/3056): legacy tunneling mechanisms — largely deprecated, lingering in old gear.

The operational reality: content providers are ~100% dual-stacked, access networks are increasingly IPv6-preferred, and the transition tail is long — expect IPv4 to remain load-bearing for decades.

## 18. SLAAC in action: a complete autoconfiguration sequence

When a dual-stack laptop joins a network, the sequence is deterministic:

1. **Link-local address**: the interface derives `fe80::` + a 64-bit identifier (EUI-64 from MAC, or random per RFC 8981) immediately — no external input needed. This address alone is enough for NDP on the link.
2. **Router Solicitation**: the host multicasts an RS (`ff02::2`, all-routers) asking "any routers here?"
3. **Router Advertisement**: each router replies with an RA containing its link-local address, MTU, hop-limit suggestion, the /64 (or longer) prefix being advertised, flags (M/O bits for managed/other-stateful config, the default-router lifetime), and optionally RDNSS DNS server addresses.
4. **Global address**: the host combines the advertised prefix with its interface identifier to form e.g. `2001:db8:1:2::a:b:c:d`. If the A flag (autonomous) is set in the RA, the address is configured immediately.
5. **Duplicate Address Detection**: before using the tentative address, the host sends a Neighbor Solicitation for it; silence means it's unique and the address goes live. A response means conflict — the host typically retries with a new random identifier.
6. **Default route**: the router's link-local address becomes the default gateway.

DHCPv6 enters only when the RA sets the M or O flags — for DNS search domains, other configuration, or stateful address assignment. This is why IPv6 "just works" on most networks: the router advertisement carries everything a host needs, and no DHCP server must exist.

## 19. Parsing IPv6 addresses: worked examples

Notation fluency is the IPv6 debugging skill equivalent of subnetting for IPv4:

- `2001:0db8:0000:0000:0000:ff00:0042:8329` → `2001:db8::ff00:42:8329` (leading zeros stripped, single `::` for the zero run).
- `fe80::1ff:fe23:4567:890a` — note `fe80::/10` link-local; this is a typical interface address derived via EUI-64 (`ff:fe` inserted in the MAC's middle, U/L bit flipped).
- `::ffff:192.0.2.1` — IPv4-mapped IPv6 address: the last 32 bits carry an IPv4 address; used by dual-stack sockets.
- `2001:db8::/32` — documentation prefix (never route); `fc00::/7` unique-local; `ff02::1` all-nodes link-scope multicast.

Common mistakes: using two `::` in one address (illegal — ambiguous), forgetting that `::` compresses *at least one* group, and assuming link-local addresses are globally reachable (they are not — scope is link only).

## 20. Extension-header attack surface and filtering practice

RFC 9099 codifies operational filtering for IPv6 extension headers because they have been repeatedly abused:

- **Routing header (type 0)**: source routing — deprecated by RFC 5095 after the 2007 demonstration that it could be used for DoS amplification and traffic redirection. Modern stacks drop type-0 routing headers.
- **Fragment header**: needed for legitimate fragmentation (though end-to-end fragmentation is discouraged), it enables fragment-based evasion of firewalls and the 2020 CVE-2020-16898 Windows IPv6 DoS via crafted fragment chains. Filtering policy: allow only what's needed, enforce minimum fragment sizes.
- **Hop-by-hop options**: must be processed by every router — a cheap DoS vector if abused (e.g., jumbo payload options forcing extra parsing). Rate-limiting and dropping unknown options are standard.
- **Destination options / AH / ESP**: order matters — upper-layer headers must appear in a canonical order (RFC 8200 §4); out-of-order chains are a known evasion technique.

The operational rule: IPv6 extension headers make header parsing non-constant-time and order-dependent — firewalls must parse them to enforce policy, which is both a performance cost and an attack surface.

## 21. Exercises and further reading

**Exercises**

1. Write `2001:db8:0:0:1:0:0:1` in fully compressed form, and expand `2001:db8::1:2:3` to all eight groups.
2. A host receives RA flag M=0, O=1. What does it configure via SLAAC vs DHCPv6?
3. Explain why IPv6 eliminated the broadcast address and what multicast group replaces "all hosts on this link."
4. An ICMPv6-unreachable message never arrives at a v6-only host behind a stateful firewall. Which NDP or PMTUD function likely breaks?
5. Compare NAT64's synthesized address format (`::ffff:0:0/96`-style embedding per RFC 6052) with IPv4-mapped `::ffff/96` addresses — why do they differ?
6. Happy Eyeballs races IPv6 and IPv4 with a ~250 ms stagger. Explain what failure it prevents and what cost it accepts.

**Further reading**

- RFC 8200 (IPv6 core), RFC 4861/4862 (NDP/SLAAC), RFC 8415 (DHCPv6), RFC 6052/6146/6147 (NAT64/DNS64), RFC 6877 (464XLAT), RFC 8305 (Happy Eyeballs), RFC 9099 (extension-header filtering).
- Kurose & Ross, *Computer Networking: A Top-Down Approach* — IPv6 chapter for an accessible treatment.
- RIPE/APNIC IPv6 deployment statistics for current adoption data.

## 22. DHCPv6 in detail: stateful, stateless, and prefix delegation

DHCPv6 (RFC 8415) differs from DHCPv4 in three important ways. First, it uses UDP ports 546 (client) and 547 (server) with multicast — clients don't broadcast, they join the `ff02::1:2` all-DHCP-servers group. Second, address assignment is optional: SLAAC can handle addressing while DHCPv6 supplies only "other" configuration (DNS search domains, domain search lists, NTP servers, custom options) — the O flag in RAs controls this, and most residential deployments use O=1 with M=0. Third, **prefix delegation** is a first-class feature: an ISP's DHCPv6-PD server delegates a /56 or /48 to a customer router, which then uses SLAAC on its own LANs — this is how a single WAN connection serves an entire site's IPv6 addressing hierarchy without manual configuration.

The relay mechanism matters at scale: DHCPv6 relays (on routers) forward client messages between the local link and the DHCP server, using hop-count and interface-ID fields to identify the originating link — analogous to DHCPv4 relay agents but standardized in the protocol rather than being vendor-specific.

## 23. IPv6 multicast scoping and address structure

IPv6 multicast addresses encode scope in the flags/scope nibbles of `ff0s::/16`-style addresses:

- **Interface-local (1)**: `ff01::` — only this interface.
- **Link-local (2)**: `ff02::` — all nodes/routers on the link — used by NDP, MLD, and most local control traffic.
- **Site-local (5)**: `ff05::` — within a site boundary.
- **Organization/global (8/e)**: `ff08::`/`ff0e::` — wider scopes.

Well-known assignments include `ff02::1` (all nodes), `ff02::2` (all routers), `ff02::1:ffXX:XXXX` (solicited-node multicast for NDP — each unicast address maps to a deterministic multicast group, so neighbor resolution traffic doesn't flood unrelated hosts). This solicited-node mechanism is a quiet but significant efficiency win over IPv4's broadcast ARP: resolution traffic is delivered only to hosts that might own the address, not every device on the LAN.

## 24. IPv6 and the application developer's perspective

For developers, IPv6 changes a few practical assumptions. Socket APIs abstract most differences — `AF_INET6` sockets accept IPv6 addresses, and dual-stack systems often expose IPv4-mapped IPv6 addresses (`::ffff:x.x.x.x`) so a single socket family can handle both. The real gotchas are in address handling code: assuming dotted-quad format, hardcoding IPv4 literals, or mis-parsing the compressed `::` notation. DNS is usually the smoothest path — applications that resolve hostnames get whatever address family the network prefers, and Happy Eyeballs-style connection racing handles fallback. The takeaway for practitioners: IPv6 punishes assumptions about address format and reachability more than it changes programming models — the protocol's complexity lives in the network, not the application.
