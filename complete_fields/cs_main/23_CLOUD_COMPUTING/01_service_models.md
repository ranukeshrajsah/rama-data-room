---
id: cl-01-service-models
title: "Cloud Service Models: IaaS, PaaS, SaaS, and FaaS"
domain: cloud-computing
subdomain: fundamentals
description: "The cloud service model spectrum: Infrastructure as a Service (IaaS), Platform as a Service (PaaS), Software as a Service (SaaS), and Functions as a Service (FaaS/serverless). Covers the shared responsibility model, characteristics of each model, representative providers and services, and how to choose the right abstraction level for different workloads."
abstract: "This treatise maps the cloud service model spectrum from raw infrastructure to fully managed applications. It defines IaaS (compute, storage, network primitives), PaaS (managed runtime, databases, middleware), SaaS (complete applications), and FaaS (event-driven functions). For each, it covers the shared responsibility model, control vs convenience trade-offs, representative services (EC2/ECS, RDS, Lambda; Azure VM/App Service/Functions; GCP Compute Engine/App Engine/Cloud Functions), pricing models, and use cases. It provides guidance for choosing the right model based on control requirements, operational expertise, and workload characteristics."
keywords: [IaaS, PaaS, SaaS, FaaS, serverless, cloud computing, shared responsibility, cloud services]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "NIST SP 800-145 — The NIST Definition of Cloud Computing"
  - "AWS, Azure, GCP service documentation"
  - "Fowler — 'Serverless Architectures', Blog 2014"
evidence_class: officially_specified
related: [cl-02-serverless, cl-04-kubernetes, cl-07-security]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/23_CLOUD_COMPUTING/01_service_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Cloud Service Models: IaaS, PaaS, SaaS, and FaaS





## 1. The Cloud Service Spectrum

Cloud computing delivers IT resources as services over the internet. The service models form a spectrum from raw infrastructure to complete applications:

```
IaaS ←——————→ PaaS ←——————→ SaaS
(raw)         (platform)     (application)
     FaaS (functions) — event-driven, serverless
```

Each level abstracts more complexity but reduces control.

## 2. Infrastructure as a Service (IaaS)

**Definition**: rent fundamental computing resources—virtual machines, storage, networks—without managing physical hardware.

**You manage**: OS, middleware, applications, data, runtime.
**Provider manages**: physical servers, networking, virtualization, data centers.

### 2.1 Services

- **AWS**: EC2 (VMs), EBS (block storage), S3 (object storage), VPC (networking), ELB (load balancing).
- **Azure**: Virtual Machines, Managed Disks, Blob Storage, Virtual Network, Load Balancer.
- **GCP**: Compute Engine, Persistent Disk, Cloud Storage, VPC, Cloud Load Balancing.

### 2.2 Characteristics

- **Control**: full control over OS and software stack.
- **Flexibility**: run any workload; custom configurations.
- **Responsibility**: patch OS, secure VM, manage backups.
- **Pricing**: pay for compute hours, storage GB, data transfer.

### 2.3 Use Cases

- Lift-and-shift migrations.
- Custom software stacks.
- Development/test environments.
- Workloads needing full control.

## 3. Platform as a Service (PaaS)

**Definition**: provider manages runtime, middleware, OS; you deploy code and manage data.

**You manage**: application code, data, configuration.
**Provider manages**: runtime, OS, middleware, infrastructure.

### 3.1 Services

- **AWS**: Elastic Beanstalk, ECS (containers), RDS (databases), Elasticache, Lambda (FaaS).
- **Azure**: App Service, Azure SQL, Azure Database for PostgreSQL/MySQL, Azure Functions.
- **GCP**: App Engine, Cloud Run, Cloud SQL, Cloud Functions.

### 3.2 Characteristics

- **Convenience**: deploy code; provider handles scaling, patching.
- **Less control**: limited runtime choices; provider constraints.
- **Faster time-to-market**: focus on application logic.
- **Pricing**: pay for usage (compute hours, requests, data).

### 3.3 Use Cases

- Web applications.
- APIs and microservices.
- Databases (managed RDS).
- Rapid prototyping.

## 4. Software as a Service (SaaS)

**Definition**: complete applications delivered over internet; provider manages everything.

**You manage**: configuration, user data.
**Provider manages**: everything else (infrastructure, runtime, application).

### 4.1 Examples

- **Productivity**: Google Workspace, Microsoft 365, Slack.
- **CRM**: Salesforce, HubSpot.
- **ERP**: SAP S/4HANA Cloud, Oracle Cloud ERP.
- **Collaboration**: Zoom, Dropbox, Notion.

### 4.2 Characteristics

- **Zero management**: no infrastructure concerns.
- **Subscription pricing**: per user/month.
- **Limited customization**: provider controls features.
- **Data residency**: data stored in provider's cloud.

### 4.3 Use Cases

- Standard business applications.
- Teams without IT staff.
- Rapid deployment of common tools.

## 5. Functions as a Service (FaaS) / Serverless

**Definition**: deploy code as functions triggered by events; provider manages everything including scaling to zero.

**You manage**: function code, configuration.
**Provider manages**: everything else, including scaling to zero when idle.

### 5.1 Services

- **AWS Lambda**: triggered by S3, API Gateway, DynamoDB, SNS, etc.
- **Azure Functions**: triggered by HTTP, timers, Azure services.
- **GCP Cloud Functions**: triggered by HTTP, Cloud Storage, Pub/Sub.
- **Cloudflare Workers**: edge functions.

### 5.2 Characteristics

- **Event-driven**: functions execute in response to events.
- **Scale to zero**: no cost when idle; auto-scale on demand.
- **Pay per execution**: milliseconds of compute time.
- **Stateless**: functions should be stateless; external state in managed services.
- **Cold starts**: latency on first invocation after idle.

### 5.3 Use Cases

- API endpoints.
- Event processing (file uploads, database changes).
- Scheduled tasks (cron).
- Webhooks.
- Image/video processing.

## 6. Shared Responsibility Model

| Model | You Manage | Provider Manages |
|---|---|---|
| IaaS | OS, middleware, apps, data, runtime | Physical hardware, virtualization, networking |
| PaaS | Apps, data, configuration | Runtime, OS, middleware, infrastructure |
| SaaS | Configuration, user data | Everything |
| FaaS | Function code, config | Everything including scaling |

**Security**: responsibility shifts up the stack as you move from IaaS to SaaS.

## 7. Choosing the Right Model

| Factor | IaaS | PaaS | SaaS | FaaS |
|---|---|---|---|---|
| Control | Highest | Medium | Lowest | Low |
| Convenience | Lowest | Medium | Highest | High |
| Cost predictability | Variable | Variable | Fixed | Variable |
| Operational burden | Highest | Medium | Lowest | Low |
| Best for | Custom stacks, compliance | Web apps, APIs | Standard apps | Event-driven, sporadic |

**Hybrid approach**: many organizations use multiple models—SaaS for productivity, PaaS for custom apps, IaaS for legacy systems.

## 8. Pricing Models

- **IaaS**: pay for compute hours, storage GB, data transfer; reserved instances for discounts.
- **PaaS**: pay for compute, requests, storage; often usage-based.
- **SaaS**: subscription per user/month; tiered pricing.
- **FaaS**: pay per execution (GB-seconds) + requests; free tier available.

**Cost optimization**: right-size instances, use spot/preemptible instances, reserved capacity, auto-scaling, serverless for sporadic workloads.

## 9. Multi-Cloud and Hybrid Cloud

Organizations often use multiple clouds or mix cloud and on-premises:

- **Multi-cloud**: AWS + Azure + GCP for best-of-breed or avoiding lock-in.
- **Hybrid cloud**: on-premises + public cloud; burst to cloud for peak demand.
- **Challenges**: complexity, data consistency, networking, skill requirements.

## 10. Summary

Cloud service models form a spectrum from raw infrastructure (IaaS) to complete applications (SaaS), with PaaS and FaaS in between. Each trades control for convenience; the shared responsibility model defines who manages what. Choosing the right model depends on workload characteristics, operational expertise, compliance requirements, and cost constraints. Modern architectures often combine multiple models—SaaS for standard apps, PaaS for custom services, FaaS for event-driven tasks, IaaS for legacy systems.

## 11. Formal Definitions

The NIST definition of cloud computing (NIST SP 800-145) identifies five essential characteristics—on-demand self-service, broad network access, resource pooling, rapid elasticity, and measured service—and three service models: Software as a Service (SaaS), Platform as a Service (PaaS), and Infrastructure as a Service (IaaS). Functions as a Service (FaaS) is a fourth model that emerged from the serverless movement and is often treated as a specialization of PaaS, though it differs in granularity: the unit of deployment and billing is the function invocation rather than the application or runtime.

Formalizing the service-model axis requires separating *what is abstracted* from *who operates it*. Let a workload W consist of four layers: (a) the application code and data, (b) the runtime and middleware (language runtimes, frameworks, message brokers), (c) the operating system and libraries, and (d) the physical or virtualized hardware (CPU, memory, storage, network). In IaaS, the provider supplies (d) plus virtualization hypervisors; the consumer manages (a)–(c). In PaaS, the provider additionally manages (c) and portions of (b) such as managed databases and queues; the consumer writes (a). In SaaS, the provider manages all four layers; the consumer configures and uses the product. In FaaS, the provider manages all layers including (b) and (c) *per invocation*, and the consumer supplies only function code plus configuration (triggers, memory, timeout).

This layered view yields a useful invariant: **the higher the service model, the smaller the attack surface the consumer must defend and the smaller the configuration space the consumer must master—but also the smaller the space of customization available**. This is not merely a security trade-off; it is also an operational one. An IaaS customer must know how to patch an operating system, configure a web server, and tune a kernel. A SaaS customer must know how to configure a product and manage users, data export, and integrations. FaaS sits between: there is no server to patch, but the consumer must still manage dependencies, environment variables, secrets, and the event-driven programming model.

A second formal notion is the **unit of billing and scaling**. In IaaS and PaaS, billing is typically per provisioned resource-hour (a VM instance, a database instance size). In SaaS, billing is per seat or per subscription tier. In FaaS, billing is per invocation plus per resource-second consumed (memory allocated times execution duration), with zero cost when idle. This difference is not cosmetic: it changes which workloads are economical. A workload that runs continuously at moderate utilization is usually cheaper on a provisioned instance; a workload that is idle 95% of the time is usually cheaper on FaaS.

## 12. The Shared Responsibility Matrix

The shared responsibility model is the security counterpart of the service-model axis. The dividing line is always *the provider secures the cloud; the consumer secures what is in the cloud*. Concretely:

| Layer | IaaS | PaaS | SaaS | FaaS |
|---|---|---|---|---|
| Physical facilities, hardware, hypervisor | Provider | Provider | Provider | Provider |
| Network perimeter (DDoS, edge) | Provider (shared) | Provider | Provider | Provider |
| OS patching and hardening | Consumer | Provider | Provider | Provider |
| Middleware / runtime patching | Consumer | Provider (managed) | Provider | Provider |
| Application code | Consumer | Consumer | Provider | Consumer (function code) |
| Data classification, encryption keys | Consumer | Consumer | Consumer (config) | Consumer |
| Identity and access management | Consumer | Consumer | Consumer | Consumer |
| Configuration of service (IAM policies, network rules) | Consumer | Consumer | Consumer | Consumer |

Two subtle points deserve emphasis. First, **"provider secures" does not mean "provider configures"**. In every model, the consumer is responsible for the *configuration* of security-relevant controls: IAM policies, security groups, encryption settings, and network rules. The provider supplies the control; the consumer must set it correctly. Most public cloud breaches trace to misconfiguration (overly permissive IAM policies, public storage buckets, unpatched consumer-managed VMs) rather than to provider failures.

Second, **SaaS is not "no security work"**. The consumer still must manage identity federation, data classification, export/backup policies, third-party integration risks, and compliance evidence. For regulated workloads, the SaaS provider's attestations (SOC 2 reports, ISO 27001 certificates) are necessary but not sufficient: the consumer must map its own controls onto the provider's.

## 13. Worked Example: Choosing a Service Model

Consider a mid-size retailer with the following requirements: a customer-facing storefront, an order-processing backend, nightly batch jobs for inventory reconciliation, and a compliance obligation to keep customer PII in a specific region.

- **Storefront**: A SaaS e-commerce platform (or a headless storefront on a managed CMS) is appropriate. The provider handles scaling, checkout PCI scope reduction via tokenized payment services, and uptime SLAs. The retailer configures themes, products, and payment integrations.
- **Order-processing backend**: PaaS (container platform or managed Kubernetes) is appropriate. The retailer deploys its own microservices but does not want to run control planes, patch nodes, or manage container runtimes. Autoscaling handles traffic spikes during promotions.
- **Nightly batch jobs**: FaaS or a managed batch service is appropriate. The job runs once per night, processes a bounded dataset, and benefits from per-invocation pricing. If the job must run longer than function limits, a scheduled container job on the PaaS platform is the fallback.
- **Legacy inventory system**: IaaS (VMs) is appropriate. It cannot be containerized quickly; the retailer needs full control over the OS, drivers, and middleware. Over time it can be strangled into services behind an API.

This example illustrates the general rule: **choose the highest service model that satisfies the workload's control, latency, and compliance requirements**. Going lower than necessary increases operational burden; going higher than possible sacrifices required control. The retailer's architecture is a deliberate mix—no single model is "best."

## 14. Cost Model Comparison (Worked Arithmetic)

Service models price differently, and the differences matter at scale. Consider a steady-state web service consuming 2 vCPU and 4 GB RAM, 24/7:

- **IaaS (VM)**: A general-purpose VM of that size might cost on the order of a few hundred dollars per month on-demand. Reserved or spot instances reduce this substantially. The consumer also pays for load balancers, NAT, and any managed services used.
- **PaaS (container service)**: Container services typically price per vCPU-second plus memory-second of *running* containers. For a continuously running service, the compute cost is comparable to IaaS, but the consumer saves the cost of running control planes, nodes, and patching labor. The managed service's premium buys operational labor, not compute.
- **SaaS**: Per-seat or per-transaction pricing. For a standard function (email, CRM, payroll), SaaS is almost always cheaper than building and operating the equivalent on IaaS, because the provider amortizes the engineering cost across many customers.
- **FaaS**: Priced per invocation and per GB-second. For a service receiving, say, 10 million requests per month averaging 200 ms at 512 MB, the compute cost is roughly 10M × 0.2 s × 0.5 GB ≈ 1 million GB-seconds — often on the order of tens of dollars of compute plus request charges. If the same service ran continuously on a provisioned instance, the instance cost would dominate. FaaS wins when utilization is low or spiky; provisioned compute wins when utilization is high and steady.

The key insight is that **cost comparison must be done per workload, not per service model**. A flat statement like "serverless is cheaper" is false in general; it is true for low-utilization, event-driven workloads and false for steady, high-utilization services.

## 15. Common Anti-Patterns and Counterexamples

Several anti-patterns recur when teams choose service models:

- **"SaaS for everything"**: Attempting to force a custom, differentiating workload onto a SaaS product leads to expensive workarounds, fragile integrations, and lost differentiation. SaaS is best for undifferentiated, commodity functions.
- **"IaaS because we like control"**: Teams that choose VMs for workloads that are pure CRUD APIs or event processors incur avoidable operational cost. Control is valuable only when the workload actually needs it (custom kernels, legacy binaries, exotic networking).
- **"FaaS for everything"**: Functions have execution time limits (commonly 15 minutes on major platforms), statelessness constraints, and cold-start latency. Long-running data pipelines, high-throughput streaming consumers, and latency-sensitive synchronous APIs are often better on containers or VMs.
- **Ignoring egress and data gravity**: Moving data out of a cloud provider (egress) is often more expensive than compute. Architectures that assume free movement of large datasets between providers or back on-premises are frequently uneconomical. Data gravity—the tendency of data and applications to stay where the data lives—should inform service-model and provider choices.

## 16. Exercises

1. **Classification exercise**: For each of the following, identify the most appropriate service model (IaaS, PaaS, SaaS, FaaS) and justify: (a) a company's payroll system; (b) a real-time bidding engine for an ad exchange; (c) a legacy ERP that cannot be containerized; (d) an image-resize function triggered by uploads; (e) a machine-learning inference API with bursty traffic.
2. **Responsibility mapping**: Draw the shared responsibility matrix for a SaaS CRM and for an IaaS VM running a database. Identify three controls the consumer must still configure in the SaaS case.
3. **Cost modeling**: A workload runs 8 hours per day at 50% CPU utilization. Compare the monthly cost of running it on (a) a provisioned VM, (b) a container service with 2 replicas, and (c) FaaS with 1 million invocations/day averaging 500 ms. State your assumptions and identify which is cheapest and why.
4. **Counterexample analysis**: Find a real workload where the "highest service model that works" rule fails—i.e., where going lower provides a benefit (control, cost, or compliance) that outweighs the operational burden. Explain.
5. **Design problem**: A healthcare startup must store PHI, run a patient portal, and process lab-result notifications. Propose a service-model mix and justify each choice against HIPAA requirements.

## 17. Decision Framework and Checklist

A practical checklist for service-model selection:

1. **Control requirements**: Does the workload need OS-level access, custom kernels, or specific middleware? If yes → IaaS. If it can run in a managed runtime → PaaS/FaaS. If it is a standard business function → SaaS.
2. **Operational expertise**: Does the team have capacity to patch OSes, tune kernels, and manage servers? If no → higher service model.
3. **Traffic pattern**: Continuous, predictable load → provisioned compute (IaaS/PaaS). Sporadic, event-driven, or bursty → FaaS.
4. **Latency budget**: Tight, predictable latency → avoid FaaS cold starts or provision concurrency. Loose latency → FaaS acceptable.
5. **State requirements**: Stateful, long-running processes → containers/VMs. Stateless, short-lived tasks → FaaS.
6. **Compliance**: Regulated data may require specific service models or deployment options (e.g., HIPAA-eligible services, GovCloud, sovereign clouds).
7. **Cost model**: Estimate costs per workload; do not assume one model is universally cheaper.
8. **Lock-in tolerance**: Higher service models increase lock-in; lower models increase portability but also operational burden.

## 18. Further Reading

- NIST SP 800-145, *The NIST Definition of Cloud Computing* — the canonical definition of the service models.
- AWS, Microsoft, and Google Well-Architected Frameworks — each has a section on service-model selection and the shared responsibility model.
- Martin Fowler, "Serverless Architectures" (2014) and "The Bounded Contexts of Serverless" — pragmatic analysis of when serverless fits.
- "Designing Distributed Systems" by Brendan Burns — covers the workload patterns that motivate different service models.
- Cloud provider pricing calculators and the AWS/Azure/GCP pricing documentation — necessary for the cost-modeling exercises above.
