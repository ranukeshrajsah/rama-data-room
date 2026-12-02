---
id: cl-09-data-centers
title: "Data Centers and Cloud Infrastructure"
domain: cloud-computing
subdomain: infrastructure
description: "The physical infrastructure behind cloud computing: data center design, power and cooling, network topology, server hardware, storage systems, virtualization, and the economics of hyperscale data centers. Covers AWS, Azure, GCP data center architecture and the shift to disaggregated infrastructure."
abstract: "This treatise examines the physical infrastructure of cloud computing. It covers data center design: facility tiers (Tier I–IV), power distribution (UPS, generators, grid), cooling (CRAC, hot/cold aisle containment, liquid cooling), and physical security. It examines network architecture: spine-leaf topology, Clos networks, optical interconnects, and software-defined networking. It covers server hardware: x86 vs ARM, GPU/TPU accelerators, NVMe storage, and disaggregated infrastructure (separate compute/storage pools). It discusses virtualization (hypervisors, containers), storage systems (distributed file systems, object storage), and the economics of hyperscale data centers (Google, AWS, Meta) versus enterprise data centers."
keywords: [data center, infrastructure, power, cooling, network topology, hyperscale, virtualization, storage]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "AWS data center design; Google data center efficiency; Meta data center design"
  - "Uptime Institute Tier Standard; ASHRAE thermal guidelines"
  - "Barroso, Clidaras, Hölzle — 'The Datacenter as a Computer'"
evidence_class: widely_accepted_practice
related: [cl-06-cloud-networking, cl-11-scheduling, cl-12-economics]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/23_CLOUD_COMPUTING/09_data_centers.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Centers and Cloud Infrastructure



## 1. Data Center Fundamentals

A data center is a facility housing computing infrastructure: servers, storage, networking, power, cooling. Cloud providers operate hyperscale data centers—millions of square feet, hundreds of thousands of servers.

### 1.1 Facility Tiers

Uptime Institute tiers define availability:

- **Tier I**: basic capacity; single path for power/cooling; 99.671% uptime.
- **Tier II**: redundant components; single path; 99.741%.
- **Tier III**: concurrently maintainable; multiple paths; 99.982%.
- **Tier IV**: fault tolerant; multiple independent paths; 99.995%.

Hyperscale providers typically build Tier III/IV; enterprise data centers vary.

### 1.2 Location

- **Power availability**: cheap, reliable electricity; hydro, nuclear, renewables.
- **Cooling**: moderate climate reduces cooling costs; water availability for evaporative cooling.
- **Connectivity**: proximity to internet exchanges, undersea cables.
- **Risk**: avoid flood zones, earthquake zones; geopolitical stability.

## 2. Power Infrastructure

### 2.1 Power Distribution

```
Grid → Substation → UPS → PDU → Server PSU
         ↓
    Generator (backup)
```

- **UPS (Uninterruptible Power Supply)**: battery backup for seconds/minutes during grid failure.
- **Generator**: diesel/gas for extended outages; auto-start.
- **PDU (Power Distribution Unit)**: distributes power to racks.
- **Server PSU**: converts AC to DC; efficiency matters (80 PLUS certification).

### 2.2 Power Efficiency

**PUE (Power Usage Effectiveness)**: total facility power / IT equipment power. Lower is better.

- **Typical**: 1.5–2.0 for older facilities.
- **Hyperscale**: 1.1–1.2 (Google, Meta achieve ~1.1).
- **Best practice**: <1.5 for new facilities.

Techniques: economizer cooling, hot aisle containment, efficient UPS, variable speed drives.

## 3. Cooling

Data centers generate enormous heat; cooling is critical.

### 3.1 Air Cooling

- **CRAC/CRAH units**: computer room air conditioning/heating.
- **Hot aisle/cold aisle containment**: separate hot exhaust from cold intake; improves efficiency.
- **Raised floor**: cold air plenum under floor; perforated tiles for airflow.
- **In-row cooling**: cooling units between racks.

### 3.2 Liquid Cooling

- **Direct-to-chip**: cold plates on CPUs/GPUs; water/glycol loops.
- **Immersion cooling**: servers submerged in dielectric fluid; highest efficiency.
- **Rear-door heat exchangers**: liquid cooling at rack rear.

Liquid cooling enables higher density (especially GPUs) and lower PUE. Hyperscale providers increasingly adopt it for AI workloads.

### 3.3 Free Cooling

Use outside air when temperature/humidity permit; economizer mode; significant savings in moderate climates.

## 4. Network Architecture

### 4.1 Spine-Leaf Topology

Modern data centers use **Clos networks** (spine-leaf):

```
        Spine Layer (core)
       /    |    |    \
   Leaf1  Leaf2  Leaf3  Leaf4
   /  \    /  \    /  \    /  \
Rack1  Rack2  Rack3  Rack4  ...
```

- **Leaf (ToR)**: top-of-rack switches; connect servers.
- **Spine**: aggregation switches; connect leaves.
- **Any-to-any**: non-blocking bandwidth between any two servers.

Benefits: high bisection bandwidth, low latency, scalable.

### 4.2 Optical Interconnects

- **Fiber optics**: long-distance, high-bandwidth links between data centers.
- **DWDM**: dense wavelength division multiplexing; multiple signals on one fiber.
- **Silicon photonics**: integrated optics for short-reach interconnects.

### 4.3 Software-Defined Networking (SDN)

- **OpenFlow**: protocol for programmable network devices.
- **SDN controllers**: centralized control plane; simplify network management.
- **Network virtualization**: overlay networks (VXLAN, NVGRE) on physical infrastructure.

## 5. Server Hardware

### 5.1 Processors

- **x86**: Intel Xeon, AMD EPYC; dominant for general compute.
- **ARM**: AWS Graviton, Ampere Altra; energy-efficient; growing for cloud workloads.
- **Accelerators**: NVIDIA GPUs (AI/ML), Google TPUs (ML), AWS Inferentia/Trainium.

### 5.2 Memory and Storage

- **DRAM**: DDR4/DDR5; capacity and bandwidth critical.
- **NVMe SSD**: low-latency, high-IOPS storage; replaces SATA SSDs.
- **Persistent memory**: Intel Optane (discontinued but influenced design).
- **Storage-class memory**: emerging tier between DRAM and SSD.

### 5.3 Disaggregated Infrastructure

Separate compute, storage, and network into pools connected by high-speed fabric:

- **Compute pool**: CPU/GPU servers without local storage.
- **Storage pool**: distributed storage (Ceph, proprietary).
- **Network pool**: high-bandwidth fabric (InfiniBand, RoCE).

Benefits: resource pooling, independent scaling, failure isolation.

## 6. Virtualization

### 6.1 Hypervisors

- **Type 1 (bare-metal)**: runs directly on hardware; KVM, Xen, Hyper-V, ESXi.
- **Type 2 (hosted)**: runs on OS; VirtualBox, VMware Workstation.

Cloud providers use Type 1 hypervisors; containers (Docker, Kubernetes) share host kernel for efficiency.

### 6.2 Containers vs VMs

- **VMs**: full OS isolation; heavier; slower startup.
- **Containers**: process isolation via namespaces/cgroups; lightweight; faster.

Modern clouds use both: VMs for isolation, containers for application deployment.

## 7. Storage Systems

### 7.1 Distributed File Systems

- **Google File System (GFS)**: foundation for Bigtable, Spanner.
- **Hadoop Distributed File System (HDFS)**: batch processing.
- **Ceph**: unified storage (object, block, file); open source.

### 7.2 Object Storage

- **S3 (AWS)**, **Blob Storage (Azure)**, **Cloud Storage (GCP)**: scalable, durable object storage.
- **Durability**: 11 nines (99.999999999%) via erasure coding/replication.

### 7.3 Block Storage

- **EBS (AWS)**, **Managed Disks (Azure)**, **Persistent Disk (GCP)**: network-attached block storage for VMs.

## 8. Economics of Hyperscale

### 8.1 Cost Structure

- **Servers**: 40–60% of data center cost.
- **Network**: 10–20%.
- **Power/cooling**: 20–30%.
- **Facility**: 10–20%.

### 8.2 Economies of Scale

- **Bulk purchasing**: negotiate hardware at scale.
- **Custom hardware**: design servers for specific workloads (AWS Nitro, Google TPU).
- **Automation**: reduce operational overhead.
- **Location arbitrage**: cheap power, tax incentives, renewable energy.

### 8.3 Sustainability

- **Renewable energy**: Google, Meta, AWS commit to 100% renewable.
- **Water usage**: cooling consumes significant water; efficiency improvements.
- **Carbon footprint**: measure and reduce; carbon-aware computing (shift workloads to low-carbon times/regions).

## 9. Edge and Regional Data Centers

Hyperscalers deploy smaller regional/edge data centers:

- **AWS Local Zones**: extend AWS to metro areas.
- **Azure Edge Zones**: Azure services at edge.
- **GCP Edge locations**: Cloud CDN, Cloud Run at edge.
- **Content delivery**: CloudFront, Azure CDN, Cloud CDN for low latency.

## 10. Summary

Data centers are the physical foundation of cloud computing: facility design (power, cooling, tiers), network architecture (spine-leaf, optical), server hardware (x86/ARM, GPUs, NVMe), virtualization (hypervisors, containers), and storage systems (distributed, object, block). Hyperscale providers achieve efficiency through scale, custom hardware, and automation. Edge and regional data centers extend reach for low latency. Understanding data center infrastructure explains both the capabilities and constraints of cloud computing.

## 11. Formal Definitions and Key Quantities

### 11.1 Power Metrics

Several quantities recur throughout data center engineering; it is worth defining them precisely.

- **IT load**: the electrical power consumed by computing equipment inside the facility—servers, storage, network gear, and their associated power supplies and fans. It excludes the facility overhead (cooling, lighting, losses in power distribution).
- **Facility load (critical load)**: the total power drawn by the data center from the utility, including all overhead. By definition this is always ≥ IT load.
- **PUE**: `PUE = facility load / IT load`. Because overhead is non-negative, `PUE ≥ 1`. A PUE of 1.0 would mean a facility with zero cooling or distribution losses, which is physically unattainable for air-cooled designs; realistic hyperscale air-cooled facilities achieve roughly 1.1–1.2, and best-in-class liquid-cooled designs have demonstrated values near 1.05.
- **Water Usage Effectiveness (WUE)**: `WUE = annual water consumption (liters) / IT load (kW)`. Relevant because evaporative cooling towers consume large volumes of water; hyperscalers in arid regions have faced criticism over WUE.
- **Carbon Usage Effectiveness (CUE)**: `CUE = CO₂ emissions attributable to facility energy / IT load`. Used in sustainability reporting.
- **Rack density**: IT power per rack, typically measured in kW. Traditional air-cooled racks ran 5–10 kW; modern GPU-heavy AI racks run 30–60 kW or more, which is the primary driver of the industry's shift to liquid cooling.

### 11.2 Availability Definitions

Availability is classically modeled as `A = MTTF / (MTTF + MTTR)`, where MTTF is mean time to failure and MTTR is mean time to repair. For a facility, "failure" is a loss of a critical utility path (power or cooling). Tier ratings encode the number of independent paths and whether maintenance can occur without taking a path down:

- Tier I: a single failure of any component causes an outage.
- Tier II: redundant components exist, but a single distribution path still exists; a path failure causes an outage until repaired.
- Tier III: multiple distribution paths exist and maintenance of one path does not require shutting down others; the facility tolerates a single failure.
- Tier IV: multiple **independent** distribution paths with physically separated equipment and fault-tolerant design; a single failure (including a maintenance action) does not affect the critical load.

A useful way to think about tiers is that they constrain which single faults are survivable. Tier III requires N+1 components on multiple paths; Tier IV effectively requires 2N or fault-tolerant components such that no single point of failure exists at any level.

### 11.3 Thermal Specifications

ASHRAE publishes recommended and allowable temperature/humidity envelopes for IT equipment. The "recommended" range (historically ~18–27 °C inlet, ≤60% RH) is what most facilities target; the "allowable" range is wider. Thermal violations—either overheating or excessive humidity swings—shorten component life and increase failure rates. Modern facilities use sensors (temperature, humidity, pressure) throughout the raised floor plenum and return-air path, and the data center management system (DCIM) aggregates them for control and compliance reporting.

## 12. Worked Example: Sizing the Electrical Plant

Consider a hypothetical hyperscale hall:

- 20,000 servers at an average IT load of 1 kW each → IT load = 20 MW.
- Design PUE target = 1.20 → facility load = 24 MW.
- Peak design margin = 15% → utility interconnect sized at ~27.6 MW.

### 12.1 UPS and generator sizing

A common configuration uses UPS modules with N+1 redundancy. If each UPS block supports 2 MW and we need 24 MW at full load, we need at least 12 blocks plus one spare → 13 blocks, 26 MW of UPS capacity. Diesel generators must carry the full IT load indefinitely (or for the fuel-reserve window), so generators are also sized at ~24–28 MW, typically in multiple units (e.g., four 7 MW units with N+1).

### 12.2 Cooling power check

Facility overhead = facility load − IT load = 4 MW at PUE 1.20. This overhead covers CRAC units, pumps, fans, lighting, and distribution losses. A rule of thumb is that cooling consumes roughly 0.8–1.2 kW of overhead per kW of IT load at PUE ~1.5; at PUE 1.2 the ratio is lower because economizers and containment reduce mechanical work. When GPU racks push density to 50 kW/rack, water use for direct-to-chip loops becomes substantial: a 50 kW rack at a 15 °C coolant rise needs water flow of roughly `P / (ρ·cp·ΔT) = 50000 / (4180 × 15) ≈ 0.8 L/s ≈ 2,800 L/h` per rack, which is why loop designs use glycol mixes and carefully engineered manifolds.

### 12.3 Availability math

A Tier IV facility at 99.995% availability allows about 26.3 minutes of downtime per year. Reaching that requires not just redundant power/cooling but also concurrent maintainability: you must be able to service a generator, a UPS block, a CRAH unit, or a cooling loop while the critical load stays up. This is why Tier IV designs use physically separated "pods" or compartments so that a fault in one compartment cannot propagate.

## 13. Network Topology in Depth

### 13.1 The Clos Argument

A traditional three-tier design (core–aggregation–access) has oversubscription: only a fraction of east-west bandwidth is usable for any given pair of racks. The spine-leaf (Clos) design eliminates this by making every leaf-to-spine-to-leaf path equivalent. If there are `L` leaf switches and `S` spine switches, and each leaf has `u` uplinks of capacity `C`, then full bisection bandwidth requires `S ≥ u` spines when each leaf connects to every spine. This is the classic Clos condition: with `n` inputs per switch stage you get non-blocking connectivity.

A worked example: a data center hall with 40 racks, each needing 100 Gbps east-west. Each ToR (leaf) has 40 × 100 Gbps of server ports = 4 Tbps of ingress. To avoid oversubscription, the leaf needs 4 × 100 Gbps uplinks to four spine switches (or two 200 Gbps uplinks). If all 40 leaves connect to all 4 spines, every pair of racks can communicate at full line rate simultaneously—4 Tbps of bisection bandwidth per direction.

### 13.2 Oversubscription Trade-offs

Strictly non-blocking fabrics are expensive. Most real deployments oversubscribe uplinks by 2:1 to 4:1, on the theory that not all servers saturate east-west traffic simultaneously. For storage-heavy or MPI workloads, oversubscription causes tail-latency problems; for web-tier workloads it is usually invisible. Operators measure fabric utilization and adjust; modern AI clusters, where all-reduce traffic dominates, use dedicated non-blocking fabrics (InfiniBand or RoCE with lossless Ethernet).

### 13.3 Failure Domains

Network failures are localized by design: a spine switch failure removes `1/S` of fabric capacity, which is absorbed if oversubscription has headroom; a leaf failure affects only its rack. Operators use equal-cost multi-path (ECMP) routing so traffic rehashes across remaining spines. The important design property is that the control plane (routing protocol convergence) must be faster than TCP timeouts—BGP/IS-IS convergence in well-tuned fabrics completes in well under a second, and modern data centers often use centralized SDN controllers for even faster, deterministic reconvergence.

## 14. Storage and Memory Hierarchy

### 14.1 The Latency Pyramid

Data center systems exploit a hierarchy of storage media with orders-of-magnitude latency differences:

| Tier | Technology | Typical latency | Capacity per node |
|---|---|---|---|
| CPU cache | SRAM | ~1 ns | MBs |
| DRAM | DDR5 | ~80–100 ns | TBs per host |
| NVMe SSD (local) | NAND flash | ~10–100 µs | TBs per host |
| Networked NVMe (NVMe-oF) | NAND over fabric | ~100 µs–1 ms | PBs across cluster |
| Object storage | HDD/SSD erasure-coded | ms–tens of ms | Exabytes per provider |
| Tape/archive | LTO | seconds (robotic) | PBs per library |

Cloud pricing mirrors this hierarchy: DRAM-backed instances cost the most per GB; object storage cold tiers cost fractions of a cent per GB-month. A common optimization is to treat object storage as the system of record and DRAM/NVMe as a cache hierarchy—exactly the pattern used by Redis-on-EC2, Memcached, and database buffer pools.

### 14.2 Erasure Coding vs Replication

Object stores typically offer "11 nines" durability. Two mechanisms achieve it:

- **Replication (e.g., 3×)**: three full copies. Simple, fast reads (any copy serves), but 3× storage overhead and all three copies must fail for loss.
- **Erasure coding (e.g., 10+4)**: data split into 10 shards plus 4 parity shards; any 10 of 14 shards reconstruct the data. Storage overhead is 1.4× instead of 3×, at the cost of more complex reconstruction and slower reads of cold objects. Providers use replication for hot objects and erasure coding for colder tiers.

A subtle point: erasure coding protects against *disk/node* failures well but is weaker against correlated failures (rack loss, region loss) unless shards are placed across failure domains—providers place shards across racks, and for higher durability classes across regions.

## 15. Disaggregation and the "Datacenter as a Computer" View

The reference text by Barroso, Clidaras, and Hölzle frames the entire data center as a single machine: the building is the motherboard, the network is the bus, and the facility's job is to keep a warehouse-scale computer running. From that view, several design principles follow:

1. **Warehouse-scale computers fail constantly.** With 100,000+ servers, hardware failures are routine events (a few percent of nodes per year). The system must be designed for failure: redundancy at every layer, fast detection, automatic remediation.
2. **Energy is the dominant constraint.** Facilities are power- and cooling-limited; adding servers is cheap compared to adding megawatts. This inverts traditional economics and is why hyperscalers pursue custom silicon (TPUs, Trainium, Graviton) with better performance-per-watt than commodity parts.
3. **Latency and bandwidth budgets are global.** An application spread across racks must respect network latency (~1 µs within a fabric) and the fact that cross-region traffic is 100× slower. Scheduling systems therefore co-locate communicating services.

### 15.1 Resource Disaggregation

The logical extension is *disaggregated datacenter* architecture: compute, memory, storage, and accelerators become networked resource pools rather than fixed attachments to a server. Benefits include:

- **Better utilization**: a memory-heavy job can lease memory without leasing CPUs; stranded capacity drops.
- **Independent scaling**: add GPUs without replacing CPU hosts.
- **Heterogeneity**: mix x86, ARM, and accelerators transparently.
- **Cost**: commodity NICs and switches replace proprietary server interconnects.

The cost is new failure modes: the network fabric becomes part of the memory/storage path, so fabric latency and reliability directly affect application performance. Technologies like CXL (Compute Express Link) and NVLink-over-Ethernet are the current frontier, enabling memory pooling and accelerator fabrics at near-local latencies.

## 16. Physical Security and Operations

### 16.1 Security Layers

Data centers implement defense in depth:

- **Perimeter**: fencing, vehicle barriers, guards, surveillance.
- **Building**: mantraps, biometric access, 24/7 security staff.
- **Hall/cage**: locked cages for customer-owned gear (colocation), badge access for hyperscale staff.
- **Rack**: locked racks for sensitive gear.

Hyperscalers publish compliance attestations (SOC 2, ISO 27001, PCI DSS where applicable) covering these controls.

### 16.2 Operations Model

Modern facilities minimize human presence: "lights-out" operation means no staff on site during normal operation; remote hands ("smart hands") perform physical tasks when needed. Automation covers provisioning (servers are racked, cabled, and imaged by robotic or semi-automated systems at hyperscale), monitoring (every device reports telemetry), and remediation (failed components trigger automatic tickets and replacement workflows). The operational goal is to make the facility boring: the interesting engineering is in the software that runs on top.

## 17. Counterexamples and Common Misconceptions

- **"More cooling always helps."** Overcooling wastes energy; ASHRAE's allowable range is wider than most operators assume. Many facilities run warmer inlet temperatures to save energy with no reliability penalty. The optimal setpoint trades marginal cooling cost against marginal hardware failure-rate increase.
- **"PUE is the whole story."** A facility can game PUE by increasing IT load (running more servers) without improving efficiency. Sophisticated buyers look at PUE together with utilization and workload metrics.
- **"Spine-leaf is always non-blocking."** Only if every leaf uplinks to every spine at full bandwidth. Partial fabrics (e.g., 3 spines for 4 uplinks) are oversubscribed by construction.
- **"Liquid cooling is only for GPUs."** CPU-only high-density racks also benefit, and immersion cooling suits specific batch workloads. But retrofitting air-cooled facilities for liquid is costly; most providers deploy liquid selectively in new AI halls.
- **"Tier IV means the data center never fails."** It means *facility* systems tolerate single failures. Application-level outages (bad deploys, cascading software bugs) are unaffected by facility tier and require the reliability engineering covered in the companion notes on reliability.

## 18. Exercises

1. **PUE calculation.** A facility draws 30 MW from the utility and its IT equipment draws 24 MW. Compute PUE. If the operator improves economizer hours and reduces facility load to 27 MW, what is the new PUE? How many MW of cooling overhead are eliminated?
2. **Clos sizing.** Design a spine-leaf fabric for 100 racks, each with 32 × 25 GbE server ports, requiring 2:1 uplink oversubscription. How many 400 GbE spine ports does each leaf need, and how many spine switches are required if each spine has 64 ports?
3. **Generator autonomy.** If fuel consumption is 200 L/MWh per generator and the tank holds 500,000 L, how many hours of full-load runtime does the fuel provide? What happens to runtime if only the IT load (not facility overhead) is considered, and why is that the wrong way to size fuel?
4. **Erasure coding vs replication.** For a 1 PB object store, compare storage overhead of 3× replication versus 10+4 erasure coding. If node failure rate is 3% per year and rebuild bandwidth is the bottleneck, which scheme rebuilds faster and why?
5. **Tier selection.** An internal analytics platform tolerates 4 hours of downtime per month. Which Uptime tier is sufficient? Justify your answer with availability math and discuss whether a Tier III facility with good operations could meet the requirement.

## 19. Further Reading

- Barroso, L. A., Clidaras, J., & Hölzle, U. *The Datacenter as a Computer: Designing Warehouse-Scale Machines*, 3rd ed., Morgan & Claypool, 2018. The canonical text on warehouse-scale design.
- Uptime Institute, *Tier Standard: Topology*. The authoritative reference for Tier I–IV definitions.
- ASHRAE Technical Committee 9.9, *Thermal Guidelines for Data Processing Environments*. The basis for temperature/humidity classes.
- AWS, *Amazon Data Centers* whitepapers and the AWS Well-Architected Framework's Sustainability Pillar for industry practice.
- Greenberg, A., et al., "VL2: A Scalable and Flexible Data Center Network", SIGCOMM 2009. The original public description of a production Clos fabric.
- Arpaci-Dusseau & Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, chapters on storage hierarchies, for the underlying latency/capacity trade-offs.
