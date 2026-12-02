---
id: net-018
title: "Wireless Networking: Wi-Fi (IEEE 802.11), Cellular, and Beyond"
domain: computer_networks
subdomain: wireless
abstract: "Wireless LANs: IEEE 802.11 generations (a/b/g/n/ac/ax/be), CSMA/CA vs CSMA/CD, the hidden-node problem, WPA2/WPA3 security, channel planning, and cellular data networks (4G LTE, 5G NR) as wide-area wireless."
keywords: [Wi-Fi, IEEE 802.11, WPA3, CSMA/CA, hidden node, 802.11ax, 802.11be, LTE, 5G NR, OFDMA]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["IEEE Std 802.11-2020, IEEE Standard for Information Technology — Telecommunications and Information Exchange Between Systems — Local and Metropolitan Area Networks — Specific Requirements — Part 11", "IEEE Std 802.11ax-2021 (Wi-Fi 6)", "IEEE Std 802.11be-2024 (Wi-Fi 7)", "3GPP TS 38.300, NR and NG-RAN Overall Description", "RFC 5416, Security Framework for 802.11"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/18_wireless_networking.md
document_type: document
last_reviewed: 2026-11-25
---

# Wireless Networking

## 1. The wireless challenge

Wireless links differ fundamentally from wired: shared medium (everyone hears everyone), half-duplex (can't transmit and receive simultaneously on the same channel), variable signal quality, and no physical security boundary. These constraints shape every wireless protocol.

## 2. IEEE 802.11 evolution

| Standard | Year | Max rate | Key features |
|---|---|---|---|
| 802.11a | 1999 | 54 Mb/s | 5 GHz, OFDM |
| 802.11b | 1999 | 11 Mb/s | 2.4 GHz, DSSS |
| 802.11g | 2003 | 54 Mb/s | 2.4 GHz, OFDM |
| 802.11n | 2009 | 600 Mb/s | MIMO, 40 MHz channels, frame aggregation |
| 802.11ac | 2013 | ~3.5 Gb/s | 5 GHz, wider channels (80/160 MHz), MU-MIMO |
| 802.11ax (Wi-Fi 6) | 2021 | ~9.6 Gb/s | OFDMA, MU-MIMO, TWT, BSS coloring |
| 802.11be (Wi-Fi 7) | 2024 | ~46 Gb/s | 320 MHz channels, 4K-QAM, MLO (multi-link) |

Each generation roughly doubles-to-triples real-world throughput while improving efficiency and density.

## 3. Medium access: CSMA/CA

Wireless can't use CSMA/CD (collision detection) because a transmitting station can't hear collisions while transmitting. Instead, **CSMA/CA (collision avoidance)**:

1. Carrier sense: listen before transmitting.
2. If idle, wait a random **backoff** (DIFS + random slots) then transmit.
3. Receiver sends **ACK**; no ACK → retransmit with exponential backoff.

Overhead: ACKs, interframe spaces, and backoff consume airtime — the reason Wi-Fi's real-world efficiency is ~50% of nominal rate.

### 3.1 The hidden-node problem

Two stations out of each other's range both transmit to an access point simultaneously — they can't sense each other, so both transmit, colliding at the AP. Solutions: **RTS/CTS** (Request-to-Send/Clear-to-Send) reserves the medium; **CTS-to-self**; and 802.11ax's **BSS coloring** (marks frames with BSS IDs so overlapping networks can transmit concurrently when they don't actually collide).

### 3.2 OFDMA in Wi-Fi 6

802.11ax borrows LTE's trick: **OFDMA** divides channels into subcarriers allocated to different stations simultaneously — like LTE's resource blocks. This dramatically improves efficiency in dense environments (offices, apartments, stadiums).

## 4. Security: WPA2/WPA3

- **WEP** (1999): broken immediately (RC4 weaknesses, IV reuse) — deprecated.
- **WPA/WPA2** (2003/2004): TKIP then **AES-CCMP** encryption; PSK (password) or 802.1X enterprise authentication. WPA2's KRACK vulnerability (2017) led to fixes but exposed design age.
- **WPA3** (2018): **SAE (Simultaneous Authentication of Equals)** replaces PSK's 4-way handshake — forward secrecy, offline-dictionary-attack resistance; **192-bit mode** for high-security; **Enhanced Open** for opportunistic encryption without passwords; PMF (Protected Management Frames) mandatory.

Wi-Fi security remains an arms race: evil twin APs, deauth attacks (flooding deauthentication frames to disconnect clients), KRACK-class protocol bugs, and rogue APs all persist.

## 5. Channel planning

- **2.4 GHz**: channels 1/6/11 non-overlapping (only 3 usable); congestion from Bluetooth, microwaves, neighbors.
- **5 GHz**: many more channels, less interference, better for high throughput; DFS channels must yield to radar.
- **6 GHz** (Wi-Fi 6E/7): clean spectrum, wider channels, no legacy devices — requires WPA3.

Channel width trades coverage for capacity: 20 MHz reaches farther, 80/160 MHz delivers more throughput.

## 6. Cellular networks: the wide-area counterpart

Cellular provides wide-area wireless where Wi-Fi doesn't reach:

### 6.1 4G LTE

Evolved from GSM/UMTS; all-IP architecture. Key elements: eNodeB (base station), MME (mobility management), S-GW/P-GW (serving/packet gateways). OFDMA in downlink, SC-FDMA in uplink. Typical real-world: 10–100 Mb/s.

### 6.2 5G NR (3GPP Release 15+, 2019)

New radio interface with mmWave (24–40 GHz, high capacity/short range), mid-band (the workhorse), and low-band (coverage). Features: network slicing (virtual networks per use case), massive MIMO, ultra-reliable low-latency communication (URLLC) for industrial/IoT, and edge computing integration. Real-world: hundreds of Mb/s to multi-Gb/s.

### 6.3 Wi-Fi vs cellular

Wi-Fi: unlicensed, free, high capacity, short range, variable quality. Cellular: licensed, paid, wide coverage, managed QoS, mobility handoff built-in. Modern devices use both — Wi-Fi calling, dual connectivity.

## 7. Mesh and Wi-Fi 7's multi-link

Wi-Fi mesh (802.11s, vendor implementations like eero/Orbi) extends coverage via multiple APs with wireless backhaul. Wi-Fi 7's **MLO (Multi-Link Operation)** lets a client use multiple bands simultaneously (2.4+5+6 GHz) — aggregating bandwidth and improving reliability.

## 8. Wi-Fi deployment and optimization

Deploying Wi-Fi well requires more than buying access points:

- **Site surveys**: measure existing coverage, interference, capacity — before and after deployment.
- **Channel planning**: assign non-overlapping channels; in 2.4 GHz only 1/6/11 don't overlap; in 5 GHz use DFS channels carefully (must yield to radar).
- **Transmit power**: too high causes co-channel interference; too low leaves dead zones — tune per environment.
- **Roaming**: 802.11r (fast BSS transition), 802.11k (neighbor reports), 802.11v (BSS transition management) reduce handoff latency — essential for VoIP/video mobility.
- **Band steering**: push capable clients to 5/6 GHz, reserve 2.4 GHz for IoT/legacy.

## 9. Practical considerations

- Site surveys before deployment: measure coverage, interference, capacity.
- 5 GHz preferred for performance; 2.4 GHz for range/penetration.
- WPA3 everywhere possible; disable WPS (PIN brute-force risk).
- Channel width vs coverage trade-off.
- Roaming: 802.11r (fast BSS transition) reduces handoff latency for VoIP/video.

## 10. Cellular network architecture

Cellular networks have their own architecture:

- **4G LTE**: eNodeB (base station), MME (mobility management), S-GW/P-GW (serving/packet gateways), HSS (subscriber database). All-IP architecture.
- **5G NR**: gNodeB (next-gen base station), AMF/SMF/UPF (core functions), network slicing for virtual networks.
- **Wi-Fi calling**: cellular networks offload voice/data to Wi-Fi when available.

Cellular provides wide-area coverage where Wi-Fi doesn't reach — the two technologies complement each other.

## 11. Summary

Wireless networking trades wired Ethernet's reliability for mobility and flexibility. Wi-Fi's evolution — from 11 Mb/s DSSS to multi-gigabit OFDMA with multi-link operation — has kept pace with wired speeds while adding unique challenges (hidden nodes, airtime contention, security). Cellular extends wireless to wide areas with managed quality. Both are essential to the modern network fabric.

## 12. Wi-Fi in depth: 802.11 mechanics

Wi-Fi's medium access is CSMA/CA — listen, defer, random backoff, transmit — because stations can't detect collisions while sending (hidden nodes). Key mechanisms:

- **DIFS/SIFS/EIFS**: interframe spaces — SIFS for high-priority responses (ACKs), DIFS before new transmissions, EIFS after errors.
- **RTS/CTS**: optional reservation — sender transmits Request-to-Send (short), receiver replies Clear-to-Send; neighbors defer — mitigates hidden nodes at the cost of overhead; used adaptively for large frames.
- **ACKs**: every unicast frame is ACKed at SIFS — reliability via retransmission (up to retry limits, then dropped).
- **Aggregation (A-MPDU/A-MSDU)**: bundle multiple MPDUs into one transmission — the key to high throughput; block ACKs acknowledge aggregates.
- **OFDM/OFDMA**: orthogonal subcarriers (Wi-Fi 5+); OFDMA (Wi-Fi 6/6E, 802.11ax) divides channels into resource units for multi-user concurrent transmission — the cellular-like efficiency leap.
- **MU-MIMO**: multiple spatial streams to multiple clients simultaneously (Wi-Fi 5 downlink, Wi-Fi 6 both directions) — needs channel sounding and feedback.
- **MLO (Multi-Link Operation, Wi-Fi 7/802.11be)**: bond across 2.4/5/6 GHz simultaneously — latency reduction and reliability via path diversity.

The airtime is the scarce resource: every transmission (data, ACK, management, retransmission) consumes it; efficiency = useful data / airtime. Dense deployments suffer co-channel and adjacent-channel interference — channel planning (non-overlapping 5GHz channels, 6GHz's 59 clean channels, Tx power control) is RF engineering, not just configuration.

## 13. Cellular in depth: from 2G to 5G

Cellular generations each changed the air interface and architecture:

- **2G/3G**: circuit-switched voice + packet data (GPRS/EDGE → UMTS/HSPA); CDMA vs GSM vs TD-SCDMA.
- **4G LTE**: all-IP, OFDMA downlink + SC-FDMA uplink, MIMO, evolved NodeB (eNB) → Evolved Packet Core (EPC: MME, S-GW, P-GW, HSS, PCRF). ~100 Mbps typical, latency ~30-50ms.
- **5G NR**: new radio (sub-6 and mmWave), service-based architecture core (AMF/SMF/UPF + NRF for discovery), network slicing (virtual networks per tenant/SLA), massive MIMO and beamforming, edge computing (MEC). Latency targets ~1ms radio, ~10ms end-to-end for URLLC.

Cellular's managed model contrasts with Wi-Fi's unlicensed chaos: licensed spectrum, centralized scheduling, QoS guarantees, mobility management (handoffs between cells), and authentication (SIM-based AKA). The trade-off: cost, coverage requirements (dense small cells for capacity), and spectrum scarcity (auctions cost billions).

## 14. Bluetooth, Zigbee, and the short-range ecosystem

Below Wi-Fi's range and above nothing:

- **Bluetooth (IEEE 802.15.1)**: 2.4 GHz, frequency hopping (79 channels), low energy (BLE) variant for sensors/wearables; profiles define use cases (A2DP audio, HFP calls, GATT for BLE data). Bluetooth Mesh extends BLE for building automation.
- **Zigbee**: 802.15.4 PHY (2.4/868/915 MHz), self-healing mesh, home automation standard ( bulbs, sensors, locks) — low power, low data rate, long battery life.
- **Z-Wave**: sub-GHz (868/908 MHz), similar mesh automation niche — regional frequency variants, interoperable certified ecosystem.
- **Thread**: IPv6-based mesh (6LoWPAN over 802.15.4) — the IP-native answer to Zigbee, backed by Apple/Google/Amazon for Matter smart-home standard.
- **LPWAN**: LoRaWAN, Sigfox, NB-IoT — kilometers range, years battery, kbps data — for agriculture, metering, asset tracking where Wi-Fi/cellular don't reach or cost too much.

The wireless landscape is a stack of trade-offs — range vs data rate vs power vs cost vs interference — with no single winner; real systems mix them (Wi-Fi for bandwidth, Bluetooth for peripherals, Zigbee/Thread for sensors, cellular/LPWAN for wide-area IoT).

## 15. The 802.11 frame anatomy

An 802.11 frame has a structure quite unlike Ethernet:

```
| MAC header (24–30 B) | Frame body (up to ~2304 B) | FCS (4 B) |
```

The MAC header contains: Frame Control (type/subtype/protocol version/flags like ToDS/FromDS), Duration/ID (NAV — network allocation vector used for virtual carrier sensing), Address 1–4 (receiver, transmitter, and optionally BSS ID / source depending on the DS bits), and Sequence Control (fragment number + sequence number for reordering/retransmission). The ToDS/FromDS flag combinations distinguish infrastructure mode (STA↔AP), ad-hoc IBSS, WDS, and mesh forwarding — the same four addresses encode four different topologies.

Key consequences:

- **No FCS-based integrity beyond CRC-32**: the Frame Check Sequence catches bit errors but not malicious modification — which is why WPA2/WPA3 add MIC (Message Integrity Check) via CCMP or GCMP.
- **Duration field enables NAV**: after RTS/CTS or in power-save mode, stations set a timer forbidding transmission — virtual carrier sensing complements physical carrier sensing.
- **Fragmentation**: frames larger than the fragmentation threshold are split at the 802.11 layer (unlike IP fragmentation) — rarely used today because it multiplies collision exposure; disabled by default on modern gear.
- **Retries**: each frame carries a retry bit and short retry count; the receiver's ACK triggers retransmission with exponential backoff — there is no selective acknowledgment at the 802.11 layer (unlike TCP).

## 16. CSMA/CA timing derivation

The 802.11 DCF (Distributed Coordination Function) timing constants (standard values at 802.11a/g OFDM rates):

- **SIFS** = 16 µs — shortest gap; used for ACK, CTS, and fragmentation bursts.
- **DIFS** = SIFS + 2 × slot time = 16 + 2×9 = **34 µs** — stations must sense idle for DIFS before contending.
- **Slot time** = 9 µs — the granularity of the random backoff counter.
- **CWmin** = 15 (initial contention window 16 slots), **CWmax** = 1023 (1024 slots).

After DIFS expires, a station picks a uniform random backoff in `[0, CW]`, decrements once per idle slot, and transmits at zero. On collision or missing ACK, CW doubles (exponential backoff) up to CWmax — this is the 802.11 analog of Ethernet's binary exponential backoff, but driven by *timeout* (no ACK) rather than *collision detection*.

**Airtime efficiency derivation.** For a unicast data frame of payload `L` bytes at physical rate `R` with ACK overhead, the airtime per successful transmission is approximately:

```
T ≈ T_preamble + T_header + (L·8 + overhead_bits)/R + SIFS + T_ACK
```

For 802.11n/ac at MCS rates, overhead (preamble ~40 µs, SIFS, ACK ~20+ µs) is amortized by **frame aggregation**: an A-MPDU bundles up to ~64 subframes (each up to ~11 kB) into one PHY transmission with one block ACK — dropping overhead per byte by an order of magnitude. This is why "throughput vs PHY rate" gaps that look alarming (e.g., 866 Mb/s PHY → ~400 Mb/s TCP) are normal, and why aggregation settings matter more than marketing numbers.

**Bianchi's model** (the standard analytic model for 802.11 DCF saturation throughput) models each station as a two-state Markov chain (backoff vs transmit) and derives throughput as a function of node count, CWmin/CWmax, retry limits, and packet size. Its key qualitative result: throughput collapses as stations increase — the famous "Wi-Fi doesn't scale" result — because collisions grow quadratically with contenders while the channel serializes everything. OFDMA in 802.11ax attacks exactly this by allowing parallel transmissions on disjoint subcarriers.

## 17. The hidden-node problem quantified

Consider two stations A and B, each in range of AP but not of each other, both wanting to transmit. Physical carrier sense can't help: each hears only silence from its own perspective. Collision probability depends on the fraction of time both have frames ready simultaneously — under saturation load it approaches 50% per attempt, and with exponential backoff the channel can livelock into long collision bursts.

**RTS/CTS mechanics.** Before data, sender transmits a short RTS (20 bytes); the AP replies CTS after SIFS naming the sender. All stations hearing either frame set their NAV and defer — including stations that couldn't hear the original sender. The cost: two extra frame exchanges (~3 SIFS + 2 frames ≈ 50–100 µs) per data burst. The standard practice: use RTS/CTS only when the data frame exceeds a threshold (e.g., `RTSThreshold` ~2347 bytes default, lowered in dense deployments), because for small frames the overhead exceeds the collision savings.

**802.11ax BSS coloring.** Overlapping BSSs on the same channel traditionally must defer to each other. Coloring assigns each BSS a 6-bit ID in the PHY header; a station may transmit concurrently with a different-colored BSS if its energy detection shows the interference is below a threshold — recovering spatial reuse. This is the Wi-Fi analog of cellular frequency reuse, applied within unlicensed spectrum.

## 18. Security protocol mechanics

**WPA2 4-way handshake** (the basis of both WPA2-PSK and 802.1X):

1. AP → STA: ANonce (apenticator nonce).
2. STA → AP: SNonce, MIC, RSN IE — proves knowledge of PSK.
3. AP → STA: GTK (group temporal key) encrypted — installs group key.
4. STA → AP: confirmation.

**KRACK (CVE-2017-13077 et al.)** exploited the handshake's lack of forward secrecy and replay protection: reinstalling an already-used nonce resets the packet-number/keystream state, enabling decryption and injection. The fix added explicit key-installation sequencing — a reminder that "the handshake worked" ≠ "the handshake was secure."

**WPA3-SAE** replaces the 4-way handshake with a Password-Authenticated Key Exchange (PAKE, specifically a variant of Dragonfly): both parties prove password knowledge *without transmitting it*, derive a shared secret with forward secrecy, and — critically — resist offline dictionary attacks because the exchange is bound to the live session (an attacker who captures the handshake cannot grind passwords offline). This is the qualitative jump: WPA2-PSK's handshake *is* an offline dictionary oracle; SAE's is not.

**Management-frame protection (PMF/802.11w)**: deauthentication and disassociation frames are unauthenticated in WPA2 — an attacker can flood them to kick clients ("deauth attack") or force them onto a rogue AP. PMF adds a BIP (Broadcast Integrity Protocol) MIC to management frames; mandatory in WPA3, optional in WPA2 (transition mode).

**Comparison table:**

| Property | WEP | WPA2-PSK | WPA3-SAE |
|---|---|---|---|
| Cipher | RC4 | AES-CCMP (TKIP deprecated) | AES-CCMP/GCMP |
| Auth exchange | Static key | 4-way handshake | SAE (Dragonfly PAKE) |
| Offline dictionary attack | N/A (key on wire) | Yes (handshake is oracle) | No (PAKE) |
| Forward secrecy | No | No | Yes |
| Management protection | No | Optional (802.11w) | Mandatory |

## 19. Channel planning as an engineering problem

The 2.4 GHz band offers only three non-overlapping 20 MHz channels (1, 6, 11) because 802.11 channel spacing is 5 MHz while 20 MHz channels need ~20 MHz of clear spectrum. In dense deployments, adjacent-channel interference is often worse than co-channel: a station on ch 4 raises the noise floor for ch 1 and ch 6 receivers without triggering carrier sense — the classic "invisible interferer."

The 5 GHz band offers ~25 channels including DFS (Dynamic Frequency Selection) channels that must vacate when radar is detected — a regulatory requirement that also creates a real operational hazard: an AP that must leave a DFS channel mid-transmission drops clients, so DFS channels suit best-effort data, not voice/IoT.

6 GHz (Wi-Fi 6E/7) offers 59 × 20 MHz channels with no legacy devices — but mandates WPA3 and (in the US) standard-power operation requires an Automated Frequency Coordination (AFC) system to protect incumbent users. The band plan is thus: 2.4 GHz for range and IoT, 5 GHz for capacity and compatibility, 6 GHz for clean high-throughput spectrum.

**Transmit power**: EIRP limits are regulatory (e.g., 30 dBm = 1 W for 2.4 GHz in the US, lower on DFS channels). Lower power often improves aggregate capacity in dense cells — reduced range shrinks the interference domain, allowing more aggressive spatial reuse — a counterintuitive result that surprises operators who "turn it up to 11."

## 20. Cellular architecture deeper: the 5G core

5G's Service-Based Architecture (SBA) decomposes the Evolved Packet Core into network functions that discover and call each other via the Network Repository Function (NRF) over HTTP/2:

- **AMF** (Access and Mobility Management Function): registration, connection management, mobility — the control-plane entry point.
- **SMF** (Session Management Function): session establishment, IP address allocation, UPF selection.
- **UPF** (User Plane Function): the actual packet forwarding — can be distributed to the edge (MEC) to cut latency.
- **AUSF/UDM/UDR**: authentication, subscriber profiles, data repository.
- **PCF**: policy control — QoS rules per slice/service.
- **NRF**: function discovery — replaces static EPC interfaces with service discovery.

**Network slicing** provisions isolated logical networks (RAN slices + core slices) per SLA: an eMBB slice (high throughput), a URLLC slice (1 ms-class latency, ~99.999% reliability for industrial control), an mMTC slice (massive IoT density). Slices share physical infrastructure but have separate resources, policies, and lifecycles — the cellular analog of multi-tenancy.

**Massive MIMO**: arrays of 64–256 antenna elements with digital beamforming steer narrow beams per user — converting interference into spatial multiplexing. Beam management (SSB bursts, CSI-RS measurements, beam reporting) is the overhead cost of the gain.

## 21. Worked example: 802.11ax OFDMA scheduling

In downlink OFDMA, the AP's scheduler partitions the 20 MHz channel into **Resource Units**: 26-tone RU (≈2 MHz, for small IoT frames), 52-tone, 106-tone, 242-tone, 484-tone, 996-tone (full channel). A trigger frame announces the schedule: which STA gets which RU, on which spatial stream, with what MCS.

Example: 4 uplink STAs each have a small TCP ACK to send. Legacy Wi-Fi serializes them — 4 × (data + SIFS + ACK + backoff) ≈ 4 × ~300 µs. With OFDMA, the AP sends one trigger frame, all 4 STAs transmit simultaneously on disjoint RUs, and one multi-user block ACK completes the exchange — roughly one-tenth the airtime for the same useful bytes. The catch: subcarriers in an RU must all reach the receiver at usable SNR; frequency-selective fading means a STA with a deep fade on one RU may need a different RU or a retransmission — the scheduler trades parallelism for per-user reliability.

## 22. Exercises

1. Compute the DIFS backoff window in slots for a station whose CW has doubled twice from CWmin=15. What is the maximum number of slot-times it can defer?
2. A site has 30 stations saturated on one 20 MHz 802.11n channel. Using Bianchi's qualitative result, explain why adding a second radio on the *same* channel doesn't double capacity, and what actually would.
3. Explain why WPA3-SAE resists offline dictionary attacks while WPA2-PSK does not — what property of the PAKE construction is responsible?
4. Design a channel plan for a three-floor office building: each floor has 8 APs, 2.4 GHz only on floors 1–2, 5 GHz everywhere, 6 GHz available. Specify channel assignments and justify DFS usage.
5. In 5G, why can the UPF be placed at the network edge while the AMF stays centralized? What latency does this save and what new problem does it introduce?

## 23. Further reading

- IEEE Std 802.11-2020 and amendments (ax-2021, be-2024) — the authoritative specs
- Bianchi, "Performance analysis of the IEEE 802.11 distributed coordination function" (JSAC 2000)
- Vanhoef & Piessens, "Key Reinstallation Attacks" (CCS 2017)
- 3GPP TS 38.300 (NR overall description), TS 23.501 (5G system architecture)
- Gast, *802.11 Wireless Networks: The Definitive Guide*
