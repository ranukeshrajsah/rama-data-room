---
id: net-003
title: "Ethernet: IEEE 802.3, Frame Formats, and Evolution to 400 GbE"
domain: computer_networks
subdomain: link_layer
abstract: "A technical treatment of Ethernet: the IEEE 802.3 standard's scope, original and modern frame formats (including 802.1Q VLAN tags and jumbo frames), MAC addressing, collision-domain vs broadcast-domain evolution from CSMA/CD hubs to switched full-duplex, autonegotiation, and the progression of physical-layer speeds from 10 Mb/s to 400 Gb/s."
keywords: [Ethernet, IEEE 802.3, MAC address, CSMA/CD, VLAN, 802.1Q, frame format, autonegotiation, 100BASE-TX, 10GBASE]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["IEEE Std 802.3-2022, IEEE Standard for Ethernet", "IEEE Std 802.1Q-2022, Bridges and Bridged Networks", "RFC 894, A Standard for the Transmission of IP Datagrams over Ethernet Networks", "Metcalfe & Boggs, 'Ethernet: Distributed Packet Switching for Local Computer Networks', CACM 19(7), 1976"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/03_ethernet_8023.md
document_type: document
last_reviewed: 2026-11-25
---

# Ethernet: The Dominant Link-Layer Technology

## 1. Origins

Ethernet was invented at Xerox PARC in 1973 by Robert Metcalfe and David Boggs, named for the "luminiferous ether" and the medium's shared nature. The 1980 DEC-Intel-Xerox (DIX) specification became the basis of IEEE 802.3, first published in 1983 and still the living standard (IEEE Std 802.3-2022). Ethernet's defining characteristics from the start: shared coaxial medium, CSMA/CD access control, and a simple, cheap frame format.

## 2. Frame format

The canonical Ethernet II frame:

| Field | Size | Purpose |
|---|---|---|
| Preamble | 7 bytes | Alternating 10101010 for clock sync |
| SFD | 1 byte | Start-of-frame delimiter (10101011) |
| Destination MAC | 6 bytes | Unicast, multicast (LSB of first octet = 1), or broadcast (FF:FF:FF:FF:FF:FF) |
| Source MAC | 6 bytes | Sender's link-layer address |
| EtherType / Length | 2 bytes | ≥1536 = EtherType (e.g., 0x0800 IPv4, 0x86DD IPv6, 0x8100 VLAN); ≤1500 = 802.3 length field |
| Payload | 46–1500 bytes | MAC client data (or 802.3 LLC data) |
| FCS | 4 bytes | CRC-32 over frame contents |

Minimum frame size of 64 bytes (excluding preamble/SFD) exists so collision detection works on shared media: a transmitting station must still be transmitting when a collision signal returns. Padding bytes fill short payloads.

### 2.1 VLAN tagging (802.1Q)

A 4-byte tag is inserted after the source MAC (TPID 0x8100): 3-bit PCP priority, 1-bit DEI drop-eligibility, 12-bit VLAN ID (4094 usable). Tags let one physical link carry multiple logical broadcast domains — the foundation of network segmentation. QinQ/802.1ad stacks tags for provider bridging.

### 2.2 Jumbo frames

Non-standard extension to payloads up to ~9000 bytes, supported by many vendors; reduces per-packet overhead on storage and HPC networks. Interoperability is not guaranteed since IEEE 802.3 never standardized it.

## 3. MAC addressing

48-bit addresses administered by the IEEE Registration Authority; first 24 bits are the OUI (vendor). Locally administered addresses (second-least-significant bit of first octet set) support virtualization — each VM gets a locally administered MAC. Burned-in addresses can be overridden in software; modern switches bind ports to expected MACs (port security).

## 4. From CSMA/CD to switched Ethernet

Original Ethernet was a shared coaxial bus: every station heard every transmission; CSMA/CD (carrier sense, multiple access, collision detect) resolved contention by exponential backoff (binary exponential backoff, max 1024 slot times). Efficiency collapsed above ~30% utilization.

The introduction of the **switch** (multi-port bridge) changed everything:

- Each port is its own collision domain.
- Full-duplex operation became possible (no collisions at all).
- Forwarding tables learned from source MAC addresses isolate traffic — a switch floods only unknown-destination frames.

Modern Ethernet is effectively collision-free in practice; CSMA/CD survives only as a vestige on half-duplex links (rarely deployed) and in the standard's shared-medium PHY definitions.

## 5. Speed evolution

| Standard | Speed | Medium | Year (approx.) |
|---|---|---|---|
| 10BASE5/2 | 10 Mb/s | coax | 1980s |
| 10BASE-T | 10 Mb/s | UTP Cat3 | 1990 |
| 100BASE-TX | 100 Mb/s | UTP Cat5 | 1995 |
| 1000BASE-T | 1 Gb/s | UTP Cat5e/6 | 1999 |
| 10GBASE-T | 10 Gb/s | UTP Cat6a/7 | 2006 |
| 10GBASE-SR/LR | 10 Gb/s | fiber | 2003 |
| 25G/40G/50G | 25–50 Gb/s | fiber | 2008–2012 |
| 100GBASE | 100 Gb/s | fiber (parallel/lane) | 2010 |
| 200G/400G/800G | 200–800 Gb/s | fiber | 2017–2024 |

Naming convention: `<speed>BASE-<medium>`; suffixes (T=twisted pair, SR/LR fiber reach classes, CR/DR active copper, AOC). Speed increases drove encoding innovations: 4B5B → 8B10B → 64B66B → PAM4 (400G/800G) with FEC (IEEE 802.3 Clause 91 RS-FEC).

## 6. Autonegotiation and link establishment

IEEE 802.3 autonegotiation (FLP bursts, Clause 28) lets two PHYs agree on speed, duplex, and flow-control capability without manual configuration. Misconfigured duplex (one side forced, other auto) produces late collisions and terrible throughput — a classic field failure. Energy-Efficient Ethernet (802.3az, "green Ethernet") reduces power at low utilization.

## 7. Beyond the wire: what Ethernet is not

Ethernet is not a routed protocol: it has no concept of networks beyond the broadcast domain. Inter-VLAN routing requires layer-3 devices. Ethernet also lacks end-to-end reliability — no retransmission, no ordering guarantees beyond per-link ordering. Those come from IP/TCP above.

## 8. Ethernet in modern data centers

Modern data center Ethernet has diverged significantly from the LAN model:

- **Leaf-spine (Clos) fabrics**: two-tier Clos topology providing non-blocking bisectional bandwidth; every leaf connects to every spine, hosts connect only to leaves. This replaced the traditional three-tier core/distribution/access model because it is simpler to reason about, scales horizontally, and provides predictable latency (exactly 3 hops leaf→spine→leaf).
- **RDMA over Ethernet**: RoCEv2 (RDMA over Converged Ethernet) and iWARP allow zero-copy, kernel-bypass remote direct memory access — critical for HPC and distributed training clusters. Requires lossless Ethernet via PFC (Priority Flow Control) and ECN.
- **VXLAN/EVPN overlays**: layer-2 networks stretched over layer-3 fabrics using encapsulation — decouples virtual networks from physical topology.
- **SmartNICs and DPUs**: NICs with onboard compute (ARM cores, FPGAs) offloading storage, security, and network functions — blurring the line between NIC and server.

These developments mean "Ethernet" now spans from a home router's 1 Gb/s port to a 800 Gb/s data center fabric — same frame format, radically different operating assumptions.

## 9. Standards process and evolution

IEEE 802.3 is maintained by the IEEE 802.3 Working Group under the IEEE 802 LAN/MAN Standards Committee. Amendments are published continuously (802.3-2022 consolidated ~600+ clauses). The standard defines not just frames but the entire PHY/MAC stack: physical media, signaling, autonegotiation, energy efficiency, management interfaces (Clause 22/45/57). Vendors implement subsets — "802.3 compliance" varies, which is why interoperability testing (plugfests, interoperability labs) remains important.

## 10. Practical notes

- **MTU**: default Ethernet MTU 1500 bytes; jumbo frames must be enabled end-to-end including all switches in the path.
- **Flow control**: 802.3x PAUSE frames can deadlock networks if misused; modern data centers prefer PFC (Priority Flow Control, 802.1Qbb) in lossless fabrics like RoCEv2.
- **Security**: switched networks are not inherently secure — MAC flooding, VLAN hopping, and ARP spoofing are standard attack classes addressed by Dynamic ARP Inspection, DHCP snooping, and 802.1X port authentication.

## 11. Ethernet's enduring success

Ethernet's survival from 1973 coax to 800 Gb/s fiber is remarkable. Several factors explain it:

- **Simplicity**: the frame format is simple enough to implement in hardware — ASICs are cheap and fast.
- **Backward compatibility**: new speeds coexist with old — a 10 Gb/s port can often negotiate down to 1 Gb/s.
- **Ecosystem**: massive vendor ecosystem, tooling, and knowledge base.
- **Standards stability**: IEEE 802.3 has maintained backward compatibility for decades — a switch from 1985 can often still interoperate (though at reduced speeds).
- **Cost**: Ethernet components are commodity-priced due to volume.

The lesson for protocol designers: simplicity, backward compatibility, and ecosystem effects matter more than technical elegance.

## 12. Summary

Ethernet's survival from 1973 coax to 800 Gb/s fiber is a case study in evolutionary standardization: the frame format and service model remained stable while PHY technology and switching capabilities absorbed every performance revolution. Understanding Ethernet means understanding where the broadcast domain ends, what a switch learns, and why "it works at 1 Gb/s but not 10 Gb/s" usually means a PHY negotiation or MTU problem.

## 13. The frame format in detail

An Ethernet II frame (the dominant variant; IEEE 802.3 frame length field ≤1500 distinguishes it from the original length field):

- **Preamble + SFD**: 7 bytes of alternating 1010... plus 1 byte start-of-frame delimiter (10101011). Lets receivers synchronize clock and find the frame boundary.
- **Destination MAC (6B), Source MAC (6B), EtherType (2B)**: EtherType 0x0800 = IPv4, 0x86DD = IPv6, 0x0806 = ARP, 0x8100 = 802.1Q VLAN tag (which inserts 4 bytes and shifts EtherType), 0x88CC = LLDP, 0x8863/0x8864 = PPPoE.
- **Payload**: 46–1500 bytes (802.1Q "baby giant" allows 1504; jumbo frames extend to ~9000+ but are non-standard and must be configured end-to-end).
- **FCS**: 4-byte CRC-32 trailer, checked by NIC hardware.

The 46-byte minimum exists because CSMA/CD needed the transmitter to still be sending when a collision's echo returned — a vestige of half-duplex that persists for compatibility. The 1500-byte MTU is the famous constraint that interacts badly with tunneling: each encapsulation layer (IPsec, GRE, VXLAN, PPPoE) consumes bytes, so a 1500-byte inner packet can exceed the outer MTU — the root cause of PMTUD black holes.

Flow control exists at two levels: IEEE 802.3x PAUSE frames (link-local, can cause congestion collapse if misused) and priority-based flow control (802.1Qbb, per-priority). Data center Ethernet (DCB, 802.1Qaz ETS) extends this for lossless RoCE/InfiniBand-over-Ethernet fabrics.

## 14. Switching: learning, flooding, and forwarding

A switch maintains a MAC address table (CAM) mapping MAC → port + VLAN. On receiving a frame:

1. If destination MAC is known and in the same VLAN, forward out that port only (unicast).
2. If unknown, flood to all ports in the VLAN except the ingress port (unknown unicast).
3. Broadcast/multicast frames flood per VLAN membership and multicast-group state.

Learning is dynamic: source MACs are recorded on ingress. Aging times out stale entries. STP (or its modern successors RSTP/MSTP/EVPN) prevents loops by blocking redundant paths; MC-LAG/vPC provides active-active redundancy without STP's blocking.

Modern switches are really specialized computers: TCAMs for ACLs, specialized ASICs forwarding tens of millions of packets per second, cut-through or store-and-forward modes, ECMP hashing for load balancing across uplinks, and increasingly P4-programmable pipelines. The "switch" has absorbed router functions — L3 switches do routing at line rate, blurring the historical L2/L3 boundary.

## 15. Ethernet evolution: speed generations

Each speed generation is a PHY-layer revolution hidden behind an unchanged frame format:

- **10BASE5/2 (1980s)**: coaxial bus, CSMA/CD collisions — the original.
- **10BASE-T/100BASE-TX (1990s)**: twisted pair, star topology, full-duplex — collisions optional.
- **1000BASE-T / Gigabit (1999)**: four-pair signaling, PAM-5 — first gigabit over copper.
- **10GBASE-T / 10GbE (2006)**: twisted pair at reduced distance, plus SFP+ optics for longer reach.
- **25/40/50/100GbE (2010s)**: parallel optics and DSP-equalized single-lane SerDes; QSFP modules aggregate lanes.
- **200/400/800GbE (2020s)**: PAM-4 signaling (2 bits/symbol), 800G primarily on optics for AI/ML fabrics.

Key concepts: **autonegotiation** advertises capabilities; **auto-MDIX** fixes crossover cables; **EEE (energy-efficient Ethernet, 802.3az)** sleeps idle links; **PoE (802.3af/at/bt)** delivers power — now up to 90W (Type 4) for APs, cameras, and phones, making Ethernet the universal "one cable" infrastructure.

## 16. VLANs, trunks, and broadcast domains

VLANs (802.1Q) partition a physical switch into logical broadcast domains — the standard tool for segmenting traffic without separate hardware. Key mechanics:

- **Access ports**: carry a single VLAN (untagged to end devices); the switch tags frames internally.
- **Trunk ports**: carry multiple VLANs, each frame tagged (or a native VLAN untagged — a common misconfiguration source).
- **Inter-VLAN routing**: requires a router or L3 switch with SVIs/subinterfaces; VLANs do not route by themselves.
- **Private VLANs / protected ports**: isolate hosts within a VLAN for DMZ-style segmentation.
- **QinQ (802.1ad)**: provider bridging — customer VLAN tags nested inside provider tags for ISP services.

Broadcast domains must be sized deliberately: too large and broadcast/multicast traffic (ARP, DHCP, mDNS, spanning-tree BPDUs) consumes every host's CPU; too small and management overhead explodes. The rule of thumb — one VLAN per function or security zone — exists because broadcast is the scarcest shared resource on a LAN.

## 17. Error detection: the FCS and CRC-32

Every Ethernet frame ends with a 4-byte Frame Check Sequence computed by a CRC-32 polynomial (the same polynomial family as used in ZIP files and Ethernet — Ethernet uses a reflected, non-augmented variant defined in IEEE 802.3 Clause 3). The NIC hardware computes the CRC over the frame as it is transmitted and appends the result; the receiving NIC recomputes the CRC over everything except the FCS field and discards the frame silently if they differ. Two consequences follow:

- **Error detection is not error correction**: a corrupted frame is dropped, never repaired at layer 2. Retransmission is the transport layer's job (TCP) or, in storage fabrics, the protocol above Ethernet's paylod. This division is deliberate — Ethernet is "best effort per link," TCP is "reliable end to end."
- **CRC catches burst errors well**: a burst of up to 32 consecutive bit errors is guaranteed detected; random independent bit errors are detected with probability ~1 − 2⁻³² ≈ 99.99999998%. For comparison, a simple checksum would miss many common error patterns.

The preamble and SFD are not covered by the FCS — they exist only to let the receiver find the frame boundary and recover clock. Modern SerDes encode bits with line codes (64b/66b, PAM-4 for 400G+) that embed their own error detection at the symbol level, making the FCS a second, independent check.

## 18. Worked example: CSMA/CD in action

On a legacy half-duplex 10BASE-T segment with three hosts A, B, C:

1. Host A senses the medium idle and begins transmitting a 64-byte minimum frame. At 10 Mb/s that takes 51.2 µs — exactly one slot time.
2. While A is mid-frame, B's deferred transmission timer expires. B senses the carrier and defers (carrier sense works).
3. Suppose instead A and C both started within the same slot time — neither heard the other because signals hadn't propagated yet. Both transmit; their signals collide on the shared medium. Every station, including A and C, detects the collision by the garbled signal.
4. Both jam the medium (send 32+ bits of garbage) to ensure all stations see the collision, then each computes a backoff: draw k uniformly from {0,…,2^min(n,10)−1} where n is the consecutive collision count, wait k slot times, retry. After 16 collisions the frame is abandoned.

This is why minimum frame size matters: at 10 Mb/s, a 64-byte frame lasts one slot time — the round-trip propagation time across the maximum 2500 m coax diameter. A shorter frame would end before the collision echo returned, and the transmitter would wrongly believe delivery succeeded. Modern switched full-duplex Ethernet removed collisions entirely, but the 64-byte minimum persists because the frame format must remain backward compatible.

## 19. EtherType registry and protocol identification

The 2-byte EtherType field is Ethernet's protocol demultiplexer — the link-layer equivalent of IP's protocol field or TCP's port. Allocation is administered by IEEE; commonly seen values:

| EtherType | Protocol |
|---|---|
| 0x0800 | IPv4 |
| 0x0806 | ARP |
| 0x86DD | IPv6 |
| 0x8100 | IEEE 802.1Q VLAN tag (tag follows; real EtherType shifted) |
| 0x88A8 | IEEE 802.1ad Provider Bridging (QinQ) |
| 0x88CC | LLDP (Link Layer Discovery Protocol) |
| 0x8863 / 0x8864 | PPPoE Discovery / PPPoE Session |
| 0x88B5 | EXPERIMENTAL — used by some TE/debug tools |
| 0x8906 | Fibre Channel over Ethernet (FCoE) |

The ≤1500 rule distinguishes EtherType from the legacy 802.3 LLC length field: values 46–1500 mean "payload length, parse 802.2 LLC"; values ≥1536 mean "EtherType." Values 1501–1535 are undefined and should never appear — a frame carrying them indicates corruption or a malformed sender. This ambiguity is why modern networks run essentially 100% Ethernet II framing.

## 20. Power over Ethernet in practice

PoE deserves its own treatment because it changed what Ethernet *is*: a single cable now carries data and up to 90 W (IEEE 802.3bt Type 3/4). The negotiation runs through the same link partners as data: PD (powered device) detection uses a signature resistor signature, classification determines the power class (0.44–12.95 A depending on type), and LLDP can negotiate beyond the classification defaults. Failure modes are instructive: a marginal cable drops voltage under load (PoE brownouts cause intermittent AP reboots); a non-PoE midspan injector in a chain can starve downstream devices; and powering a phone or camera creates a physical-access path that must be treated as a security boundary like any other port.

## 21. Exercises and further reading

**Exercises**

1. Compute the FCS coverage boundary: which bytes are covered by the CRC-32? Draw the frame and mark covered vs uncovered regions.
2. A switch receives a frame for MAC `01:80:C2:00:00:0E` (a reserved multicast). Should it flood, filter, or drop? Explain the rule.
3. Why does 802.1Q tagging move the EtherType rather than appending at the end? What would break if tags were appended?
4. Two hosts on a 100 Mb/s half-duplex segment collide. Compute the minimum frame size needed for collision detection to work, given a maximum segment diameter of 200 m and signal propagation at ~2×10⁸ m/s.
5. Autonegotiation between a 1 Gb/s full-duplex NIC and a 100 Mb/s half-duplex hub: what is negotiated, and what failure symptoms appear?

**Further reading**

- IEEE Std 802.3-2022 — the living Ethernet standard; Clause 3 covers MAC framing, Clause 36+ covers PHYs.
- IEEE Std 802.1Q-2022 — VLAN bridging standard.
- Metcalfe & Boggs, "Ethernet: Distributed Packet Switching for Local Computer Networks," *CACM* 19(7), 1976 — the original paper.
- Spurgeon & Zimmerman, *Ethernet: The Definitive Guide* (O'Reilly) — practical companion.

## 22. Interframe gap, timing, and why details matter

Two timing parameters complete the MAC picture. The **interframe gap (IFG)** is a mandatory 96-bit idle time between frames (12 bytes at all speeds — the standard fixed it in time, so at higher speeds it is fewer byte-times); it gives receivers time to process the FCS and prepare for the next preamble, and it is why back-to-back frames on the wire always have a small gap. **Slot time** — the time to transmit the minimum frame plus IFG — defines the collision-detection window: at 10 Mb/s it is 51.2 µs; at 100 Mb/s, 5.12 µs; at 1 Gb/s and above, the round-trip delay exceeds a slot time, which is precisely why CSMA/CD was abandoned for full-duplex point-to-point links. Understanding these constants explains both the historical design and the modern "Ethernet is not CSMA/CD anymore" reality.
