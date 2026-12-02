---
id: emb-008
title: "Wireless Sensor Networks and Industrial IoT"
domain: "Embedded Systems"
subdomain: "Networked Systems"
abstract: "The design and deployment of wireless sensor networks and industrial IoT systems: network topologies, routing protocols, energy harvesting, industrial protocols (Modbus, OPC UA, EtherCAT), edge processing, and the digital transformation of manufacturing and infrastructure."
keywords: ["WSN", "wireless sensor network", "IIoT", "industrial IoT", "Modbus", "OPC UA", "EtherCAT", "routing", "energy harvesting", "predictive maintenance", "digital twin"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Akyildiz, I.F. et al. (2002). 'Wireless Sensor Networks: A Survey'. Computer Networks."
  - "OPC UA Specification (IEC 62541, public summaries)."
  - "EtherCAT Technology Group documentation (public)."
  - "Modbus Organization specifications (public)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["emb-007", "emb-006", "emb-009", "emb-011"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/37_EMBEDDED_SYSTEMS/08_wsn_and_iiot.md
document_type: document
last_reviewed: 2026-11-25
---

# Wireless Sensor Networks and Industrial IoT

## 1. Wireless Sensor Networks

Wireless Sensor Networks (WSNs) are distributed systems of small, low-power devices equipped with sensors, processors, and wireless transceivers. They collect data from the physical environment and transmit it to a central sink or gateway for processing and analysis. WSNs enable applications that would be impractical or impossible with wired sensors: environmental monitoring, structural health monitoring, precision agriculture, and battlefield surveillance.

### 1.1 WSN Architecture

A typical WSN consists of:

- **Sensor nodes**: Battery-powered devices with sensing, processing, and communication capabilities.
- **Sink/gateway**: Collects data from sensor nodes and forwards to the application or cloud.
- **Network topology**: Star, mesh, or tree topologies for data routing.

### 1.2 Sensor Node Components

A sensor node typically includes:
- **Sensors**: Temperature, humidity, pressure, light, vibration, gas, or domain-specific.
- **Microcontroller**: Low-power processor for data acquisition and processing.
- **Radio transceiver**: IEEE 802.15.4 (Zigbee, Thread), Bluetooth LE, or proprietary.
- **Power source**: Battery or energy harvesting.
- **Memory**: Limited RAM and flash for buffering and processing.

### 1.3 WSN Challenges

- **Energy constraints**: Battery life is the primary limitation; nodes must operate for months or years.
- **Limited bandwidth**: Wireless links have limited capacity.
- **Dynamic topology**: Nodes may fail, move, or join/leave the network.
- **Scalability**: Networks may contain thousands of nodes.
- **Data redundancy**: Multiple nodes may sense the same phenomenon.

## 2. WSN Routing Protocols

### 2.1 Routing Challenges

WSN routing must handle energy constraints, dynamic topology, and limited bandwidth. Unlike traditional networks, WSN routing must optimize for energy efficiency and network lifetime.

### 2.2 Routing Protocols

- **Flooding**: Simple but inefficient; every node broadcasts to all neighbors.
- **Gossiping**: Probabilistic flooding to reduce redundancy.
- **LEACH (Low-Energy Adaptive Clustering Hierarchy)**: Clustering protocol where nodes elect cluster heads that aggregate data and transmit to sink. Rotates cluster head role for energy balance.
- **PEGASIS**: Chain-based protocol where nodes form a chain and pass data to sink, minimizing energy consumption.
- **Directed Diffusion**: Data-centric routing where sink broadcasts queries and nodes respond with relevant data.
- **RPL (IPv6 Routing Protocol for Low-Power and Lossy Networks)**: IETF standard for IPv6-based WSNs, using destination-oriented DAG (DODAG) topology.

### 2.3 Data Aggregation

Data aggregation reduces redundant transmissions by combining data at intermediate nodes:
- **In-network processing**: Compute averages, detect anomalies, or compress data before transmission.
- **Data fusion**: Combine data from multiple sensors to improve accuracy.
- **Event detection**: Only transmit when events occur, not continuously.

## 3. Energy Harvesting

Energy harvesting eliminates or extends battery life by converting ambient energy to electrical power:

- **Solar**: Photovoltaic cells for outdoor deployments.
- **Vibration**: Piezoelectric or electromagnetic harvesters for machinery monitoring.
- **Thermal**: Thermoelectric generators for temperature gradients.
- **RF**: Harvesting energy from ambient radio signals.
- **Wind**: Small wind turbines for remote deployments.

Energy harvesting requires power management: harvested energy is stored in capacitors or small batteries, and the system must operate within the available power budget, often using duty cycling and sleep modes.

## 4. Industrial IoT (IIoT)

Industrial IoT applies IoT technologies to manufacturing, process industries, energy, and infrastructure. IIoT systems must meet stringent requirements for reliability, safety, and real-time performance.

### 4.1 IIoT Architecture

- **Field level**: Sensors, actuators, and controllers (PLCs, DCS) collecting process data.
- **Control level**: PLCs, RTUs, and edge gateways performing real-time control.
- **Supervisory level**: SCADA systems for monitoring and control.
- **Enterprise level**: MES, ERP, and cloud analytics.

### 4.2 Industrial Protocols

#### Modbus

Modbus is a serial communication protocol widely used in industrial automation. Versions include:

- **Modbus RTU**: Serial (RS-232/RS-485), binary encoding, compact.
- **Modbus ASCII**: Serial, ASCII encoding, human-readable.
- **Modbus TCP**: Ethernet-based, uses TCP/IP.

Modbus is simple and widely supported but lacks security features and is typically used in isolated networks.

#### OPC UA (Open Platform Communications Unified Architecture)

OPC UA is a platform-independent, service-oriented architecture for industrial data exchange. It provides:

- **Information modeling**: Standardized object model for industrial data.
- **Security**: Authentication, encryption, and access control.
- **Platform independence**: Runs over TCP, HTTP, or HTTPS.
- **Real-time data**: Subscriptions for change notifications.

OPC UA is becoming the standard for Industry 4.0 and IIoT integration.

#### EtherCAT (Ethernet for Control Automation Technology)

EtherCAT is an industrial Ethernet protocol designed for real-time control. It uses a processing-on-the-fly approach where each device processes frames as they pass through, achieving microsecond-level cycle times.

- **Topology**: Line or tree, supports up to 65535 devices.
- **Real-time**: Deterministic communication with jitter < 1 microsecond.
- **Redundancy**: Ring topology for fault tolerance.

EtherCAT is widely used in machine control, robotics, and printing presses.

#### PROFINET

PROFINET is Siemens' industrial Ethernet protocol, offering real-time and isochronous communication for automation. It supports multiple performance classes (RT, IRT) and integrates with existing PROFINET devices.

#### CANopen / DeviceNet

CANopen and DeviceNet use CAN bus for industrial sensor/actuator networks, common in building automation and mobile machinery.

### 4.3 Edge Computing in IIoT

Edge computing in industrial settings provides:

- **Low latency**: Real-time control without cloud round-trip.
- **Bandwidth reduction**: Local processing reduces data sent to cloud.
- **Reliability**: Continue operating during network outages.
- **Data privacy**: Sensitive data stays local.
- **Security**: Reduced attack surface.

Edge devices include industrial PCs, edge gateways, and smart sensors with local processing.

### 4.4 Digital Twins

Digital twins are virtual replicas of physical assets that mirror their state in real-time. In IIoT:

- **Asset twins**: Virtual models of individual machines or components.
- **Process twins**: Virtual models of entire production processes.
- **System twins**: Virtual models of complete systems or facilities.

Digital twins enable simulation, optimization, predictive maintenance, and training without disrupting production.

## 5. Predictive Maintenance

Predictive maintenance uses sensor data and analytics to predict equipment failures before they occur:

- **Vibration analysis**: Detect bearing wear, imbalance, misalignment.
- **Thermal imaging**: Detect overheating components.
- **Oil analysis**: Detect contamination and wear particles.
- **Current signature analysis**: Detect motor faults.
- **Acoustic emission**: Detect cracks and leaks.

Machine learning models analyze sensor data to predict remaining useful life (RUL) and recommend maintenance actions.

## 6. Industrial Security

IIoT security is critical due to safety and operational requirements:

- **Network segmentation**: Separate OT (operational technology) from IT networks.
- **Access control**: Role-based access to industrial systems.
- **Secure protocols**: OPC UA with encryption, TLS for TCP connections.
- **Patch management**: Regular security updates for industrial devices.
- **Anomaly detection**: Monitor for unusual behavior indicating compromise.

## 7. Standards and Frameworks

- **IEC 62443**: Industrial automation and control systems security.
- **ISA-95 / IEC 62264**: Enterprise-control system integration.
- **ISA-88**: Batch control standard.
- **NAMUR NE107**: Self-monitoring and diagnostics for field devices.

## 8. Applications

- **Manufacturing**: Smart factories with connected machines, predictive maintenance, and production optimization.
- **Energy**: Smart grid monitoring, renewable integration, and demand response.
- **Oil & gas**: Remote monitoring of wells, pipelines, and refineries.
- **Transportation**: Fleet management, predictive maintenance, and route optimization.
- **Building automation**: HVAC, lighting, and security systems with IoT integration.

## 9. Challenges

- **Legacy systems**: Many industrial systems predate IoT and lack connectivity.
- **Real-time requirements**: Industrial control requires deterministic timing.
- **Safety**: Failures can cause injury or environmental damage.
- **Interoperability**: Diverse protocols and vendors.
- **Data volume**: High-frequency sensor data generates massive datasets.
- **Cybersecurity**: Industrial systems are attractive targets for attackers.

## 10. Future Directions

- **5G private networks**: Ultra-reliable low-latency for industrial applications.
- **Time-sensitive networking (TSN)**: IEEE 802.1 standards for deterministic Ethernet.
- **AI at the edge**: Real-time ML inference on industrial edge devices.
- **Digital thread**: End-to-end digital representation from design to operation.
- **Autonomous systems**: Self-optimizing factories with minimal human intervention.

## 11. Worked Example: Energy Accounting in a Clustered WSN

LEACH-style clustering makes energy accounting concrete. Consider 200 sensor nodes scattered over a field, each generating 32-byte packets every 60 s, radio TX current 17 mA at 0 dBm, RX 18 mA, sleep 2 µA, and a 2000 mAh battery. In a flat (non-clustered) network every node transmits directly to a sink 500 m away: at typical 2.4 GHz path loss, each TX costs ~50 mJ, giving ~200 × (86400/60) × 50 mJ/day ≈ 14.4 kJ/day network-wide — battery life of weeks, not years.

Clustering changes the dominant cost. With 20 cluster heads, each head receives ~10 member packets (~RX cost each) and forwards one aggregated packet. Member nodes transmit only to their cluster head at ~50 m range — perhaps 5 mJ per TX — while heads bear a ~200 m link (~30 mJ). Rough energy per round: members 200×5 mJ + heads 20×(10×RX + 30 mJ) ≈ 1 J + 20×(10×60 mJ + 30 mJ)... the exact numbers vary, but the structural result is robust: clustering reduces per-node transmission energy by roughly the square of the distance ratio (free-space path loss ∝ d²), which is why multi-hop and clustering dominate WSN design. LEACH's random rotation of cluster-head duty exists precisely because the head pays the expensive long-range transmission, so rotating the role equalizes battery drain — a rare protocol designed around battery fairness rather than throughput.

## 12. Protocol Frame Anatomy: Modbus RTU

Modbus RTU is a master-slave serial protocol whose frame format is simple enough to hand-decode, which is why it persists in industrial plants decades after its introduction. A request to read holding register 40001 (address 0) from slave 1:

```
[Slave=0x01] [Func=0x03 Read Holding] [AddrHi=0x00] [AddrLo=0x00]
[QtyHi=0x00] [QtyLo=0x01] [CRC-Lo] [CRC-Hi]
```

The CRC-16 (polynomial 0x8005, reflected) covers all preceding bytes; a response echoes data plus the same CRC. Frames are delimited by ≥3.5 character-times of silence — no start/stop bytes beyond UART framing. This silence-delimited framing is the classic integration bug: at 9600 baud the inter-frame gap must exceed ~4 ms, and a master that responds too quickly merges frames. Modbus TCP replaces serial framing with MBAP (7-byte header: transaction ID, protocol ID, length, unit ID) over TCP port 502 — same application-layer function codes, different transport, which is why protocol converters are trivial but security properties differ completely (Modbus has no authentication; TCP merely adds reachability).

## 13. EtherCAT Frame Walkthrough

EtherCAT's "processing on the fly" deserves a concrete description because its real-time claims rest on it. A master broadcasts an Ethernet frame whose payload contains multiple datagrams addressed to different slaves. Each slave's ESC (EtherCAT Slave Controller) hardware reads only the datagrams addressed to it *while the frame passes through the device at wire speed* — the frame is not stored-and-forwarded at each hop. Input data is inserted and output data extracted on the fly; the frame returns to the master within one network traversal time (microseconds for a 100-device line at 100 Mbps). Cycle times of 100 µs–1 ms with jitter below 1 µs are routine, which is why EtherCAT dominates machine-control applications where PROFINET IRT or TSN compete. The engineering corollary: EtherCAT slaves require specialized ESC silicon (ET1100, LAN9252), and the protocol is master-centric — slaves cannot initiate communication, simplifying determinism but complicating peer-to-peer patterns.

## 14. Predictive Maintenance: A Worked Vibration Example

A bearing-failure prediction pipeline illustrates IIoT analytics end to end. A wireless vibration node samples a 3-axis accelerometer at 25.6 kHz for 1 s every hour, computes an FFT, and extracts band-energy features (e.g., energy in the BPFO/BPFI/BSF defect-frequency bands for a known bearing geometry). Raw data is ~150 KB/s — far too much for LPWAN — so the node ships only features (~200 bytes/report) to an MQTT broker feeding a threshold + ML model (e.g., a small gradient-boosted classifier trained on historical failure cases). Alert thresholds trade false-positive rate (unnecessary downtime) against detection lead time (enough weeks to schedule a repair). The feedback loop closes when maintenance actions are logged and used to retrain — the dataset's most valuable labels are the work orders, not the sensor streams.

## 15. Exercises

1. **Clustering math.** Recompute the Section-11 energy model for 50 m inter-node spacing and a 1000 m field diagonal with the sink at the center. Determine the optimal cluster count minimizing total network energy and explain why LEACH randomizes head selection.
2. **Modbus integration.** A plant has 32 RTU slaves at 9600 baud, each polled for 10 registers every 500 ms. Compute bus utilization and determine whether the polling cycle meets its deadline; propose Modbus TCP migration benefits and risks.
3. **EtherCAT timing.** For a 60-device EtherCAT line at 100 Mbps with 1 KB process data per cycle, estimate the minimum achievable cycle time and compare with a PROFINET IRT network of equivalent size. State the assumptions.
4. **PdM design.** Specify the sensor set, sampling rates, feature set, and alert policy for predictive maintenance of a 75 kW induction motor. Justify each choice against failure modes (bearing wear, rotor bar crack, insulation degradation).
5. **WSN lifetime.** A structural-health network of 300 nodes must operate 10 years unattended on 19 Ah batteries. Given measured per-node daily energy of 15 J (sensing + routing), determine feasibility and identify the two design changes with the largest lifetime impact.

## 16. Time-Sensitive Networking and Deterministic Industrial Ethernet

For IIoT applications needing hard real-time over standard Ethernet, IEEE 802.1 TSN (Time-Sensitive Networking) is the converging standard. TSN extends Ethernet with bounded latency and ultra-low jitter through several complementary mechanisms:

- **Time-aware shaper (802.1Qbv)**: gates queue transmission per a gate-control list synchronized to a network-wide clock, guaranteeing bounded latency for scheduled traffic classes — the mechanism that makes TSN competitive with EtherCAT's cycle times.
- **Frame preemption (802.1Qbu/802.3br)**: express frames can interrupt a preemptable frame mid-transmission, reducing blocking for high-priority control traffic from ~125 µs to ~1–2 µs at 1 Gbps.
- **Clock synchronization (802.1AS/gPTP)**: generalized PTP achieves sub-microsecond time sync across the network, the foundation for scheduled traffic.
- **Cyclic queuing/forwarding and per-stream filtering**: shape traffic at every hop rather than relying on endpoint configuration.

The architectural significance: TSN lets a single physical network carry control traffic (motion control, safety I/O) alongside best-effort IT traffic with provable isolation — the IEEE answer to the decades-old OT/IT convergence problem that EtherCAT, PROFINET IRT, and now TSN each address differently. Adoption is strongest in automotive (in-vehicle backbone networks) and process automation; machine builders still weigh TSN's switch cost and configuration complexity against proven fieldbus incumbents. For designers, the practical takeaway is that "industrial Ethernet" is no longer one thing: EtherCAT remains dominant in machine control, PROFINET in process/discrete automation, and TSN is the standards-track challenger whose ecosystem is still maturing.

## 17. Summary

Wireless sensor networks and industrial IoT represent the convergence of embedded sensing, wireless communication, and industrial automation. WSNs enable distributed environmental monitoring with energy-efficient routing and data aggregation. IIoT extends these concepts to manufacturing and infrastructure with industrial protocols (Modbus, OPC UA, EtherCAT), edge computing, and digital twins. Predictive maintenance and industrial security are critical applications, while challenges include legacy integration, real-time requirements, and cybersecurity. As Industry 4.0 matures, IIoT will continue to transform how physical assets are monitored, controlled, and optimized.

## 18. Worked Example: A LEACH-Style Clustering Round

To make clustering concrete, consider a 200-node soil-moisture WSN deployed over a 500 m × 500 m field. Nodes run a simplified LEACH (Low-Energy Adaptive Clustering Hierarchy) protocol in rounds:

1. **Cluster-head election**: each node draws a random number in [0,1); nodes whose value falls below a threshold `T(n)` become cluster heads for this round. `T(n)` incorporates the desired head count `k`, the fraction of nodes already heads `G`, and a per-node rotation factor so that over many rounds every node serves as head roughly equally — spreading the energy burden that cluster heads bear from long-range transmission to the base station.
2. **Advertisement**: heads broadcast a short beacon with their ID and cluster code at high power; non-heads choose the strongest received signal as their cluster, forming Voronoi-like cells.
3. **Cluster formation**: members send association requests to their chosen head on a TDMA schedule slot.
4. **Steady-state data phase**: the cluster operates for several frames using TDMA — each node transmits in its assigned slot, the head aggregates (e.g., computes a mean or only forwards outliers) and sends one long-range transmission to the base station. Members sleep between slots.
5. **Rotation**: after the data phase ends, a new round begins with new random elections.

LEACH's trade-off is explicit: randomized rotation avoids expensive global coordination but produces uneven clusters and can elect poorly placed heads; deterministic variants (seeded by node ID and round number) achieve reproducible schedules at the cost of predictability. Modern WSNs often replace LEACH with collection-tree protocols (CTP) or RPL-based IPv6 routing when interoperability with IP infrastructure matters more than the absolute minimum energy.

## 19. Comparison: MAC Protocol Families for WSNs

| Family | Example | Duty cycle | Collision handling | Best fit |
|---|---|---|---|---|
| Scheduled TDMA | TSCH/6TiSCH | Very low | None needed — slots assigned | Industrial monitoring, deterministic latency |
| CSMA/CA | Zigbee/BLE mesh | Low–medium | Listen-before-talk, backoff | General-purpose, moderate density |
| Preamble sampling | B-MAC | Very low | Long preamble, low duty rx | Ultra-low-power periodic sensing |
| Wake-up radio | RI-MAC class | Near-zero rx | On-demand wake | Event-driven, rare traffic |

The dominant design tension: scheduled protocols minimize energy but require network-wide time synchronization and topology management; contention protocols are simpler and self-organizing but spend energy on collisions and idle listening.

## 20. Exercises

1. For the LEACH round above with k = 5 desired heads among 200 nodes, compute the election threshold `T(n)` for a node that has never been head and for one that served in the previous round. How does the formula enforce fairness?
2. A TSCH network must deliver an alarm packet within 500 ms. Given a 10-slot superframe with 15 ms slots, what is the worst-case latency for a node that missed its slot this superframe? What superframe parameter would you tune?
3. Compare Modbus RTU and OPC UA on: addressing model, security model, bandwidth overhead, and suitability for a new brownfield vs. greenfield IIoT deployment.
4. Explain why EtherCAT's "processing on the fly" achieves low jitter without switches' store-and-forward buffering, and identify one scenario where EtherCAT is a poor fit.

## 21. Further Reading

- Heinzelman, W.R., Chandrakasan, A., Balakrishnan, H. (2000). "Energy-Efficient Communication Protocol for Wireless Microsensor Networks." *IEEE HICSS* — the original LEACH paper.
- Duquennoy, S. et al., "ORPL: Ordered Routing in Low-Power and Lossy Networks" — practical RPL alternative for WSNs.
- OPC Foundation, *OPC UA Part 1–5 specifications* — information modeling, services, and security architecture.
- Beck, M. et al., *EtherCAT Technology Group application notes* — distributed clock synchronization and the EtherCAT frame structure.
