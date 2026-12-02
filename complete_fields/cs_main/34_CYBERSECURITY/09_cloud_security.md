---
id: cs-009
title: "Cloud Security: Shared Responsibility, IAM, and Cloud-Native Controls"
domain: cybersecurity
subdomain: cloud_security
abstract: "Security in cloud environments: shared responsibility model, cloud IAM and identity federation, network security groups, encryption at rest/in transit, CSPM/CWPP tools, container and Kubernetes security, serverless security, and cloud-specific threats like misconfiguration and data exposure."
keywords: [cloud security, shared responsibility, CSPM, CWPP, Kubernetes security, serverless security, cloud IAM, data exposure]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["AWS Security Best Practices", "Azure Security Benchmark", "GCP Security Foundations", "CIS Cloud Benchmarks", "CSA Cloud Security Guidance"]
evidence_class: widely_accepted_practice
related: [cs-007, cs-006, cs-015]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/09_cloud_security.md
document_type: document
last_reviewed: 2026-11-25
---

# Cloud Security

Cloud changes the security model: shared responsibility between provider and customer, identity-centric access, API-driven everything, and new threat vectors like misconfiguration and data exposure.




## 1. Shared Responsibility Model

The fundamental concept — who secures what:

| Layer | IaaS | PaaS | SaaS |
|---|---|---|---|
| Physical/datacenter | Provider | Provider | Provider |
| Hypervisor | Provider | Provider | Provider |
| OS/kernel | **Customer** | Provider | Provider |
| Runtime/middleware | **Customer** | **Customer** | Provider |
| Application | **Customer** | **Customer** | Provider |
| Data | **Customer** | **Customer** | Provider |
| Configuration | **Customer** | **Customer** | **Customer** |

**Critical point**: configuration and data are always the customer's responsibility — even in SaaS. Misconfiguration is the #1 cloud breach cause.

## 2. Cloud IAM

Cloud IAM differs from traditional — API-driven, programmatic, identity-federated:

- **AWS IAM**: users, roles, policies — role assumption, instance profiles, service-linked roles.
- **Azure RBAC**: role assignments at subscription/resource group/resource scope.
- **GCP IAM**: principals, roles, bindings — service accounts, workload identity federation.
- **Best practices**: least privilege (start deny-all, grant incrementally), MFA for console access, no long-term access keys (use roles/instance profiles), permission boundaries, SCPs (AWS Organizations) for guardrails.

## 3. Network Security in Cloud

- **Security groups/NSGs**: virtual firewall per instance/subnet — stateful, allow/deny rules.
- **NACLs**: subnet-level stateless filtering — additional layer.
- **VPC/VNet**: isolated network — peering, transit gateway for connectivity.
- **Private endpoints**: keep services off public internet — AWS PrivateLink, Azure Private Endpoint.
- **Cloud NAT**: outbound-only internet access for private resources.
- **DDoS protection**: provider-managed (AWS Shield, Azure DDoS Protection) + customer responsibility for app-layer.

## 4. Data Protection

- **Encryption at rest**: default in most clouds (AES-256) — customer-managed keys (CMK) for control.
- **Encryption in transit**: TLS everywhere — internal traffic too (east-west encryption).
- **Key management**: KMS/HSM services — key rotation, separation of duties.
- **Data classification**: know what data you have — sensitive data discovery tools.
- **Backup and recovery**: cross-region replication, immutable backups (ransomware protection).

## 5. CSPM and CWPP

- **CSPM** (Cloud Security Posture Management): continuous misconfiguration detection — Wiz, Prisma Cloud, AWS Security Hub, Azure Defender.
- **CWPP** (Cloud Workload Protection Platform): runtime protection — container/VM threat detection, vulnerability management.
- **CNAPP** (Cloud-Native Application Protection): converged platform — CSPM + CWPP + CIEM + DSPM.
- **DSPM** (Data Security Posture Management): data-centric — find/classify/protect sensitive data wherever it flows.

## 6. Container and Kubernetes Security

- **Image security**: scan (Trivy, Grype), minimal base images, signed images (cosign), admission control (Kyverno, OPA Gatekeeper).
- **Runtime security**: Falco for syscall monitoring, read-only filesystems, non-root containers, dropped capabilities, seccomp/AppArmor profiles.
- **Kubernetes RBAC**: who can do what — service accounts, least privilege.
- **Network policies**: pod-to-pod segmentation — default deny, explicit allow.
- **Secrets management**: external secrets operator, Vault integration — never env vars in plaintext.
- **Pod security standards**: restricted/baseline/privileged profiles — enforce restricted.

## 7. Serverless Security

- **Function-level security**: each function is attack surface — input validation, least privilege IAM.
- **Event injection**: attacker-controlled events trigger functions — validate payloads.
- **Cold start attacks**: timing side channels — minimize sensitive data in memory.
- **Dependency risks**: function packages include vulnerable libraries — SCA applies.
- **Logging**: structured logs to centralized SIEM — functions are ephemeral, logs persist.

## 8. Cloud-Specific Threats

- **Misconfiguration**: public S3 buckets, open security groups, overly permissive IAM — automation + CSPM essential.
- **Account takeover**: compromised credentials → full cloud access — MFA, conditional access.
- **Insider threats**: cloud admins have massive access — PAM, JIT access, session recording.
- **Supply chain**: compromised marketplace images, CI/CD pipeline attacks.
- **Metadata service attacks**: SSRF → instance metadata credentials — IMDSv2 (AWS) requires session tokens.
- **Cross-tenant risks**: shared responsibility doesn't mean shared fate — provider isolation failures rare but catastrophic.

## 9. Compliance and Governance

- **Frameworks**: CIS Cloud Benchmarks, CSA CCM, cloud provider compliance programs (AWS Artifact, Azure Trust Center).
- **Regulatory**: GDPR, HIPAA, PCI-DSS, SOC 2 — cloud doesn't exempt compliance.
- **Landing zones**: pre-configured secure cloud foundations — Azure Landing Zones, AWS Control Tower.

## 10. Summary

Cloud security centers on the shared responsibility model — provider secures infrastructure, customer secures configuration and data. IAM is the primary control plane; network segmentation limits blast radius; CSPM/CNAPP tools automate posture management. Misconfiguration is the dominant threat — automation and continuous monitoring are essential.

## 11. Formal Threat Model: STRIDE Applied to Cloud

The STRIDE categories (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege) map cleanly onto cloud-native systems. A structured walkthrough shows where controls must live.

**Spoofing.** Cloud identity is API-key- and token-based, which creates new spoofing surfaces. Stolen IAM credentials, forged SAML assertions, and confused-deputy attacks against cross-account roles are canonical cloud spoofing vectors. Defenses: MFA on all human principals, short-lived credentials via STS role assumption, hardware-backed signing for service principals, and strict `sub`/`aud` validation on federated tokens.

**Tampering.** Object stores (S3, GCS, Blob) support server-side encryption and object versioning, but bucket policies are the real tamper control. Versioning plus MFA-delete prevents silent object destruction; object-lock/immutability policies protect backup and audit buckets from ransomware-style deletion. Container images need signature verification (cosign/Notary) at admission time — an unsigned image is an integrity gap even if it scans clean.

**Repudiation.** Cloud audit logs (CloudTrail, Azure Activity Log, Cloud Audit Logs) are the repudiation control. Their value depends on three properties: completeness (log data events, not just management events), immutability (write to a locked bucket or SIEM immediately), and retention (90+ days minimum; multi-year for regulated workloads). A common failure is enabling logging but leaving the bucket writable by the same identities it should be auditing.

**Information disclosure.** The cloud-specific disclosure paths are: public-by-default storage, verbose error messages leaking internal identifiers, metadata endpoints reachable via SSRF, and cross-tenant side channels. Data classification plus DSPM tooling operationalizes the "find sensitive data wherever it flows" requirement.

**Denial of service.** Application-layer DDoS bypasses provider infrastructure protection. Rate limiting at the API gateway, WAF rules with challenge modes, and autoscaling headroom are customer responsibilities even though the provider absorbs volumetric attacks.

**Elevation of privilege.** Cloud IAM has privilege-escalation paths that look nothing like local privilege escalation: a role that can create roles with higher trust, `iam:PassRole` combined with `lambda:CreateFunction`, or S3 write access to a code-deployment bucket. Tools like Pacu and CloudSploit enumerate these paths; the defensive answer is permission boundaries, SCP deny-lists on dangerous action combinations, and periodic IAM access reviews.

## 12. Worked Example: Least-Privilege IAM Policy

Consider a reporting service that must read objects from one bucket prefix and write logs to another. The anti-pattern is attaching `AmazonS3FullAccess`; the least-privilege policy below scopes both actions to specific resources and conditions.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadReportsBucket",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:ListBucket"],
      "Resource": [
        "arn:aws:s3:::reports-prod",
        "arn:aws:s3:::reports-prod/exports/*"
      ],
      "Condition": {"StringEquals": {"aws:RequestedRegion": "us-east-1"}}
    },
    {
      "Sid": "WriteServiceLogs",
      "Effect": "Allow",
      "Action": ["logs:CreateLogStream", "logs:PutLogEvents"],
      "Resource": "arn:aws:logs:us-east-1:123456789012:log-group:/svc/reporting:*"
    },
    {
      "Sid": "DenySensitivePrefixes",
      "Effect": "Deny",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::reports-prod/private/*"
    }
  ]
}
```

Key design decisions to teach from this example. First, explicit `Deny` beats absent `Allow`: the final statement blocks access to `private/*` even if a broader allow is added later by mistake — defense in depth at the policy layer. Second, `s3:ListBucket` must be granted on the bucket ARN while `s3:GetObject` needs object ARNs; granting object actions on the bucket ARN silently fails, a classic debugging trap. Third, the role should be assumed via an instance profile or workload-identity federation, never via long-term access keys in environment variables — keys leak through process listings, crash dumps, and CI logs. Fourth, validate the effective permission with an access-analyzer-style tool or `iam simulate-principal-policy` before deployment; policies that look correct on paper frequently over-grant due to wildcard resources or inherited boundaries.

## 13. Comparing Network Controls: Security Groups, NACLs, WAF

Cloud network security has three layers that are frequently confused. Security groups are stateful, instance/subnet-attached virtual firewalls evaluated per-connection; they are the primary segmentation tool. NACLs are stateless, subnet-level allow/deny lists evaluated per-packet — they add a coarse outer layer and are where you place explicit denies (e.g., blocking a known-bad /24). WAFs operate at layer 7 on HTTP/S traffic, inspecting payloads for injection, XSS, and bot patterns; they complement rather than replace network controls.

| Property | Security Group | NACL | WAF |
|---|---|---|---|
| Layer | L3/L4 (per-connection) | L3/L4 (per-packet) | L7 (HTTP/S) |
| State | Stateful (return traffic auto-allowed) | Stateless (must allow both directions) | Stateful-ish (per-request) |
| Scope | ENI/subnet | Subnet | ALB/CloudFront/API Gateway |
| Default posture | Deny inbound, allow outbound | Allow all | Depends on managed rules |
| Best use | Micro-segmentation | Coarse subnet filtering | Application attack mitigation |

A practical design rule: security groups should default to deny-all inbound except explicit ports (e.g., 443 from the load balancer SG only), NACLs should add deny rules for known-bad ranges and unused ports, and the WAF should run the provider's managed rule sets plus rate-based rules on authentication endpoints. The "allow outbound 0.0.0.0/0" default is usually fine for egress but should be revisited for data-exfiltration-sensitive workloads — egress filtering to known service endpoints shrinks the exfiltration channel.

## 14. Container and Kubernetes Security: An Assessment Walkthrough

A defensible Kubernetes posture can be assessed with a checklist that mirrors how attackers actually move through clusters. Pseudocode for an automated posture check:

```
for each namespace:
    for each pod:
        assert securityContext.runAsNonRoot == true
        assert securityContext.readOnlyRootFilesystem == true
        assert capabilities.drop contains "ALL"
        assert seccompProfile.type == "RuntimeDefault" or "Localhost"
        assert no hostNetwork / hostPID / hostIPC
        assert no privileged containers
        assert serviceAccount automountServiceAccountToken == false unless needed
    for each serviceAccount:
        assert no cluster-admin bindings outside kube-system
        assert RBAC verbs minimized to get/list/watch/patch as needed
    for each networkPolicy:
        assert default-deny ingress+egress exists per namespace
    for each admission webhook:
        assert image signature verification enforced
        assert resource limits/requests set (DoS protection)
cluster-level:
    assert API server audit logging enabled and shipped off-cluster
    assert etcd encryption at rest enabled
    assert RBAC: no wildcard "*" verbs/resources for non-admin roles
```

The reasoning behind each check: non-root and dropped capabilities eliminate the most common container-escape primitives; read-only root filesystems force malware to live in memory or tmpfs (which aids detection); seccomp filters syscalls that exploits need (e.g., `ptrace`, `mount`); and default-deny network policies contain lateral movement between pods — the Kubernetes equivalent of VLAN segmentation. Admission controllers (Kyverno, OPA Gatekeeper, or the built-in Pod Security Admission) are where these checks run continuously rather than as one-off audits, because cluster state drifts.

Two operational patterns deserve emphasis. First, secrets: Kubernetes Secrets are base64-encoded, not encrypted, by default — treat them as plaintext. External Secrets Operator or CSI drivers fetch from Vault/KMS at mount time so secrets never persist in etcd unencrypted. Second, supply chain: pin images by digest (`image@sha256:...`), not by tag — tags are mutable and a compromised registry can silently swap `:latest`. Verify signatures at admission with cosign policies; unsigned images should be rejected outright in production namespaces.

## 15. CSPM Tool Selection Criteria

Choosing a cloud security posture tool is a maturity exercise. Evaluation criteria worth scoring: coverage of your cloud providers and services (a tool blind to your serverless platform is a gap); detection of identity risks (over-permissive roles, unused credentials) not just infrastructure misconfigurations; integration with your CI/CD pipeline for shift-left checks; remediation workflow (ticketing, ownership mapping, SLA tracking); and false-positive rate — a tool that cries wolf trains analysts to ignore it. CNAPP platforms converge CSPM, CWPP, CIEM (cloud infrastructure entitlement management), and DSPM into one data model; that convergence matters because the same misconfiguration often spans multiple categories, and separate tools produce contradictory findings. Whatever the tool, the durable control is a defined remediation SLA per severity and evidence that exceptions are documented with expiry dates — posture without a feedback loop decays.

## 16. Exercises

1. **Policy audit.** Take a real IAM policy from your environment (or the example above) and enumerate every action/resource pair. For each pair, ask: could a compromised workload using this policy reach data outside its function? Rewrite it to least privilege.
2. **Shared-responsibility mapping.** For a SaaS CRM deployment and an IaaS web tier, draw the responsibility table for each layer and list which items *you* must configure, monitor, and audit.
3. **Kubernetes posture.** Pick a manifest from a public repo, run the checklist pseudocode mentally, and list which assertions fail. Which admission-control policy would catch each failure?
4. **Threat modeling.** Apply STRIDE to a serverless function that processes uploaded documents and writes results to a database. For each category, name one cloud-specific control.

## 17. Further Reading

- NIST SP 800-207 (Zero Trust Architecture) — the conceptual frame underlying modern cloud identity design.
- CIS Benchmarks for AWS/Azure/GCP and CIS Kubernetes Benchmark — concrete hardening checklists.
- CSA Cloud Security Guidance and the Cloud Controls Matrix — governance-level control catalog.
- *AWS Security Best Practices* whitepaper and the equivalent Azure/GCP security baselines — provider-maintained control sets.
- MITRE ATT&CK Cloud matrix — adversary technique taxonomy for cloud environments.

## 18. Data Protection Lifecycle in the Cloud

A useful way to reason about cloud data security is to walk the data lifecycle: create, store, use, share, archive, destroy. Each stage has distinct controls and distinct failure modes.

**Create.** Data enters the cloud through APIs, uploads, and service integrations. Controls: input validation at the edge, encryption on ingest, and classification tagging at creation time — data that is classified late is data that leaks through unmonitored channels. Tokenization and format-preserving encryption can protect the most sensitive fields before they ever reach general-purpose storage.

**Store.** Encryption at rest is table stakes; the differentiator is key management. Provider-managed keys protect against disk theft but not against a compromised cloud identity — anyone who can call the storage API can decrypt. Customer-managed keys (KMS/HSM-backed) add a separation-of-duties property: the identity that reads objects cannot necessarily decrypt them. Object versioning, immutable backups, and cross-region replication address availability and ransomware resilience. Backup testing is the control most organizations skip — an untested backup is a hypothesis, not a control.

**Use.** Data in use is the hardest stage: it must be decrypted to be processed. Confidential computing (enclaves, confidential VMs) protects data from the hypervisor and cloud operator but adds performance overhead and limited tooling. More prosaic controls dominate practice: field-level encryption for the most sensitive columns, tokenized references instead of raw identifiers, and query-level access logging to detect bulk extraction.

**Share.** Cross-account and cross-organization sharing is where cloud IAM becomes genuinely complex. IAM roles with external ID conditions prevent the confused-deputy problem where a third party's role can be assumed by an attacker-controlled account. Presigned URLs for object access must have short expirations and ideally be scoped to single objects. Data egress — transferring data out of the cloud account or region — deserves explicit monitoring because it is both a compliance boundary (data residency) and an exfiltration channel.

**Archive and destroy.** Retention policies automate lifecycle transitions to colder storage classes, but deletion is where most organizations fail: "deleted" objects in versioned buckets remain recoverable, snapshots retain data, and replicas in other regions persist. Cryptographic erasure — destroying the key that protects data — is the cleanest deletion guarantee and the reason key-management design matters at the architecture stage, not the cleanup stage.

## 19. Common Misconfiguration Patterns Worth Memorizing

Post-breach analyses repeatedly surface the same cloud misconfigurations. Internalizing these patterns makes posture reviews faster:

- **Public storage.** Buckets with `public-read` ACLs or bucket policies allowing `Principal: "*"` — including "temporary" test buckets forgotten after launch.
- **Wildcard IAM.** `"Action": "*"` or `"Resource": "*"` in policies attached to roles used by applications, CI/CD, or humans. Start from deny-all and add the minimum.
- **Open security groups.** `0.0.0.0/0` ingress on administrative ports (22, 3389, 5432) "temporarily" for debugging — temporary becomes permanent.
- **Metadata exposure.** SSRF in an application reaching the instance metadata service (IMDSv1) and harvesting temporary credentials. IMDSv2's session-oriented design exists precisely for this.
- **Logging gaps.** CloudTrail/S3 data events disabled, or logs written to buckets the same compromised identity can delete — destroying the evidence trail during the attack.
- **Privilege accumulation.** Roles that accumulate permissions over years as features are added — nobody removes access because nobody owns the role. Quarterly access reviews and unused-credential reports are the corrective.

## 20. Cloud Incident Response Specifics

Cloud incidents differ from on-premises incidents in three ways that shape response. First, evidence is API-driven: CloudTrail, flow logs, and access logs are the forensic record, so log preservation decisions happen in the first hour — copy audit logs to an isolated account before attackers with admin access can delete them. Second, containment uses cloud primitives: security group changes isolate instances, IAM policy edits revoke access, and resource deletion is fast but also destroys evidence — image first. Third, blast radius is account-scoped: a compromised identity in one account may reach others through role trust relationships, so incident scoping must enumerate cross-account trusts and federated identity providers, not just the affected resources. Tabletop exercises should specifically rehearse the "attacker has IAM admin in our prod account" scenario, because credential theft is the modal cloud intrusion.

The meta-lesson across all of these sections is that cloud security failures are overwhelmingly configuration and process failures, not novel cryptographic or protocol breaks. The cloud provider's infrastructure is among the most hardened targets on earth; the customer's control plane — IAM policies, bucket ACLs, network rules, CI pipelines — is where the realistic risk concentrates. Teams that treat cloud security as a tooling purchase rather than an engineering discipline consistently underperform teams that bake posture checks into deployment pipelines and review IAM changes with the same rigor as code changes.
