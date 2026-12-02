---
id: cl-06-cloud-networking
title: "Cloud Networking"
domain: cloud-computing
subdomain: infrastructure
description: "Networking in the cloud: Virtual Private Clouds (VPC), subnets, route tables, security groups, network ACLs, load balancers, NAT gateways, VPN and Direct Connect, DNS, and hybrid connectivity. Covers AWS, Azure, and GCP networking primitives and best practices for secure, scalable cloud networks."
abstract: "This treatise examines cloud networking fundamentals. It develops Virtual Private Clouds (VPC/VNet)—isolated virtual networks with subnets, route tables, and internet gateways—then covers security controls: security groups (stateful firewall), network ACLs (stateless), and private subnets. It examines load balancing (ALB/NLB/CLB on AWS, Application Gateway on Azure, Cloud Load Balancing on GCP), NAT gateways for outbound-only access, and hybrid connectivity (VPN, AWS Direct Connect, Azure ExpressRoute, GCP Interconnect). It discusses DNS (Route 53, Azure DNS, Cloud DNS), VPC peering, transit gateways, and service endpoints. It provides best practices for segmentation, high availability, and security."
keywords: [VPC, cloud networking, subnets, security groups, load balancer, VPN, Direct Connect, hybrid cloud]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "AWS VPC documentation; Azure Virtual Network documentation; GCP VPC documentation"
  - "AWS Direct Connect documentation; Azure ExpressRoute documentation"
  - "RFC 1918 private addressing; AWS Well-Architected Framework"
evidence_class: officially_specified
related: [cl-07-security, cl-09-hybrid-multi-cloud, cl-03-containers]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/23_CLOUD_COMPUTING/06_cloud_networking.md
document_type: document
last_reviewed: 2026-11-25
---

# Cloud Networking

## 1. Virtual Private Clouds

A **Virtual Private Cloud (VPC)** (AWS), **Virtual Network (VNet)** (Azure), or **VPC** (GCP) is an isolated virtual network within the cloud provider's infrastructure.

### 1.1 Components

- **VPC CIDR**: IP address range (e.g., `10.0.0.0/16`).
- **Subnets**: smaller CIDR blocks within VPC (e.g., `10.0.1.0/24`); span one AZ.
- **Route tables**: determine traffic routing between subnets, internet, other VPCs.
- **Internet Gateway (IGW)**: connects VPC to internet; only for public subnets.
- **NAT Gateway**: allows private subnets outbound internet access without inbound.
- **VPC Peering**: connect two VPCs (same or different accounts/regions).
- **Transit Gateway**: hub-and-spoke for multiple VPCs.
- **VPC Endpoints**: private connectivity to AWS services without internet.

### 1.2 Example: AWS VPC

```hcl
resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
}

resource "aws_subnet" "public" {
  vpc_id     = aws_vpc.main.id
  cidr_block = "10.0.1.0/24"
  availability_zone = "us-east-1a"
  map_public_ip_on_launch = true
}

resource "aws_subnet" "private" {
  vpc_id     = aws_vpc.main.id
  cidr_block = "10.0.2.0/24"
  availability_zone = "us-east-1a"
}

resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.main.id
}

resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id
  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }
}
```

## 2. Security Controls

### 2.1 Security Groups (AWS) / NSGs (Azure) / Firewall Rules (GCP)

Stateful firewall at instance/enforcement point level:
- **Inbound rules**: allowed source → destination port/protocol.
- **Outbound rules**: allowed destination port/protocol.
- **Stateful**: return traffic automatically allowed.

Example: allow HTTP/HTTPS inbound, all outbound:

```hcl
resource "aws_security_group" "web" {
  vpc_id = aws_vpc.main.id
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
```

### 2.2 Network ACLs (AWS)

Stateless firewall at subnet level:
- **Stateless**: return traffic must be explicitly allowed.
- **Ordered rules**: first match wins.
- **Default deny**: implicit deny at end.

Use NACLs for subnet-level controls; security groups for instance-level.

### 2.3 Private Subnets

Subnets without internet gateway route; instances get private IPs only. Use NAT gateway for outbound internet access (patching, API calls).

## 3. Load Balancing

### 3.1 Types

- **Application Load Balancer (ALB)**: HTTP/HTTPS; layer 7; path/host routing.
- **Network Load Balancer (NLB)**: TCP/UDP; layer 4; ultra-low latency.
- **Classic Load Balancer (CLB)**: legacy; HTTP/TCP.
- **Azure Application Gateway**: layer 7; WAF integration.
- **Azure Load Balancer**: layer 4.
- **GCP Cloud Load Balancing**: global HTTP(S), TCP/UDP, SSL proxy.

### 3.2 High Availability

Load balancers distribute traffic across multiple instances/AZs; health checks remove unhealthy targets; cross-zone load balancing for AZ failure tolerance.

## 4. NAT and Outbound Access

Private subnets can't reach internet directly. **NAT Gateway** provides outbound-only internet access:
- Private instances initiate outbound connections (API calls, patches).
- Internet can't initiate inbound connections.
- NAT gateway is managed, highly available, billed per GB processed.

## 5. Hybrid Connectivity

### 5.1 VPN

- **Site-to-Site VPN**: IPsec tunnel between on-prem and cloud VPC.
- **Client VPN**: individual user access.
- **Pros**: easy setup, low cost.
- **Cons**: limited bandwidth, internet-dependent, higher latency.

### 5.2 Dedicated Connections

- **AWS Direct Connect**: private connection to AWS; 1Gbps–100Gbps.
- **Azure ExpressRoute**: private connection to Azure.
- **GCP Cloud Interconnect**: private connection to GCP.
- **Pros**: higher bandwidth, lower latency, more reliable than VPN.
- **Cons**: higher cost, longer provisioning, physical connection required.

### 5.3 Use Cases

- **Hybrid cloud**: burst to cloud, keep sensitive data on-prem.
- **Data center migration**: gradual move to cloud.
- **Latency-sensitive**: dedicated connection for low latency.

## 6. DNS

- **Route 53 (AWS)**: authoritative DNS; health checks; routing policies (simple, weighted, latency, failover, geolocation).
- **Azure DNS**: integrates with Azure resources; alias records.
- **Cloud DNS (GCP)**: managed DNS; DNSSEC support.

Private DNS: Route 53 private hosted zones, Azure Private DNS, Cloud DNS private zones for internal service discovery.

## 7. Advanced Patterns

### 7.1 VPC Peering

Connect two VPCs directly; non-transitive (A↔B, B↔C doesn't give A↔C). Use for simple multi-VPC architectures.

### 7.2 Transit Gateway

Hub-and-spoke: central transit gateway connects multiple VPCs; scalable, transitive routing.

### 7.3 VPC Endpoints

Private connectivity to AWS services (S3, DynamoDB) without internet gateway or NAT; reduces data transfer costs, improves security.

### 7.4 Service Mesh

Istio, Linkerd for service-to-service communication within cluster; mTLS, traffic management, observability.

## 8. Best Practices

- **Segment networks**: public subnets for load balancers; private for app; database subnets isolated.
- **Least privilege**: restrict security group rules; deny by default.
- **Multi-AZ**: deploy across availability zones for HA.
- **Monitor flow logs**: VPC flow logs for traffic analysis, security auditing.
- **Use managed services**: NAT gateway, load balancers instead of self-managed.
- **IPv6**: dual-stack for future-proofing.
- **Tag resources**: for cost allocation, ownership, automation.

## 9. Summary

Cloud networking provides isolated virtual networks (VPC/VNet) with subnets, route tables, and security controls. Security groups and NACLs provide layered firewalling; load balancers distribute traffic; NAT gateways enable outbound-only access; VPN and dedicated connections enable hybrid architectures. Best practices: segment networks, least privilege, multi-AZ deployment, and comprehensive monitoring. Cloud networking is the foundation for secure, scalable cloud applications.

## 10. Virtual Private Clouds (VPC) in Depth

A Virtual Private Cloud (VPC) is a logically isolated virtual network within a cloud provider's infrastructure. It provides control over IP addressing, subnets, route tables, and network gateways. Each major provider has its equivalent:

- **AWS VPC**: Virtual Private Cloud with subnets, route tables, internet gateways, NAT gateways, VPC endpoints, and VPC peering.
- **Azure Virtual Network (VNet)**: Subnets, route tables (UDR), NAT gateways, Azure Private Link, VNet peering.
- **GCP VPC Network**: Subnets, routes, Cloud NAT, Private Service Connect, VPC peering.

### VPC CIDR Planning

VPC CIDR blocks should be planned carefully to avoid overlaps, especially for multi-cloud or hybrid scenarios. RFC 1918 private address ranges:

- `10.0.0.0/8` — 16.7 million addresses
- `172.16.0.0/12` — 1 million addresses
- `192.168.0.0/16` — 65,536 addresses

Best practices:
- Allocate non-overlapping CIDR blocks per environment and per VPC.
- Use `/16` for large VPCs, `/20`–`/24` for small ones.
- Plan for future growth; don't allocate the entire `10.0.0.0/8` to one VPC.
- Document CIDR allocations in a central registry.

### Subnets

Subnets divide a VPC CIDR into smaller blocks. Each subnet resides in a single Availability Zone (AZ). Common patterns:

- **Public subnets**: Have a route to the internet gateway; instances can have public IPs. Used for load balancers, bastion hosts, NAT gateways.
- **Private subnets**: No direct internet route; instances use NAT gateways for outbound access. Used for application servers, databases.
- **Database subnets**: Dedicated subnets for managed databases (RDS, Azure SQL, Cloud SQL). Often restricted security groups.

A typical 3-tier architecture uses public subnets for load balancers, private subnets for application servers, and database subnets for databases—each spanning multiple AZs for high availability.

### Route Tables

Route tables control traffic flow within and outside the VPC. Each subnet is associated with a route table. Routes can point to:
- Internet gateway (IGW): for public internet access.
- NAT gateway: for outbound-only internet access from private subnets.
- VPC peering connection: for traffic to another VPC.
- Transit gateway: for traffic to multiple VPCs or on-premises.
- Virtual private gateway (VGW): for VPN/Direct Connect to on-premises.
- VPC endpoints: for AWS services without traversing the internet.

## 11. Security Controls: Security Groups and NACLs

### Security Groups

Security groups are **stateful** firewalls attached to network interfaces (ENIs). They control inbound and outbound traffic at the instance level. Key properties:

- Rules are allow-only (no explicit deny).
- Statefulness means return traffic is automatically allowed for established connections.
- Rules can reference other security groups (e.g., "allow traffic from security group X").
- Security groups are evaluated before NACLs.

Example security group for a web server:

```json
{
  "GroupName": "web-sg",
  "IpPermissions": [
    {
      "IpProtocol": "tcp",
      "FromPort": 80,
      "ToPort": 80,
      "IpRanges": [{"CidrIp": "0.0.0.0/0"}]
    },
    {
      "IpProtocol": "tcp",
      "FromPort": 443,
      "ToPort": 443,
      "IpRanges": [{"CidrIp": "0.0.0.0/0"}]
    }
  ],
  "IpPermissionsEgress": [
    {
      "IpProtocol": "-1",
      "IpRanges": [{"CidrIp": "0.0.0.0/0"}]
    }
  ]
}
```

Best practices: restrict ingress to specific CIDRs or security groups; use separate security groups for different tiers (web, app, database); regularly audit rules for unused or overly permissive rules.

### Network ACLs (NACLs)

NACLs are **stateless** firewalls attached to subnets. They control inbound and outbound traffic at the subnet level. Key differences from security groups:

- Explicit allow and deny rules (evaluated in order).
- Stateless: return traffic must be explicitly allowed.
- Applied to all instances in the subnet.
- Evaluated after security groups.

NACLs are useful as a second layer of defense or for blocking specific IP ranges at the subnet level. However, security groups are generally preferred for most use cases due to their statefulness and granularity.

## 12. Load Balancing

Cloud load balancers distribute traffic across multiple backend instances for high availability and scalability.

### AWS Load Balancers

- **Application Load Balancer (ALB)**: Layer 7 (HTTP/HTTPS). Routes based on host, path, headers, query parameters. Supports WebSocket, gRPC, HTTP/2. Integrates with target groups (EC2, Lambda, IP addresses). Best for microservices and container workloads.
- **Network Load Balancer (NLB)**: Layer 4 (TCP/UDP/TLS). Ultra-low latency, static IP addresses, preserves source IP. Best for TCP/UDP workloads, extreme performance requirements.
- **Gateway Load Balancer (GWLB)**: Layer 3. For deploying third-party virtual appliances (firewalls, intrusion detection). Routes traffic through appliance instances.
- **Classic Load Balancer (CLB)**: Legacy layer 4/7. Superseded by ALB/NLB; avoid for new architectures.

### Azure Load Balancing

- **Azure Load Balancer**: Layer 4 (TCP/UDP) and layer 7 (HTTP/HTTPS via rules). Standard SKU supports zones, backend pools, health probes.
- **Application Gateway**: Layer 7. Web application firewall (WAF), SSL termination, URL-based routing, session affinity.
- **Azure Front Door**: Global anycast load balancer with CDN, WAF, and traffic routing.

### GCP Load Balancing

- **External HTTP(S) Load Balancer**: Global anycast, layer 7, SSL termination, CDN integration.
- **Internal HTTP(S) Load Balancer**: Regional, layer 7, for internal traffic.
- **Network Load Balancer**: Regional, layer 4 (TCP/UDP), preserves source IP.
- **TCP Proxy Load Balancer**: Regional, layer 4, SSL passthrough.

### Load Balancer Best Practices

- Deploy across multiple AZs for high availability.
- Use health checks appropriate to the workload (HTTP endpoint, TCP port, custom script).
- Configure connection draining for graceful shutdowns.
- Use sticky sessions only when required (breaks stateless scaling).
- Monitor latency, error rates, and backend health.

## 13. NAT Gateways and Outbound Connectivity

Private subnets need outbound internet access for package updates, API calls, and telemetry. **NAT Gateways** provide outbound-only internet access:

- Instances in private subnets can initiate outbound connections.
- Inbound connections from the internet cannot reach private instances.
- Each NAT gateway is deployed in a specific AZ; for HA, deploy one per AZ.
- NAT gateways incur hourly and per-GB data processing charges.

Alternatives:
- **NAT instances**: Self-managed EC2 instances running NAT software. Cheaper but require management.
- **VPC endpoints**: For AWS services (S3, DynamoDB, etc.) without traversing the internet. Gateway endpoints are free; interface endpoints incur charges.
- **Transit Gateway**: For routing between multiple VPCs and on-premises.

## 14. Hybrid Connectivity: VPN and Dedicated Connections

### VPN (Virtual Private Network)

IPsec VPN tunnels encrypt traffic between on-premises and cloud. AWS Site-to-Site VPN, Azure VPN Gateway, GCP Cloud VPN. Characteristics:
- Encrypted, routed over public internet.
- Lower cost than dedicated connections.
- Higher latency and variable performance.
- Suitable for low-bandwidth, non-latency-sensitive workloads.

### Dedicated Connections

Physical or virtual dedicated links between on-premises and cloud:
- **AWS Direct Connect**: Dedicated network connection from on-premises to AWS. 1 Gbps to 100 Gbps. Lower latency, higher bandwidth, more consistent performance than VPN.
- **Azure ExpressRoute**: Similar to Direct Connect; dedicated connection via connectivity provider.
- **GCP Cloud Interconnect**: Dedicated or partner interconnect.

Dedicated connections are preferred for latency-sensitive, high-bandwidth workloads (database replication, large data transfers, real-time applications).

### Connectivity Comparison

| Aspect | VPN | Dedicated Connection |
|---|---|---|
| Encryption | IPsec | MACsec (or unencrypted) |
| Bandwidth | Up to ~1.25 Gbps per tunnel | 1–100 Gbps |
| Latency | Variable (internet) | Consistent, lower |
| Cost | Lower | Higher (port hours + data transfer) |
| Setup time | Hours | Days to weeks |
| Use case | Backup, DR, low-bandwidth | Production, high-bandwidth, latency-sensitive |

## 15. DNS and Service Discovery

### Cloud DNS Services

- **Amazon Route 53**: Authoritative DNS, health checks, routing policies (latency, geolocation, failover, weighted).
- **Azure DNS**: Authoritative DNS integrated with Azure resources.
- **Google Cloud DNS**: Authoritative DNS integrated with GCP resources.

### Private DNS

Cloud providers offer private DNS zones for internal name resolution:
- **Route 53 Private Hosted Zones**: Resolve DNS names within VPCs without exposing to public internet.
- **Azure Private DNS Zones**: Similar for Azure VNets.
- **Cloud DNS Private Zones**: Similar for GCP VPCs.

Private DNS is essential for service discovery in hybrid and multi-cloud architectures.

### Service Discovery in Kubernetes

Kubernetes Services provide internal DNS names (`service-name.namespace.svc.cluster.local`). Combined with Ingress and External DNS, services can be discovered both internally and externally.

## 16. VPC Peering and Transit Gateways

### VPC Peering

VPC peering connects two VPCs in the same region (or different regions for some providers) using private IP addresses. Traffic between peered VPCs does not traverse the public internet. Limitations: no transitive peering (A↔B and B↔C does not mean A↔C); CIDR blocks must not overlap.

### Transit Gateways

Transit Gateways (AWS), Virtual WAN (Azure), and Network Connectivity Center (GCP) provide hub-and-spoke connectivity for multiple VPCs and on-premises. Benefits: simplified routing, centralized inspection, easier management at scale.

## 17. Network Security Best Practices

1. **Segment networks**: Use separate subnets and security groups for different tiers (web, app, database).
2. **Least privilege**: Restrict security group rules to minimum necessary ports and sources.
3. **Private by default**: Place databases and internal services in private subnets; use NAT for outbound only.
4. **Encrypt traffic**: Use TLS for application traffic; IPsec/MACsec for hybrid connections.
5. **Monitor and audit**: Enable VPC Flow Logs, security group change alerts, and regular rule reviews.
6. **Use managed services**: Prefer managed databases and services with built-in security over self-managed.
7. **DDoS protection**: Enable provider DDoS protection (AWS Shield, Azure DDoS Protection, Cloud Armor).
8. **WAF**: Deploy Web Application Firewalls for public-facing applications.

## 18. Exercises

1. **VPC design**: Design a VPC for a 3-tier web application with public, private, and database subnets across 3 AZs. Specify CIDR blocks, route tables, security groups, and NAT gateways.
2. **Security group audit**: Given a security group allowing `0.0.0.0/0` on all ports for a database, explain the risks and provide a corrected configuration.
3. **Load balancer selection**: Choose between ALB and NLB for: (a) a web API with path-based routing; (b) a TCP proxy for database connections; (c) a microservices architecture with gRPC. Justify each choice.
4. **Hybrid connectivity**: Compare VPN and Direct Connect for a workload requiring 10 Gbps bandwidth, 5 ms latency, and 99.99% availability. Which would you choose and why?
5. **Network policy design**: Design network policies for a Kubernetes cluster running frontend, backend, and database pods. Ensure only necessary traffic flows between components.

## 20. IPv6 and Addressing

IPv6 adoption in cloud networking:

- **Dual-stack**: VPCs support both IPv4 and IPv6; subnets can have both CIDR blocks.
- **IPv6-only**: Some services support IPv6-only subnets (no public IPv4).
- **Benefits**: Larger address space, simplified addressing, no NAT required.
- **Challenges**: Application compatibility, tooling support, operational complexity.

Best practices: enable IPv6 for new VPCs; test applications for IPv6 compatibility; use IPv6 for internal communication where possible.

## 21. Network Monitoring and Observability

Cloud network monitoring tools:

- **VPC Flow Logs**: Capture IP traffic metadata (source, destination, ports, bytes). Analyze for security and performance.
- **CloudWatch Metrics/Logs**: AWS-native monitoring for VPC, load balancers, NAT gateways.
- **Azure Network Watcher**: Connection monitoring, NSG flow logs, traffic analytics.
- **GCP Cloud Operations**: VPC flow logs, firewall logs, load balancer logs.
- **Third-party tools**: ThousandEyes, Datadog Network Monitoring, SolarWinds.

Best practices: enable flow logs for all VPCs; monitor for unusual traffic patterns; alert on security group changes; correlate network logs with application logs.

## 22. Cloud Network Architecture Patterns

Common patterns:

- **Hub-and-spoke**: Central hub VPC with spokes for different environments or teams; transit gateway for routing.
- **Mesh**: Full mesh peering between VPCs; simple but doesn't scale.
- **Multi-region**: VPCs in multiple regions connected via peering or transit gateway; global load balancing.
- **Shared services**: Central VPC for shared services (DNS, monitoring, security tools); spokes consume services.

Choose pattern based on scale, complexity, and operational requirements.

## 23. Further Reading

- "AWS VPC Documentation" — comprehensive AWS networking guide.
- "Azure Virtual Network Documentation" — Azure networking reference.
- "GCP VPC Networking Documentation" — GCP networking guide.
- "Designing Data-Intensive Applications" by Martin Kleppmann — networking fundamentals.
- AWS Well-Architected Framework — Security and Reliability pillars.
