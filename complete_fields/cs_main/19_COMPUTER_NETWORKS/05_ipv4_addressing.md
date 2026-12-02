---
id: net-005
title: "IPv4 Addressing: Address Classes, Subnetting, CIDR, and NAT"
domain: computer_networks
subdomain: network_layer
abstract: "IPv4 addressing in depth: the 32-bit address structure, historical classful addressing, subnetting and CIDR (RFC 4632), private address ranges (RFC 1918), NAT mechanics, DHCP integration, and why IPv4 exhaustion drove IPv6 adoption."
keywords: [IPv4, CIDR, subnetting, NAT, RFC 1918, RFC 4632, private addresses, address exhaustion, DHCP]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["RFC 791, Internet Protocol (IPv4)", "RFC 1518/1519, Classless Inter-Domain Routing", "RFC 4632, Classless Inter-domain Routing (CIDR): The Internet Address Assignment and Aggregation Plan", "RFC 1918, Address Allocation for Private Internets", "RFC 3022, Traditional IP Network Address Translator (Traditional NAT)"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/05_ipv4_addressing.md
document_type: document
last_reviewed: 2026-11-25
---

# IPv4 Addressing

## 1. The 32-bit address

IPv4 (RFC 791) addresses are 32-bit integers, conventionally written as four decimal octets (dotted-quad): `192.168.1.10` = 0xC0A8010A. The address identifies an interface, not a host — a multi-homed host has multiple addresses. Two special addresses matter: the **network address** (all host bits zero) and the **broadcast address** (all host bits one) in each subnet.

## 2. Historical classful addressing

The original scheme divided space into classes by the first bits:

| Class | First octet range | Network bits | Host bits | Purpose |
|---|---|---|---|---|
| A | 0–127 | 8 | 24 | Large networks |
| B | 128–191 | 16 | 16 | Medium |
| C | 192–223 | 24 | 8 | Small |
| D | 224–239 | multicast | — | Group addressing |
| E | 240–255 | reserved | — | Experimental |

Classful addressing wasted enormous space — a class B network with 200 hosts wasted 65,000 addresses. It was replaced by **CIDR (RFC 1518/1519, refined in RFC 4632)**, which decouples the prefix length from address class.

## 3. CIDR and subnetting

CIDR notation appends the prefix length: `10.1.2.0/24` means the first 24 bits are the network prefix; the remaining 8 bits address hosts (256 addresses, 254 usable). Prefixes can be any length 0–32:

- /8 → 16.7M addresses
- /16 → 65,536
- /24 → 256 (typical LAN subnet)
- /30 → 4 addresses (point-to-point links, 2 usable)
- /32 → single host (used for loopbacks and host routes)

Subnetting divides an allocated block into smaller prefixes; supernetting aggregates adjacent blocks into a single advertised prefix (route summarization), essential for keeping the global BGP table manageable.

VLSM (variable-length subnet masking) allows subnets of different sizes within an allocation — efficient but operationally complex; modern practice favors consistent sizing.

### 3.1 Private and reserved ranges (RFC 1918, RFC 6890)

- `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` — RFC 1918 private, non-routable on the Internet.
- `127.0.0.0/8` — loopback (127.0.0.1).
- `169.254.0.0/16` — link-local (APIPA fallback).
- `0.0.0.0/8` "this network," `100.64.0.0/10` CGNAT shared space (RFC 6598), `192.0.0.0/24` IETF protocol assignments, `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` documentation ranges (TEST-NET-1/2/3), `224.0.0.0/4` multicast, `240.0.0.0/4` reserved.

## 4. How hosts use addresses

A host compares its IP and subnet mask (or prefix length) to the destination to decide: same subnet → send directly (resolve MAC via ARP); different subnet → send to the default gateway. The gateway routes onward. DHCP typically provides address, mask, gateway, DNS server, and lease time (see the DNS/DHCP treatise).

## 5. NAT: Network Address Translation

Because RFC 1918 space is unrouteable globally and IPv4 addresses are scarce, **NAT (RFC 3022)** maps private addresses to public ones at a border device:

- **SNAT/masquerade**: outbound connections rewrite source IP/port to the NAT's public address; replies are translated back. Port numbers multiplex thousands of flows through one public IP.
- **DNAT/port forwarding**: inbound connections to a public IP:port are rewritten to a private host — how home routers expose services.
- **PAT (port address translation)**: the common home-router case — many private hosts share one public IP via unique port mappings.

NAT violates end-to-end connectivity: it breaks protocols embedding IP addresses (FTP active mode, some SIP, IPsec without NAT-T), complicates logging, and prevents inbound connections unless explicitly forwarded. Carrier-grade NAT (CGNAT, RFC 6598 shared space + NAT444) extends the same trick at ISP scale.

## 6. IPv4 exhaustion and the address economy

IANA allocated the last /8 blocks in 2011; RIRs exhausted free IPv4 by ~2019–2021. The response: IPv6 deployment, CGNAT, and a market for leased IPv4 addresses. Techniques that slowed exhaustion: CIDR aggregation, DHCP address reuse, NAT, and decommissioning of classful waste.

## 7. Fragmentation (and why it is dying)

IPv4 routers may fragment oversized packets (DF bit controls whether fragmentation is permitted); receivers reassemble. Path MTU Discovery (RFC 1191) probes the path's MTU using ICMP "Fragmentation Needed" messages — but ICMP filtering breaks PMTUD, causing black-holed large packets (the classic "small requests work, large uploads hang" symptom). IPv6 removed router-side fragmentation entirely (end hosts fragment; routers drop oversized packets), making PMTUD failure more visible — handled by Packetization Layer Path MTU Discovery (PLPMTUD, RFC 8201) using probe packets rather than ICMP.

## 8. Subnetting worked examples

Subnetting is best understood through examples. Given `192.168.0.0/24` (256 addresses):

- **/25 split**: `192.168.0.0/25` (0–127) and `192.168.0.128/25` (128–255) — two subnets of 128 addresses each (126 usable hosts each).
- **/26 quarters**: four subnets of 64 addresses (62 usable each).
- **/30 point-to-point**: `192.168.0.0/30` gives addresses .0 (network), .1, .2 (usable), .3 (broadcast) — the standard for router-to-router links.
- **/31 point-to-point (RFC 3021)**: both addresses usable on point-to-point links — no broadcast needed. Used in modern point-to-point design.
- **/32 loopback**: `127.0.0.1/32` — host route to self.

The subnet mask in dotted-quad (`255.255.255.0`) is the bitwise complement of the prefix length; modern systems use CIDR notation (`/24`) which is unambiguous.

## 9. DHCP and address lifecycle

IPv4 addresses are not permanent — DHCP manages their lifecycle:

1. **Allocation**: server assigns an address from its pool with a lease time.
2. **Renewal**: client contacts the leasing server at T1 (50% of lease) — unicast DHCPREQUEST; server extends lease.
3. **Rebinding**: if renewal fails, client broadcasts at T2 (87.5%) to any server.
4. **Expiration**: if no renewal, address returns to pool — another client can get it.

Short leases (minutes) suit dynamic environments (guest Wi-Fi); long leases (days) suit stable infrastructure. Static IPs bypass DHCP entirely but lose centralized management — a trade-off between control and convenience.

## 10. IPv4 security considerations

- RFC 1918 addresses are trivially spoofable on the Internet; ingress filtering (BCP 38 / RFC 2827) drops packets with impossible source addresses.
- Bogon filtering drops traffic from unallocated/reserved ranges.
- IP options, source routing, and loose/strict source-route are largely disabled — historical attack vectors.

## 11. IPv4 in the post-exhaustion era

IPv4 exhaustion has created a secondary market and new techniques:

- **Address leasing**: organizations lease IPv4 blocks from holders — prices have risen dramatically.
- **CGNAT**: carrier-grade NAT shares one public IP among many subscribers — extends IPv4 life but complicates inbound connections and logging.
- **NAT444**: multiple layers of NAT (CGNAT + customer NAT) — increasingly common but breaks end-to-end.
- **Address reclamation**: RIRs reclaim unused allocations; transfer markets connect sellers and buyers.

These workarounds sustain IPv4 but at increasing complexity cost — the fundamental limitation remains.

## 12. Summary

IPv4's 32-bit space, shaped by CIDR and sustained by NAT, carried the Internet for decades past its designed capacity. Its quirks — classful history, subnet masks, NAT's end-to-end violation, fragile fragmentation — explain both its staying power and the urgency of IPv6, treated in the next chapter.

## 13. Subnetting mechanics and VLSM

IPv4 addresses are 32-bit values conventionally written as four decimal octets (e.g., 192.0.2.37). A subnet mask divides the address into network and host parts. The historical classful system (Class A /8, B /16, C /24) wasted space; **CIDR** (RFC 4632) made masks arbitrary, enabling **VLSM** (variable-length subnet masking) — carving a /24 into a /25 + two /26s, for example.

Practical subnetting rules:

- The **network address** (all host bits zero) and **broadcast address** (all host bits one) are reserved — a /24 has 254 usable hosts, not 256.
- Point-to-point links get /31 (RFC 3021) or /30 — modern practice avoids wasting /24s on router links.
- **RFC 1918** private ranges (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16) and **CGNAT** 100.64.0.0/10 (RFC 6598) are not globally routable — they exist to be NAT'd.
- The **subnet-zero** debate (can you use 10.0.0.0/8's all-zero subnet?) — modern equipment allows it; the concern is ancient.

The binary math is simple but error-prone: practice converting between dotted-decimal, binary, and CIDR prefix lengths until it's reflexive — nearly every addressing bug is a mask error.

## 14. Address assignment and the RIR system

Global unicast IPv4 space is allocated hierarchically:

1. **IANA** holds the root pool and delegates /8 blocks to the five **RIRs** (ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC).
2. RIRs allocate to ISPs and large enterprises under needs-based policy.
3. ISPs assign customer blocks; end users typically receive a single dynamic address via DHCP or a small static block.

Consequences: address blocks are geographic/regional artifacts; transfers between RIRs follow market rules; IPv4 exhaustion means remaining supply is reclaimed/returned space. IPv6 follows the same RIR structure but with effectively unlimited supply — the allocation policy differs mainly in prefix-length conventions (/48 to sites, /56 or /64 to customers).

**Special-use addresses** (RFC 6890 registry) matter operationally: loopback 127.0.0.0/8, link-local 169.254.0.0/16 (APIPA when DHCP fails), documentation ranges 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 (TEST-NET — never route these), multicast 224.0.0.0/4, reserved 240.0.0.0/4.

## 15. ARP, gratuitous ARP, and L2/L3 binding

IPv4's glue between network and link layers is **ARP** (RFC 826): a host broadcasts "who has 192.0.2.1?" and the owner replies with its MAC. Entries cache with short timeouts. Variants:

- **Proxy ARP**: a router answers ARP for remote subnets — historically used to let hosts with wrong masks "work"; now considered a misconfiguration smell.
- **Gratuitous ARP**: a host announces its own IP→MAC without being asked — used for failover (VRRP/HSRP), duplicate-IP detection, and cache warming.
- **ARP spoofing**: forged replies poison caches — the classic LAN attack; mitigations are dynamic ARP inspection (DAI) and static entries.

ARP is broadcast-heavy and unauthenticated — one reason IPv6 replaced it with NDP's solicited-node multicast and (optionally) Secure Neighbor Discovery. On point-to-point links ARP is often unnecessary; on multi-access LANs it remains indispensable.

## 16. Binary math: the skill that never leaves

CIDR notation hides binary arithmetic that every network engineer must do fluently. The address `192.168.10.37/26` decodes as follows. Write the address in binary: `11000000.10101000.00001010.00100101`. The /26 prefix keeps the first 26 bits — three octets plus the top 2 bits of the fourth. The fourth octet `00100101` splits into network bits `00` and host bits `100101` = 37. The usable host range is therefore 192.168.10.0–63, with .0 the network address and .63 the broadcast address.

A compact reference for the powers-of-two math:

| Prefix | Mask (last-octet form) | Addresses | Usable hosts |
|---|---|---|---|
| /30 | 255.255.255.252 | 4 | 2 (point-to-point) |
| /29 | 255.255.255.248 | 8 | 6 |
| /28 | 255.255.255.240 | 16 | 14 |
| /27 | 255.255.255.224 | 32 | 30 |
| /26 | 255.255.255.192 | 64 | 62 |
| /25 | 255.255.255.128 | 128 | 126 |
| /24 | 255.255.255.0 | 256 | 254 |
| /23 | 255.255.254.0 | 512 | 510 |
| /22 | 255.255.252.0 | 1024 | 1022 |
| /16 | 255.255.0.0 | 65,536 | 65,534 |

The pattern: usable hosts = 2^(32−prefix) − 2, except /31 and /32 point-to-point and host-route cases governed by RFC 3021 and loopback convention.

## 17. VLSM design exercise

Given the allocation `172.16.0.0/16`, design subnets for: (a) 500 hosts in the HQ LAN, (b) 120 hosts in a branch office, (c) 60 hosts in a DMZ, (d) two point-to-point /31 router links, (e) 10 hosts in a lab VLAN.

A valid VLSM plan: HQ gets `172.16.0.0/23` (512 addresses); branch gets `172.16.2.0/25` (128 addresses); DMZ gets `172.16.2.128/26` (64 addresses); each router link gets a /31 such as `172.16.3.0/31` and `172.16.3.2/31`; lab gets `172.16.3.4/28` (16 addresses). The remaining space stays unallocated for growth. The exercise's lesson: order allocations largest-first to avoid fragmentation — a classic exam question because real renumbering is painful.

## 18. NAT mechanics, concretely

Traditional NAT (RFC 3022) maintains a translation table. An outbound packet `10.0.0.5:49152 → 93.184.216.34:443` leaves the NAT box; the box rewrites it to `203.0.113.7:62001 → 93.184.216.34:443` and records the mapping `(203.0.113.7:62001 ↔ 10.0.0.5:49152, proto TCP)`. The reply arrives addressed to `203.0.113.7:62001`; the NAT reverses the rewrite. Timeouts bound the table: TCP established ~24 h, UDP ~30–120 s, ICMP errors matched to their triggering flow.

NAT-T (RFC 3948) wraps IPsec ESP in UDP so it survives NAT — an admission that end-to-end encryption conflicts with middlebox address rewriting. Application-level gateways (ALGs) parse and rewrite embedded addresses for protocols like FTP active mode and SIP — brittle, which is why modern SIP uses ICE/STUN instead.

## 19. Bogon filtering and special-use registry

Operators filter "bogons" — packets sourced from addresses that should never appear on the public Internet. Two categories: unallocated space (not yet delegated by RIRs) and special-use ranges that must never route globally (RFC 1918, loopback, link-local, documentation, multicast). Teams publish bogon prefix lists; ISPs update them as allocations change. The complementary inbound rule: drop packets *claiming* to originate from bogon space — this is BCP 38 anti-spoofing, which also stops amplification attacks from using forged sources.

## 20. Exercises and further reading

**Exercises**

1. Convert `10.20.30.40/20` to binary, identify the network address, broadcast address, and usable host range.
2. A /24 must support 6 subnets with at least 20 hosts each. What subnet mask is required, and how many addresses remain unused?
3. Design a VLSM plan for `192.168.0.0/16` supporting: 1000 hosts, 250 hosts, 60 hosts, 30 hosts, and four point-to-point links. Show each allocation.
4. Explain why `169.254.x.x` addresses appearing on a host indicate DHCP failure, and what APIPA does.
5. Trace a NAT translation table entry's lifecycle for an outbound HTTPS connection: creation, timeout behavior, and teardown.
6. Why does IPv4 fragmentation interact badly with NAT? (Hint: fragment offsets vs port rewriting.)

**Further reading**

- RFC 791 (IPv4), RFC 4632 (CIDR), RFC 1918 and RFC 6890 (address spaces), RFC 3022 (NAT), RFC 3021 (/31 links), RFC 6598 (CGN shared space).
- RFC 4632's companion RFC 4633 discusses CIDR deployment experience.
- Comer, *Computer Networks and Internets* — chapter on IP addressing for worked subnetting drills.
- The IANA IPv4 Special-Purpose Address Registry (iana.org) is the authoritative list of reserved ranges.

## 21. Address conservation in practice: the techniques that bought time

IPv4 exhaustion was delayed not by one invention but by a stack of conservation techniques, each buying years:

- **CIDR aggregation (1993)**: replaced classful allocation with arbitrary prefix lengths; ISPs could receive exactly-sized blocks and advertise aggregated routes. This recovered the waste of class A/B over-allocation and kept the global routing table growable for decades.
- **DHCP (1993)**: dynamic address reuse — one address serves many devices across time. Lease-based allocation means a /24 can support hundreds of intermittent devices.
- **NAT/PAT (1990s–2000s)**: RFC 1918 private space plus port multiplexing let entire organizations share one or few public addresses. This is the single largest conservation mechanism — arguably it "solved" exhaustion at the cost of end-to-end integrity.
- **CGNAT (2010s)**: applying NAT at ISP scale to subscriber pools, extending the same trick to access networks.
- **Address reclamation and transfer markets**: RIRs recovered unused allocations; a secondary market now prices IPv4 blocks — scarcity made addresses a tradable asset.

Each technique shifted the cost: CIDR pushed complexity to allocation policy, DHCP to operational management, NAT to protocol fragility, and CGNAT to the same plus logging difficulty. IPv6 exists because the conservation stack, while ingenious, accumulated so much complexity that native addressing became the cleaner path.

## 22. Subnetting pitfalls and debugging methodology

Addressing bugs follow recurring patterns worth memorizing:

- **Mask mismatch**: host configured /24 where network expects /25 — the host ARPs for off-subnet destinations that should go to the gateway, or vice versa. Symptom: works for some hosts, fails for others, no error message.
- **Overlapping subnets**: two interfaces on the same router with overlapping prefixes — routing ambiguity; longest-prefix match picks unpredictably.
- **Wrong gateway**: host's default gateway points at an address that exists but isn't the router — ARP succeeds, packets black-hole.
- **Duplicate address**: two hosts claim the same IP — intermittent failures as ARP caches flip between MACs. Detection: gratuitous ARP storms, duplicate-address detection logs (IPv6 DAD makes this explicit; IPv4 relies on heuristics).
- **Reserved address misuse**: using .0 or .255 host addresses, or the network/broadcast of a /30 — works until a router or the network stack enforces the boundary.

The debugging discipline is always binary decomposition: convert to binary, verify the prefix boundary, confirm network vs broadcast vs usable range, then check ARP resolution, then routing. Most IPv4 issues resolve in the first two steps.

## 23. IPv4 header fields that matter operationally

Beyond addressing, a few IPv4 header fields shape behavior worth knowing:

- **TTL (8 bits)**: decremented per hop, max 255 — bounds loop lifetime and enables traceroute. Some OSes default to 64 or 128.
- **Don't Fragment (DF) bit**: set by PMTUD probes; if a router must fragment a DF packet it drops it and sends ICMP Frag-Needed — the mechanism that discovers path MTU.
- **More Fragments (MF) bit**: marks non-final fragments; offset field locates each piece. Fragment reassembly is receiver-side and notoriously fragile (teardrop attacks exploited overlapping fragments — mitigated by modern stacks).
- **IP options**: rarely used; source routing is a security risk and mostly disabled. Options also force routers to process the header differently — another reason to filter them.
- **Protocol field**: 1=ICMP, 6=TCP, 17=UDP, 47=GRE, 50=ESP, 51=AH — the demultiplex key for the payload.

These fields explain why "the IP layer is simple" is only half-true: the header is small, but its flags and options carry operational semantics that interact with NAT, PMTUD, and security policy.

## 24. Reading an IPv4 packet capture

When `tcpdump` or Wireshark shows an IPv4 datagram, the fields worth checking first: **source/destination addresses** (are they RFC 1918 or public? does the destination match the intended host?), **TTL/hop-limit** (low values like 1 or 2 suggest a traceroute probe or a routing loop burning hops), **protocol** (1=ICMP, 6=TCP, 17=UDP — does it match expectations?), **identification/flags/fragment offset** (nonzero MF or offset means fragmentation — often the cause of MTU issues), and **checksum** (a bad header checksum means corruption, though NICs usually catch this first). The IP header checksum covers only the header — payload corruption is the transport layer's problem, which is why TCP has its own checksum over pseudo-header plus data.
