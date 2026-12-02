---
id: emb-007
title: "Internet of Things (IoT)"
domain: "Embedded Systems"
subdomain: "Connected Systems"
abstract: "A survey of IoT architecture and technology: device connectivity, communication protocols (MQTT, CoAP, HTTP), cloud integration, edge computing, device management, security challenges, and the industrial transformation driven by connected embedded devices."
keywords: ["IoT", "MQTT", "CoAP", "edge computing", "device management", "LPWAN", "cloud", "connectivity", "smart home", "industrial IoT"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Shelby, Z. & Khan, C.K. (2014). 'The CoAP Protocol'. RFC 7252."
  - "OASIS MQTT Version 5.0 Specification (public)."
  - "ARM, STMicroelectronics, and Espressif IoT platform documentation."
  - "GSMA IoT connectivity reports (public)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["emb-001", "emb-002", "emb-008", "emb-009", "emb-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/37_EMBEDDED_SYSTEMS/07_internet_of_things.md
document_type: document
last_reviewed: 2026-11-25
---

# Internet of Things (IoT)

## 1. The IoT Paradigm

The Internet of Things represents the convergence of embedded systems, wireless connectivity, and cloud computing to create networks of intelligent, connected devices. An IoT system typically consists of:

- **IoT devices/endpoints**: Sensors, actuators, and embedded controllers that collect data and perform actions.
- **Connectivity**: Wireless or wired networks connecting devices to the internet or local networks.
- **IoT platform/gateway**: Software infrastructure for device management, data processing, and application integration.
- **Cloud services**: Data storage, analytics, machine learning, and application logic.
- **Applications**: User interfaces, dashboards, and business logic that leverage IoT data.

The IoT transforms embedded devices from isolated systems into networked participants in larger ecosystems, enabling remote monitoring, predictive maintenance, automation, and new business models.

## 2. IoT Device Architecture

### 2.1 Hardware Components

A typical IoT device includes:

- **Microcontroller/MPU**: ARM Cortex-M (low-power), Cortex-A (Linux-capable), or RISC-V.
- **Wireless connectivity**: Wi-Fi, Bluetooth Low Energy (BLE), cellular (LTE-M, NB-IoT, 5G), or LPWAN (LoRaWAN, Sigfox).
- **Sensors**: Environmental (temperature, humidity, pressure), motion (accelerometer, gyroscope), or domain-specific.
- **Actuators**: Relays, motors, valves, or displays for control.
- **Power**: Battery, energy harvesting, or mains power with power management.
- **Security**: Secure element, TPM, or software-based secure storage.

### 2.2 Software Stack

- **Firmware**: Bare-metal or RTOS-based, implementing sensors, connectivity, and application logic.
- **Connectivity stack**: TCP/IP, TLS/DTLS, and application protocol (MQTT, CoAP, HTTP).
- **OTA update**: Secure firmware update mechanism.
- **Device management**: Remote configuration, monitoring, and diagnostics.

## 3. Communication Protocols

### 3.1 MQTT (Message Queuing Telemetry Transport)

MQTT is the dominant IoT messaging protocol, designed for constrained devices and unreliable networks. It uses a publish-subscribe model where devices publish messages to topics and subscribers receive messages from topics.

Key features:
- **Lightweight**: Minimal overhead, suitable for low-bandwidth links.
- **Quality of Service (QoS)**: Three levels — at most once, at least once, exactly once.
- **Retained messages**: Broker stores last message for new subscribers.
- **Last Will and Testament**: Notification when device disconnects unexpectedly.
- **Persistent sessions**: Broker stores subscriptions for offline devices.

MQTT typically runs over TCP/TLS or WebSocket. Brokers include Mosquitto, HiveMQ, AWS IoT Core, Azure IoT Hub.

### 3.2 CoAP (Constrained Application Protocol)

CoAP is a RESTful protocol designed for constrained devices, using UDP instead of TCP. It supports GET, POST, PUT, DELETE methods and observes resources.

Key features:
- **UDP-based**: Lower overhead, no connection establishment.
- **Multicast support**: Efficient for many-to-many communication.
- **Observe extension**: Server can push updates to clients.
- **Block transfer**: For large payloads exceeding UDP limits.

CoAP is commonly used in industrial IoT and smart city applications.

### 3.3 HTTP/HTTPS

HTTP is used for IoT devices with sufficient resources, providing RESTful APIs and wide compatibility. HTTPS adds TLS encryption. However, HTTP is heavier than MQTT/CoAP and less suitable for constrained devices.

### 3.4 AMQP

Advanced Message Queuing Protocol provides enterprise-grade messaging with features like message queuing, routing, and transactions. Used in industrial IoT and enterprise integrations.

### 3.5 Proprietary Protocols

Many vendors use proprietary protocols optimized for their hardware: Zigbee, Z-Wave, Thread, LoRaWAN, and cellular protocols (MQTT-SN for MQTT over UDP).

## 4. Connectivity Technologies

### 4.1 Wi-Fi

802.11 b/g/n/ax provides high bandwidth (Mbps to Gbps) for IoT devices with power availability (mains-powered or large batteries). Used in smart home devices, industrial gateways, and video streaming.

### 4.2 Bluetooth Low Energy (BLE)

BLE 5.x provides low-power connectivity for wearables, beacons, and short-range IoT. Mesh networking (BLE Mesh) extends range through multi-hop communication.

### 4.3 Cellular IoT

- **LTE-M (Cat-M1)**: Lower bandwidth than full LTE, optimized for IoT. Supports mobility and voice.
- **NB-IoT (Cat-NB1)**: Narrowband, very low power, deep coverage. For stationary sensors.
- **5G RedCap**: Reduced capability 5G for cost-sensitive IoT.
- **2G/3G sunset**: Many regions phasing out 2G/3G, pushing devices to LTE-M/NB-IoT.

### 4.4 LPWAN (Low-Power Wide-Area Network)

- **LoRaWAN**: Long-range (km), low-power, unlicensed spectrum. Used for agriculture, smart cities, asset tracking.
- **Sigfox**: Ultra-narrowband, very low data rates, long battery life.
- **Weightless**: Open LPWAN standard for various frequency bands.

### 4.5 Gateway Architecture

Many IoT deployments use gateways that aggregate data from local sensors (Zigbee, BLE, LoRa) and forward to the cloud via Ethernet or cellular. Gateways provide local processing, protocol translation, and store-and-forward buffering.

## 5. IoT Platform and Cloud Integration

### 5.1 IoT Platforms

Major cloud IoT platforms:

- **AWS IoT Core**: Device management, rules engine, MQTT/HTTPS connectivity, Lambda integration.
- **Azure IoT Hub**: Device provisioning, twin models, IoT Edge for local processing.
- **Google Cloud IoT Core**: MQTT/HTTP connectivity, Pub/Sub integration.
- **IBM Watson IoT**: Device management, analytics, blockchain integration.
- **ThingsBoard**: Open-source IoT platform with device management, dashboards, and rule engine.
- **Particle**: IoT platform with device OS, cellular connectivity, and cloud services.

### 5.2 Edge Computing

Edge computing brings processing closer to the data source, reducing latency, bandwidth, and cloud dependency. IoT edge architectures include:

- **Edge gateways**: Local aggregation, protocol translation, and filtering.
- **Edge analytics**: Local ML inference for real-time decisions.
- **Fog computing**: Intermediate layer between edge and cloud for distributed processing.
- **Mist computing**: Processing at the sensor node itself.

### 5.3 Data Pipeline

Typical IoT data flow:
1. Sensors collect data.
2. Device firmware processes and transmits via MQTT/CoAP/HTTP.
3. Cloud platform ingests, stores, and processes data.
4. Analytics/ML generates insights.
5. Applications present data to users or trigger actions.

## 6. Device Management and Lifecycle

### 6.1 Provisioning

IoT devices need secure provisioning to join the network:

- **Pre-shared keys**: Factory-programmed credentials.
- **Claiming process**: Device connects to a claiming service, receives unique credentials.
- **X.509 certificates**: Device identity certificates for mutual TLS authentication.
- **Zero-touch provisioning**: Automated provisioning without manual intervention.

### 6.2 Remote Management

- **Device shadow/twin**: Cloud maintains desired and reported state for each device.
- **OTA updates**: Secure firmware updates over the air.
- **Monitoring**: Device health, connectivity status, battery level, error logs.
- **Configuration**: Remote parameter updates without physical access.

### 6.3 Fleet Management

Large-scale IoT deployments require fleet management:
- **Device inventory**: Track all deployed devices.
- **Batch operations**: Update firmware or configuration for many devices simultaneously.
- **Geolocation**: Track device location for asset management.
- **Lifecycle management**: Provision, operate, update, and decommission devices.

## 7. Security Challenges

IoT security is a critical concern due to:

- **Constrained resources**: Limited memory, processing, and energy for security.
- **Long lifetimes**: Devices may operate for 10+ years, outlasting security updates.
- **Physical access**: Devices in public spaces are vulnerable to tampering.
- **Heterogeneous ecosystem**: Diverse devices, protocols, and vendors.

### 7.1 Security Mechanisms

- **Secure boot**: Verify firmware integrity at boot.
- **Hardware root of trust**: Secure element or TPM for key storage.
- **Mutual TLS**: Authenticate both device and server.
- **Message encryption**: TLS/DTLS for transport security.
- **Device authentication**: Unique device identity and certificates.
- **Access control**: Role-based access to device functions.
- **Security updates**: OTA security patches.

### 7.2 Known Vulnerabilities

- **Default credentials**: Many devices ship with weak default passwords.
- **Unencrypted communication**: Some protocols lack encryption.
- **Insecure OTA**: Firmware updates without signature verification.
- **Side-channel attacks**: Power analysis, timing attacks on cryptographic operations.

## 8. IoT Applications and Use Cases

### 8.1 Smart Home

- **Smart lighting**: Wi-Fi/BLE bulbs with scheduling and remote control.
- **Smart thermostats**: Learning thermostats (Nest, Ecobee) for energy savings.
- **Smart security**: Cameras, door locks, sensors with cloud monitoring.
- **Voice assistants**: Alexa, Google Home as IoT hubs.

### 8.2 Industrial IoT (IIoT)

- **Predictive maintenance**: Vibration, temperature, and current sensors predict equipment failure.
- **Asset tracking**: Real-time location and condition monitoring.
- **Process optimization**: Sensor data optimizes manufacturing processes.
- **Digital twins**: Virtual replicas of physical assets for simulation and optimization.

### 8.3 Smart Cities

- **Smart parking**: Sensors detect available parking spaces.
- **Waste management**: Fill-level sensors optimize collection routes.
- **Environmental monitoring**: Air quality, noise, and weather sensors.
- **Smart lighting**: Adaptive street lighting based on occupancy and ambient light.

### 8.4 Agriculture

- **Precision farming**: Soil moisture, temperature, and nutrient sensors optimize irrigation and fertilization.
- **Livestock monitoring**: Wearable sensors track animal health and location.
- **Greenhouse automation**: Climate control for optimal growing conditions.

### 8.5 Healthcare

- **Remote patient monitoring**: Wearable sensors track vital signs.
- **Medication adherence**: Smart pill bottles with reminders.
- **Asset tracking**: Track medical equipment and supplies.

## 9. IoT Standards and Interoperability

- **MQTT**: OASIS standard for messaging.
- **CoAP**: IETF RFC for constrained devices.
- **Thread**: IPv6-based mesh networking for smart home.
- **Matter (Project CHIP)**: Industry standard for smart home interoperability.
- **LoRaWAN**: LoRa Alliance standard for LPWAN.
- **OneM2M**: Global standard for machine-to-machine communication.

## 10. Challenges and Future Directions

- **Interoperability**: Lack of universal standards leads to fragmentation.
- **Scalability**: Managing millions of devices requires robust platforms.
- **Security**: Protecting constrained devices from evolving threats.
- **Privacy**: Data collection and usage concerns.
- **Energy efficiency**: Extending battery life for remote devices.
- **Edge AI**: Moving intelligence closer to the data source.
- **5G integration**: Ultra-reliable low-latency communication for critical IoT.

## 11. Worked Example: A Smart-Sensor Data Path End to End

Trace one temperature reading through a realistic IoT deployment to expose the engineering at each hop. A battery-powered environmental sensor wakes every 10 minutes, reads a BME280 over I2C (Section 6.1), formats a JSON payload `{"temp":21.4,"hum":45.2,"ts":1730000000}` (~45 bytes), and publishes over MQTT.

**Hop 1 — Device.** On NB-IoT, attaching to the network takes 10–60 s if the device must do a full attach; practical designs use PSM/eDRX to keep the radio registered, reducing per-report energy to ~0.1–1 J. MQTT over TLS adds a handshake only at session start; with a persistent session and keepalive, each report is a single PUBLISH packet (~60 bytes on the wire) at QoS 1 — roughly 0.5 s of radio-on time.

**Hop 2 — Broker/Platform.** AWS IoT Core (or a self-hosted Mosquitto + rule engine) receives the publish, matches topic `sensors/env/42/temp`, and routes to a rule that writes to Timestream/InfluxDB and optionally invokes a Lambda. Broker processing latency is typically tens of milliseconds.

**Hop 3 — Analytics.** A scheduled query or stream processor computes a 1-hour rolling average and compares against thresholds. Cold-path analytics in the cloud add seconds of latency; anything requiring faster response belongs at the edge (Section 5.2) — e.g., a local gateway running the same rule on-device.

**Hop 4 — Application.** A dashboard polls an API or receives a WebSocket push. Total user-perceived latency: ~1–3 s for cloud path, dominated by network scheduling rather than compute. The energy budget is the real constraint: at ~0.5 J per report every 600 s, average power is <1 mW — inside a 2×AA budget for years only if sleep current stays under ~5 µA, which loops back to the power-management discipline of emb-010.

## 12. MQTT Packet Anatomy

MQTT's wire format is worth understanding at byte level because constrained-device engineers debug at this layer. The fixed header starts with a packet type (4 bits) and flags (4 bits), followed by a remaining-length varint (1–4 bytes). A QoS 1 PUBLISH to topic `a/b` with a 10-byte payload encodes as: type byte `0x32`, remaining length `0x11`, topic length `0x00 0x03`, topic bytes, packet identifier `0x00 0x0A`, payload — about 16 bytes total. QoS 2 adds a four-way handshake (PUBREC/PUBREL/PUBCOMP) for exactly-once semantics, tripling message overhead — rarely justified on metered LPWAN links where QoS 1 plus application-level idempotency is the standard engineering trade-off. MQTT v5 adds properties (user properties, subscription identifiers, message expiry) and reason codes, improving diagnosability at the cost of slightly larger headers.

## 13. Interoperability in Practice: Matter and Thread

Smart-home interoperability illustrates the standards problem acutely. Matter (backed by Apple, Google, Amazon, Samsung) defines an application-layer data model and commissioning flow; Thread provides the IPv6 mesh transport beneath it. A Matter device embeds a Thread stack, a BLE commissioning interface for onboarding, and a certified data-model implementation — a heavy software burden that is why Matter modules (e.g., Silicon Labs MG24, Nordic nRF54L) exist as pre-certified combo chips. The engineering lesson generalizes: protocol standards reduce *semantic* fragmentation but concentrate *implementation* complexity in certified modules, pushing differentiation back to the application layer.

## 14. Exercises

1. **Energy budget.** Compute the five-year battery feasibility of the Section-11 sensor if each report costs 0.8 J and the device sleeps at 4 µA average. What is the maximum allowable report energy for a 2×AA (10 Wh) budget, and which design knob (report interval, PSM window, payload size) buys the most energy?
2. **MQTT QoS choice.** For each of: (a) fire-alarm sensor, (b) smart-meter reading, (c) firmware version beacon — choose QoS 0/1/2 and justify considering LPWAN cost per byte and consequence of loss/duplication.
3. **Protocol selection.** A factory needs 500 vibration sensors streaming 1 kHz summaries to a local dashboard with <100 ms latency, no internet dependency. Compare MQTT-over-TCP broker, raw UDP/CoAP, and a time-triggered fieldbus (EtherCAT/CANopen) on latency, infrastructure, and determinism.
4. **Security review.** List the attack surface of the Section-11 deployment (device, broker, TLS, OTA) and specify which mechanism addresses each threat: credential theft, rogue device join, broker compromise, downgrade attack on TLS.
5. **Capacity planning.** A city deploys 50,000 NB-IoT parking sensors reporting hourly. Estimate daily message volume, broker/storage sizing, and whether a single-region cloud deployment suffices or geo-distribution is needed. Identify the first scaling bottleneck.

## 15. OTA Update Engineering in Depth

Over-the-air updates are where IoT security and reliability engineering collide most visibly. A production-grade OTA pipeline has six stages, each with failure modes that have caused real-world incidents:

1. **Image build and signing**: firmware is built reproducibly (ideally bit-for-bit), then signed with an offline key. The private key never touches CI in plaintext — HSM or KMS-backed signing is standard practice after multiple supply-chain breaches.
2. **Delta vs full images**: delta updates (bsdiff, Courgette-style) reduce download size 5–10× on LPWAN links but complicate verification; most constrained devices use full images with compression.
3. **Download with resume**: chunked download with per-chunk CRC and resume-from-offset, because LPWAN links drop mid-transfer routinely. A 500 KB image at 10 kbps takes ~7 minutes — interruptions are the norm, not the exception.
4. **Verification before swap**: signature check (ECDSA-P256 verify ~15 ms on M4 with accelerator), version anti-rollback check against a monotonic counter in OTP/secure storage, and image-size sanity checks — all performed *before* any flash is erased.
5. **Atomic swap**: A/B partitions or a bootloader-managed swap flag ensure that a power loss mid-update leaves a bootable image; the classic bricked-device failure is erasing the running image before the new one is verified.
6. **Rollback and reporting**: if the new firmware fails a self-test or crashes within a watchdog window, the bootloader reverts and reports the failure reason to the fleet manager — turning field failures into telemetry rather than truck rolls.

The engineering lesson: OTA is a distributed-systems problem disguised as a firmware feature. Devices number in the millions, connectivity is intermittent, and a bad image can brick a fleet — so staged rollouts (1% → 10% → 100% with soak time), canary cohorts, and per-device rollback are standard fleet-management practice, not optional extras.

## 16. Summary

The Internet of Things represents a fundamental shift in how embedded systems interact with the world — from isolated devices to networked, intelligent participants in larger ecosystems. Communication protocols like MQTT and CoAP enable efficient data exchange, while cloud platforms provide scalability and analytics. Connectivity technologies from Wi-Fi to LPWAN serve diverse use cases, and security mechanisms protect against evolving threats. As IoT continues to grow, it will drive innovation in edge computing, AI integration, and sustainable connectivity, transforming industries from manufacturing to healthcare to agriculture.

## 17. Deep Dive: MQTT vs. CoAP Message Flows

The two dominant IoT application protocols make opposite design bets, and a worked comparison clarifies when each wins.

**MQTT publish flow.** A temperature sensor connects to a broker over TCP, sends CONNECT with a keep-alive interval and clean-session flag, subscribes or publishes to `building/floor3/temp`. Each PUBLISH carries a topic, QoS level (0 at-most-once, 1 at-least-once with PUBACK, 2 exactly-once with PUBREC/PUBREL/PUBCOMP), and a retained flag so late-joining subscribers receive the last known value. The broker is a rendezvous point: it holds no application logic but provides store-and-forward, last-will messages (a sensor that dies unexpectedly publishes a "offline" notification), and topic wildcards (`building/+/temp`) for flexible subscription trees. MQTT's strengths are its mature ecosystem, broker-mediated decoupling of producer and consumer lifetimes, and QoS 2 semantics for exactly-once delivery where needed.

**CoAP request flow.** The same sensor sends a confirmable (CON) POST to `coap://gateway/telemetry` with a compact binary payload. If no ACK arrives within the retransmission timeout (default ~2 s, exponential backoff up to four retries), the client resends; a NON message trades reliability for latency. Responses can be piggybacked on the ACK or sent separately. CoAP fits request/response polling and observe-notification patterns natively and runs over UDP, which matters on lossy links where TCP's head-of-line blocking and connection state are liabilities. Its observe extension lets a server push changed resource representations — a poor-man's publish/subscribe without a broker.

**Decision rule.** MQTT wins when many-to-many fan-out, retained state, and rich QoS are required and a broker is acceptable (smart home, telemetry fleets). CoAP wins for constrained, sleepy devices doing request/response or observe against a known server, and for networks where UDP's statelessness saves memory and power. Many real deployments use both: CoAP/LwM2M for device management and MQTT for application telemetry — a common hybrid in cellular IoT fleets.

## 18. Worked Example: Sizing an MQTT Fleet

Consider 10,000 smart electricity meters reporting every 15 minutes over a carrier NB-IoT network to a single AWS-IoT-style broker. Each reading is a small JSON payload (~120 bytes) published at QoS 1. Average throughput is trivially small — roughly 11 messages/second fleet-wide — but the *connection* behavior dominates: each meter must register on the network, possibly re-register after PSM wake cycles, and sustain a TLS session or DTLS-equivalent channel. Engineering practice therefore sizes for connection churn (reconnect storms after carrier maintenance windows), broker session memory, and rule-engine evaluation cost rather than raw message bandwidth. Staggering reporting windows (each meter gets a jittered slot in the 15-minute window) prevents synchronized bursts that would overwhelm broker connection limits — a classic IoT scaling lesson analogous to the thundering-herd problem in web services.

## 19. Exercises

1. Trace the MQTT packet exchange for a QoS 2 publish that is duplicated because the PUBREC was lost. Why does exactly-once hold even with retransmission?
2. Compare the energy cost of a CoAP CON request with one retransmission versus an MQTT QoS 1 publish over a metered LTE-M link. Which protocol property dominates battery drain here?
3. Design a topic hierarchy for a building-management system supporting per-floor temperature, occupancy, and alarm subscriptions with wildcard policies that prevent a tenant from subscribing to another tenant's data.
4. A fleet uses MQTT over TLS 1.3 on devices with 256 KB RAM. Identify the handshake memory cost drivers and two mitigations (session resumption, smaller cipher suites) with their security trade-offs.

## 20. Further Reading

- Hunkeler, U. et al., "MQTT-S — A Publish/Subscribe Protocol for Wireless Sensor Networks" — the design rationale behind MQTT's minimalism.
- Shelby, Z. (2014). *Constrained Application Protocol (CoAP)* — RFC 7252 and companion drafts on observe/block-wise transfer.
- 3GPP TR 45.820 and vendor coverage studies — LTE-M vs. NB-IoT capacity and coverage trade-offs for cellular IoT.
- AWS IoT / Azure IoT device-shadow documentation — canonical examples of the device-shadow pattern for desired-vs-reported state synchronization.
