---
id: protocols-db-index
title: "Protocol Database Index"
domain: protocol_database
subdomain: index
abstract: "Index of the protocol database - organized by layer and category for quick reference."
keywords: [protocol, index, network, database]
agent: agent_networks_web
created: "2026-11-24"
version: "0.1"
sources: ["protocols_db.json"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/53_PROTOCOL_DATABASE/INDEX.md
document_type: index
last_reviewed: 2026-11-24
---

# Protocol Database Index




## By Layer

### Transport (L4)
- **TCP** - Reliable ordered byte-stream delivery (`tcp`)
- **UDP** - Minimal datagram service (`udp`)
- **QUIC** - Multiplexed secure transport over UDP (`quic`)
- **SCTP** - Multistreamed, multihomed reliable transport (`sctp`)

### Network (L3)
- **IPv4** - 32-bit addressing, connectionless datagrams (`ipv4`)
- **IPv6** - 128-bit addressing, simplified header (`ipv6`)
- **ICMP** - Network control messages, error reporting (`icmplike_ping`)
- **IPsec** - Network-layer security (AH/ESP/IKE) (`ipsec`)
- **WireGuard** - Modern VPN protocol (`wireguard`)
- **IKEv2** - Internet Key Exchange for IPsec/mobile VPN (`ikev2`)
- **IS-IS** - Link-state IGP for SP/data-center networks (`isis`)
- **VRRP/HSRP/GLBP** - First-hop router redundancy (`vrrp`)

### Data Link (L2)
- **Ethernet (IEEE 802.3)** - LAN framing, MAC addressing (`ethernet8023`)
- **Wi-Fi (IEEE 802.11)** - Wireless LAN, CSMA/CA (`wifi80211`)
- **LLDP** - Link-layer neighbor discovery (`lldp`)
- **STP** - Spanning tree, loop prevention (`stp`)

### Application (L7)
- **HTTP/1.1** - Hypertext transfer protocol (`http1_1`)
- **HTTP/2** - Binary multiplexed HTTP over TCP (`http2`)
- **HTTP/3** - HTTP over QUIC (`http3`)
- **TLS 1.3** - Transport layer security (`tls13`)
- **DNS** - Domain name resolution (`dns`)
- **DHCP** - Dynamic host configuration (`dhcp`)
- **BGP** - Inter-AS routing (`bgp`)
- **OSPF** - Interior gateway routing (`ospf`)
- **SMTP** - Email transmission (`smtp`)
- **IMAP** - Email access (`imap`)
- **POP3** - Email retrieval (`pop3`)
- **MQTT** - IoT pub/sub messaging (`mqtt`)
- **gRPC** - High-performance RPC (`grpc`)
- **WebSocket** - Persistent bidirectional communication (`websocket`)
- **SSH** - Secure remote access (`ssh`)
- **NTP** - Clock synchronization (`ntp`)
- **RTP** - Real-time media streaming (`rtp`)
- **AMQP** - Enterprise message queuing (`amqp`)
- **OAuth 2.0/OIDC** - Delegated authorization/authentication (`oauth2_oidc`)
- **RADIUS** - Network access authentication (`radius`)
- **SNMP** - Network management (`snmp`)
- **NetFlow/IPFIX/sFlow** - Traffic flow monitoring (`netflow_ipfix`)

### Real-Time Media & NAT Traversal
- **RTCP** - RTP control: loss/jitter/RTT reports (`rtcp`)
- **STUN** - NAT reflexive address discovery (`stun`)
- **TURN** - Relay for failed P2P connectivity (`turn`)
- **WebRTC** - Browser real-time A/V/data framework (`webrtc`)

### IoT & Low-Power Protocols
- **CoAP** - REST-like UDP protocol for constrained devices (`coap`)
- **Zigbee** - 802.15.4 mesh home automation (`zigbee`)
- **Z-Wave** - Sub-GHz mesh home automation (`zwave`)
- **LoRaWAN** - LPWAN star-of-stars IoT (`lorawan`)

### Authentication & Federation
- **Kerberos** - Ticket-based SSO authentication (`kerberos`)
- **SAML 2.0** - XML assertion federation (`saml`)
- **TACACS+** - Device AAA with command authorization (`tacacsplus`)
- **mTLS** - Mutual TLS client+server authentication (`mtls`)

### Synchronization & Discovery
- **mDNS** - Multicast DNS zero-config discovery (`mdns`)
- **PTP** - Precision Time Protocol sub-microsecond sync (`ptp`)

### Cellular Core
- **5G SBI/NGAP/GTP** - 5G service-based architecture, RAN control, user plane (`ngap_sbi`)

## By Category

### Core Internet Protocols
TCP, UDP, IPv4, IPv6, ICMP, DNS, DHCP, HTTP/1.1, HTTP/2, HTTP/3, TLS 1.3, QUIC

### Routing Protocols
BGP, OSPF, IS-IS

### Link-Layer Protocols
Ethernet (802.3), Wi-Fi (802.11), LLDP, STP

### Real-Time Media & Traversal
RTP, RTCP, WebRTC, STUN, TURN

### IoT / LPWAN
MQTT, CoAP, AMQP, Zigbee, Z-Wave, LoRaWAN

### Email Protocols
SMTP, IMAP, POP3

### Messaging/IoT
MQTT, AMQP, gRPC

### Real-Time Communication
WebSocket, RTP

### Security Protocols
TLS 1.3, mTLS, IPsec, IKEv2, WireGuard, SSH, OAuth 2.0/OIDC, SAML 2.0, Kerberos, RADIUS, TACACS+

### Network Management
SNMP, NetFlow/IPFIX/sFlow, LLDP, VRRP/HSRP/GLBP

### Other
NTP (time sync), PTP (precision sync), mDNS (zero-config discovery), 5G SBI/NGAP/GTP (cellular core)

## Quick Reference

| Protocol | Transport | Port(s) | Primary Use |
|----------|-----------|---------|-------------|
| TCP | - | varies | Reliable streams |
| UDP | - | varies | Datagrams |
| QUIC | UDP | 443 | HTTP/3 transport |
| HTTP/1.1 | TCP | 80, 443 | Web requests |
| HTTP/2 | TCP | 443 | Web requests (binary) |
| HTTP/3 | QUIC/UDP | 443 | Web requests (QUIC) |
| TLS 1.3 | TCP/QUIC | 443+ | Encryption |
| DNS | UDP/TCP | 53 | Name resolution |
| DHCP | UDP | 67/68 | IP config |
| BGP | TCP | 179 | Inter-AS routing |
| OSPF | IP proto 89 | - | Intra-AS routing |
| SMTP | TCP | 25, 587, 465 | Email send |
| IMAP | TCP | 143, 993 | Email access |
| POP3 | TCP | 110, 995 | Email retrieve |
| MQTT | TCP | 1883, 8883 | IoT messaging |
| gRPC | HTTP/2/TCP | varies | RPC |
| WebSocket | TCP | 80, 443 | Real-time |
| SSH | TCP | 22 | Remote access |
| IPsec | IP proto 50/51 | - | VPN/security |
| WireGuard | UDP | 51820 | VPN |
| NTP | UDP | 123 | Time sync |
| RTP | UDP | dynamic | Media streaming |
| AMQP | TCP | 5672, 5671 | Message queuing |
| OAuth/OIDC | HTTPS | 443 | Auth |
| RADIUS | UDP | 1812/1813 | Network auth |
| SNMP | UDP | 161/162 | Network mgmt |
| NetFlow | UDP | 2055/4739/6343 | Flow monitoring |
| ICMP | IP proto 1 | - | Network control |
| LLDP | Ethernet | - | Neighbor discovery |
| STP | Ethernet | - | Loop prevention |
| SCTP | IP proto 132 | varies | Multistream reliable transport |
| IKEv2 | UDP | 500, 4500 | IPsec key exchange/VPN |
| IS-IS | Link layer | - | IGP (SP/DC) |
| VRRP | IP proto 112 | mcast | Gateway redundancy |
| RTCP | UDP | dynamic | Media session control |
| STUN | UDP/TCP/TLS | 3478/5349 | NAT address discovery |
| TURN | UDP/TCP/TLS | 3478/5349 | NAT relay |
| WebRTC | UDP/TCP | dynamic | Browser real-time media |
| CoAP | UDP/TCP | 5683/5684 | Constrained REST |
| Zigbee | 802.15.4 | - | 2.4 GHz mesh IoT |
| Z-Wave | G.9959 | - | Sub-GHz mesh IoT |
| LoRaWAN | LoRa PHY | ISM bands | LPWAN IoT |
| TACACS+ | TCP | 49 | Device AAA |
| Kerberos | TCP/UDP | 88 | Ticket SSO auth |
| SAML 2.0 | HTTPS | 443 | XML federation |
| mTLS | TCP | 443+ | Mutual TLS auth |
| mDNS | UDP | 5353 | Local discovery |
| PTP | UDP | 319/320 | Precision time sync |
| 5G SBI | HTTP/2/TLS | 443 | 5G core services |

## Usage

See `protocols_db.json` for full details on each protocol including RFC references, message formats, reliability guarantees, security properties, and related protocols.
