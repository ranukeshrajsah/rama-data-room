---
id: cl-07-cloud-security
title: "Cloud Security"
domain: cloud-computing
subdomain: security
description: "Security in cloud computing: the shared responsibility model, identity and access management (IAM), encryption (at rest, in transit), network security, secrets management, compliance frameworks (SOC 2, ISO 27001, HIPAA, PCI DSS), and cloud security best practices and tools."
abstract: "This treatise examines cloud security fundamentals and practices. It develops the shared responsibility model—what the provider secures (physical infrastructure) vs what you secure (data, applications, access)—then covers identity and access management: IAM users/roles/policies, multi-factor authentication, least privilege, and federated identity. It examines encryption: at-rest (KMS, encrypted storage) and in-transit (TLS, mTLS). It covers network security (security groups, WAF, DDoS protection), secrets management (AWS Secrets Manager, Azure Key Vault, HashiCorp Vault), and compliance (SOC 2, ISO 27001, HIPAA, PCI DSS, FedRAMP). It provides best practices for securing cloud workloads and common pitfalls to avoid."
keywords: [cloud security, IAM, encryption, shared responsibility, compliance, secrets management, zero trust]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "AWS Security Best Practices; Azure Security Best Practices; GCP Security Best Practices"
  - "NIST SP 800-145; CIS Cloud Security Benchmarks"
  - "CSA Cloud Security Guidance; Well-Architected Security Pillar"
evidence_class: officially_specified
related: [cl-06-cloud-networking, cl-05-iac, cl-01-service-models]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/23_CLOUD_COMPUTING/07_cloud_security.md
document_type: document
last_reviewed: 2026-11-25
---

# Cloud Security

## 1. Shared Responsibility Model

Cloud security is a shared responsibility between provider and customer:

| Layer | Provider | Customer |
|---|---|---|
| Physical data centers | ✅ | ❌ |
| Hypervisor/host OS | ✅ (IaaS) / ❌ (PaaS/SaaS) | ❌ / ✅ |
| Guest OS | ❌ (IaaS) / ✅ (PaaS/SaaS) | ✅ (IaaS) / ❌ |
| Application code | ❌ | ✅ |
| Data | ❌ | ✅ |
| Access management | Partial | ✅ |
| Configuration | Partial | ✅ |

**Key insight**: as you move up the service model stack (IaaS → PaaS → SaaS), provider responsibility increases, but you never relinquish data and access management.

## 2. Identity and Access Management (IAM)

IAM controls who can access what.

### 2.1 AWS IAM

- **Users**: individual identities (avoid for apps; use roles).
- **Roles**: assumed by services/users; temporary credentials.
- **Policies**: JSON documents defining permissions.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": ["s3:GetObject", "s3:ListBucket"],
    "Resource": [
      "arn:aws:s3:::my-bucket",
      "arn:aws:s3:::my-bucket/*"
    ]
  }]
}
```

### 2.2 Best Practices

- **Least privilege**: grant minimum permissions needed.
- **MFA**: multi-factor authentication for all users.
- **Roles over users**: use IAM roles for EC2/ECS/Lambda instead of access keys.
- **Federation**: integrate with corporate IdP (SAML, OIDC) instead of separate cloud users.
- **Regular audits**: review unused users, roles, permissions; CloudTrail for API logging.
- **No root access**: lock down root account; use IAM for daily work.

### 2.3 Azure AD / Entra ID

Azure's identity service: users, groups, applications, conditional access, MFA, PIM (Privileged Identity Management).

### 2.4 GCP IAM

Google Cloud IAM: principals (users, groups, service accounts), roles (basic, predefined, custom), policies.

## 3. Encryption

### 3.1 At Rest

- **AWS KMS**: managed key service; encrypt EBS, S3, RDS, etc.
- **Azure Key Vault**: keys, secrets, certificates.
- **GCP Cloud KMS**: key management; CMEK (customer-managed encryption keys).
- **Database TDE**: transparent data encryption (RDS, Azure SQL, Cloud SQL).

Best practices: enable encryption by default; use customer-managed keys for control; rotate keys regularly.

### 3.2 In Transit

- **TLS/SSL**: encrypt all network traffic.
- **mTLS**: mutual TLS for service-to-service authentication.
- **Certificate management**: ACM (AWS), Key Vault (Azure), Certificate Manager (GCP).

## 4. Network Security

### 4.1 Security Groups / NSGs / Firewall Rules

Stateful firewalls at instance/subnet level; restrict inbound/outbound traffic.

### 4.2 WAF (Web Application Firewall)

- **AWS WAF**: protects ALB/CloudFront/API Gateway; OWASP Top 10 rules.
- **Azure WAF**: Application Gateway, Front Door.
- **GCP Cloud Armor**: load balancer protection; DDoS, WAF rules.

### 4.3 DDoS Protection

- **AWS Shield**: Standard (free) and Advanced (paid).
- **Azure DDoS Protection**: Basic and Standard.
- **GCP Cloud Armor**: DDoS protection.

### 4.4 Network Segmentation

- **Public subnets**: load balancers, bastion hosts.
- **Private subnets**: application servers, databases.
- **Database subnets**: isolated; no internet access.
- **VPC endpoints**: private connectivity to cloud services.

## 5. Secrets Management

Never store secrets in code or environment variables.

- **AWS Secrets Manager**: rotate secrets, integrate with RDS.
- **Azure Key Vault**: secrets, keys, certificates.
- **GCP Secret Manager**: secrets management.
- **HashiCorp Vault**: multi-cloud; dynamic secrets; encryption as a service.
- **External Secrets Operator**: Kubernetes integration.

## 6. Compliance Frameworks

### 6.1 Major Frameworks

- **SOC 2**: service organization controls; security, availability, confidentiality.
- **ISO 27001**: information security management system.
- **HIPAA**: healthcare data protection (US).
- **PCI DSS**: payment card industry data security.
- **GDPR**: EU data protection.
- **FedRAMP**: US government cloud security.
- **CIS Benchmarks**: configuration best practices.

### 6.2 Cloud Provider Compliance

- **AWS**: SOC 2, ISO 27001, HIPAA, PCI DSS, FedRAMP, GDPR.
- **Azure**: similar; plus CSA STAR.
- **GCP**: similar; plus FedRAMP High.

Provider compliance covers infrastructure; you must ensure your configuration meets requirements.

## 7. Zero Trust Security

Never trust, always verify; assume breach.

Principles:
- **Verify explicitly**: authenticate/authorize every request.
- **Least privilege access**: just-in-time, just-enough access.
- **Assume breach**: limit blast radius; segment networks; monitor continuously.

Implementation:
- **Identity**: strong auth (MFA), continuous verification.
- **Network**: micro-segmentation, encrypted traffic.
- **Workload**: runtime security, container scanning.
- **Data**: encryption, DLP, classification.

## 8. Common Pitfalls

- **Public S3 buckets**: accidentally expose data; use bucket policies, block public access.
- **Overly permissive IAM**: `*` actions/resources; violates least privilege.
- **Unencrypted data**: enable encryption by default.
- **No MFA**: enable for all users.
- **Unpatched systems**: automate patching; use managed services.
- **No logging**: enable CloudTrail, Azure Activity Log, GCP Audit Logs.
- **Secrets in code**: use secrets managers.
- **No backups**: enable automated backups; test restores.

## 9. Security Tools

- **CSPM**: Cloud Security Posture Management (Wiz, Prisma Cloud, Orca).
- **CWPP**: Cloud Workload Protection Platform.
- **SIEM**: Security Information and Event Management (Splunk, QRadar, Sentinel).
- **Vulnerability scanning**: Tenable, Qualys, Inspector.
- **Container security**: Falco, Aqua, Sysdig.

## 10. Best Practices Summary

1. **Shared responsibility**: understand what you vs provider secure.
2. **Least privilege IAM**: minimal permissions, MFA, roles over users.
3. **Encryption everywhere**: at rest and in transit.
4. **Network segmentation**: private subnets, security groups, WAF.
5. **Secrets management**: never in code; use vaults.
6. **Logging and monitoring**: CloudTrail, flow logs, SIEM.
7. **Automated patching**: managed services, patch management.
8. **Compliance**: understand requirements; use provider attestations.
9. **Zero trust**: verify explicitly, assume breach.
10. **Regular audits**: review access, configurations, vulnerabilities.

## 11. Summary

Cloud security is a shared responsibility: providers secure infrastructure; you secure data, applications, and access. IAM, encryption, network security, secrets management, and compliance are core pillars. Zero trust principles guide modern security architecture. The cloud offers powerful security tools but also new risks—misconfiguration, over-permissioned access, exposed data. Security must be built-in from the start, not bolted on later.

## 12. Identity and Access Management (IAM) in Depth

IAM is the cornerstone of cloud security. It controls who (identity) can do what (permissions) on which resources.

### Core IAM Concepts

- **Identities**: Users, groups, roles, service accounts. Each has a unique identifier.
- **Policies**: JSON documents defining permissions. Policies specify actions (e.g., `s3:GetObject`), resources (e.g., `arn:aws:s3:::bucket/*`), and conditions (e.g., IP address, MFA required).
- **Roles**: Temporary credentials assumed by users, services, or external identities. Roles are preferred over long-lived access keys.
- **Permissions boundaries**: Limit the maximum permissions an identity can have, even if policies grant more.

### IAM Policy Structure

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowReadOnlyAccess",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::my-bucket",
        "arn:aws:s3:::my-bucket/*"
      ],
      "Condition": {
        "IpAddress": {
          "aws:SourceIp": "203.0.113.0/24"
        }
      }
    }
  ]
}
```

### Least Privilege Principle

Grant only the minimum permissions necessary for a task. Strategies:
- Start with no permissions; add only what's needed.
- Use AWS IAM Access Analyzer or similar tools to identify unused permissions.
- Regularly review and remove unused access keys and policies.
- Use permission boundaries to prevent privilege escalation.

### Multi-Factor Authentication (MFA)

MFA adds a second factor beyond password. Cloud providers support:
- Hardware tokens (YubiKey, RSA SecurID).
- Authenticator apps (Google Authenticator, Authy).
- SMS (less secure; vulnerable to SIM swapping).

Enforce MFA for all human users, especially privileged accounts. Require MFA for sensitive operations (deleting resources, modifying IAM policies).

### Federated Identity and SSO

Federate cloud IAM with enterprise identity providers (Okta, Azure AD, Google Workspace) using SAML or OIDC. Benefits:
- Centralized identity management.
- Single sign-on across cloud and on-premises.
- Automated user provisioning/deprovisioning.
- Consistent security policies.

## 13. Encryption in Depth

### Encryption at Rest

Data at rest is encrypted on storage media (disks, SSDs, object storage). Cloud providers offer:
- **Server-side encryption (SSE)**: Provider encrypts data automatically. Options: SSE-S3 (AWS), SSE-Azure (Azure), Google-managed encryption (GCP).
- **Customer-managed keys (CMK)**: Customer controls encryption keys via KMS (Key Management Service). Provides key rotation, access control, and audit logging.
- **Client-side encryption**: Customer encrypts data before uploading. Provides maximum control but requires key management.

Best practices:
- Enable encryption by default for all storage services.
- Use customer-managed keys for sensitive data requiring compliance.
- Implement key rotation policies.
- Use separate keys for different environments and data classifications.

### Encryption in Transit

Data in transit is encrypted during transmission. Requirements:
- **TLS/SSL**: Encrypt all HTTP/HTTPS traffic. Use TLS 1.2 or higher; disable older protocols.
- **mTLS (mutual TLS)**: Both client and server authenticate with certificates. Used for service-to-service communication in microservices.
- **IPsec/VPN**: Encrypt site-to-site and remote access VPNs.
- **MACsec**: Encrypt layer 2 traffic in data centers and cloud networks.

Best practices:
- Enforce TLS for all external and internal communication.
- Use certificate management services (AWS ACM, Azure Key Vault, cert-manager).
- Implement HSTS (HTTP Strict Transport Security) for web applications.
- Monitor for weak cipher suites and expired certificates.

### Key Management

Cloud KMS services (AWS KMS, Azure Key Vault, Google Cloud KMS) provide:
- Centralized key storage and access control.
- Key rotation and lifecycle management.
- Audit logging of key usage.
- Integration with encryption services.

Best practices:
- Use separate keys for different purposes (encryption, signing, HMAC).
- Implement key policies with least privilege.
- Monitor key usage and rotate keys regularly.
- Use hardware security modules (HSMs) for high-security workloads.

## 14. Network Security

### Security Groups and Network ACLs

Covered in cloud networking, but security-specific considerations:
- Use security groups for instance-level firewalling; NACLs for subnet-level.
- Restrict ingress to specific IP ranges or security groups.
- Deny all unnecessary ports; enable only required services.
- Use VPC Flow Logs to monitor traffic patterns.

### Web Application Firewall (WAF)

WAF protects web applications from common attacks (SQL injection, XSS, CSRF). Cloud WAF services:
- **AWS WAF**: Integrates with ALB, CloudFront, API Gateway.
- **Azure Web Application Firewall**: Integrates with Application Gateway, Front Door.
- **Cloud Armor**: GCP's WAF and DDoS protection.

Best practices:
- Deploy WAF for all public-facing applications.
- Start with managed rule sets (OWASP Top 10); customize as needed.
- Monitor WAF logs for false positives and attack patterns.
- Use rate limiting to prevent abuse.

### DDoS Protection

Cloud providers offer DDoS protection:
- **AWS Shield**: Standard (free) and Advanced (paid) protection.
- **Azure DDoS Protection**: Basic and Standard tiers.
- **Cloud Armor**: GCP's DDoS protection.

Best practices:
- Enable DDoS protection for all public-facing resources.
- Use CDN and load balancers to absorb volumetric attacks.
- Implement rate limiting and anomaly detection.
- Have an incident response plan for DDoS attacks.

## 15. Secrets Management

Secrets (passwords, API keys, certificates, tokens) must be managed securely:

### Cloud Secret Managers

- **AWS Secrets Manager**: Stores and rotates secrets; integrates with Lambda, ECS, EKS.
- **Azure Key Vault**: Stores secrets, keys, certificates; integrates with Azure services.
- **Google Secret Manager**: Stores and manages secrets; integrates with GCP services.

### HashiCorp Vault

Vault is an open-source secrets management tool supporting multiple backends (AWS, Azure, GCP, on-premises). Features: dynamic secrets, encryption as a service, lease management, audit logging.

### Best Practices

- Never store secrets in code, configuration files, or container images.
- Use environment variables or secret mounts for application access.
- Implement automatic rotation for database credentials and API keys.
- Use least privilege for secret access.
- Audit secret access and monitor for anomalies.
- Use separate secrets for different environments.

## 16. Compliance Frameworks

### SOC 2

SOC 2 (Service Organization Control 2) is an auditing framework for service organizations. It covers security, availability, processing integrity, confidentiality, and privacy. SOC 2 reports are essential for SaaS providers and cloud services.

### ISO 27001

ISO 27001 is an international standard for information security management systems (ISMS). It provides a framework for managing security risks. ISO 27001 certification demonstrates commitment to security.

### HIPAA

HIPAA (Health Insurance Portability and Accountability Act) regulates protected health information (PHI) in the US. Cloud providers offering HIPAA-compliant services must sign Business Associate Agreements (BAAs) and implement required safeguards.

### PCI DSS

PCI DSS (Payment Card Industry Data Security Standard) regulates handling of credit card data. Organizations processing card payments must comply with PCI DSS requirements.

### FedRAMP

FedRAMP (Federal Risk and Authorization Management Program) is the US government's cloud security certification program. FedRAMP authorization is required for cloud services used by federal agencies.

### Compliance Strategy

- Understand applicable frameworks for your industry and region.
- Map cloud controls to compliance requirements.
- Implement continuous compliance monitoring.
- Maintain audit trails and evidence collection.
- Use compliance automation tools (ScoutSuite, Prowler, CloudSploit).

## 17. Zero Trust Architecture

Zero trust assumes no implicit trust based on network location. Every request is authenticated and authorized regardless of source.

### Core Principles

- **Verify explicitly**: Always authenticate and authorize based on all available data points (identity, location, device health, service, data classification).
- **Least privilege access**: Limit user access with just-in-time and just-enough-access (JIT/JEA), risk-based adaptive policies, and data protection.
- **Assume breach**: Minimize blast radius and segment access; verify end-to-end encryption; use analytics to detect threats.

### Implementation

- **Identity-centric**: Strong authentication (MFA, passwordless), continuous validation.
- **Micro-segmentation**: Network policies, service mesh, zero-trust network access (ZTNA).
- **Device trust**: Device posture assessment, endpoint protection.
- **Data-centric security**: Encryption, data classification, DLP.

## 18. Cloud Security Tools and Services

### Cloud Security Posture Management (CSPM)

- **AWS Security Hub**: Aggregates security findings from AWS services.
- **Azure Security Center**: Unified security management for Azure and hybrid.
- **Google Security Command Center**: Security and risk management for GCP.
- **Prisma Cloud, Wiz, Orca**: Third-party CSPM tools.

### Cloud Workload Protection (CWPP)

- **AWS GuardDuty**: Threat detection using machine learning.
- **Azure Defender**: Threat protection for Azure and hybrid workloads.
- **Falco**: Open-source runtime security for containers and Kubernetes.

### Vulnerability Management

- **AWS Inspector**: Automated vulnerability assessment.
- **Azure Security Center**: Vulnerability assessment for VMs and containers.
- **Trivy, Grype**: Open-source container and filesystem scanners.

## 19. Common Cloud Security Pitfalls

1. **Overly permissive IAM policies**: `*` actions on `*` resources. Fix: least privilege, policy review.
2. **Public S3 buckets**: Accidental data exposure. Fix: block public access, enable access logging.
3. **Unencrypted data**: Data at rest or in transit unencrypted. Fix: enable encryption by default.
4. **Missing MFA**: Single-factor authentication for privileged accounts. Fix: enforce MFA.
5. **Unpatched vulnerabilities**: Outdated OS, libraries, containers. Fix: automated patching, image scanning.
6. **Insufficient logging**: No audit trail for security events. Fix: enable CloudTrail, Azure Monitor, Cloud Audit Logs.
7. **Shared credentials**: Using same credentials across environments. Fix: separate accounts, roles, secrets.
8. **No network segmentation**: Flat network with unrestricted communication. Fix: subnets, security groups, network policies.

## 20. Exercises

1. **IAM policy design**: Write an IAM policy allowing a developer to read/write to a specific S3 bucket but not delete objects or modify bucket policy. Include conditions for MFA and IP restrictions.
2. **Encryption strategy**: Design an encryption strategy for a healthcare application storing PHI. Specify encryption at rest, in transit, key management, and key rotation.
3. **Security audit**: Given a cloud architecture with public S3 buckets, no MFA, unencrypted RDS, and overly permissive security groups, identify all security issues and provide remediation steps.
4. **Zero trust implementation**: Design a zero trust architecture for a microservices application. Specify identity verification, network segmentation, device trust, and data protection controls.
5. **Compliance mapping**: Map the controls required for HIPAA compliance to AWS services and configurations. Identify which controls are provider-managed vs customer-managed.

## 22. Incident Response and Forensics

Cloud security incidents require specific response procedures:

- **Detection**: CloudTrail logs, GuardDuty alerts, Security Hub findings, SIEM integration.
- **Containment**: Revoke compromised credentials, isolate affected resources, block malicious IPs.
- **Eradication**: Remove malware, patch vulnerabilities, rotate secrets.
- **Recovery**: Restore from backups, verify integrity, monitor for recurrence.
- **Lessons learned**: Post-incident review, update policies and procedures.

Forensics in cloud: preserve logs, capture disk snapshots, analyze memory dumps; use provider forensic tools (AWS CloudTrail, Azure Sentinel, GCP Chronicle).

## 23. Cloud Security Posture Management (CSPM)

CSPM tools continuously monitor cloud security posture:

- **AWS Security Hub**: Aggregates findings from AWS services (GuardDuty, Inspector, Macie, Config).
- **Azure Security Center**: Unified security management; secure score, recommendations.
- **Google Security Command Center**: Security and risk management for GCP.
- **Third-party**: Prisma Cloud, Wiz, Orca Security, Lacework.

CSPM capabilities: misconfiguration detection, compliance monitoring, asset inventory, threat detection, remediation guidance.

## 24. Cloud Security Maturity Model

Security maturity levels:

1. **Initial**: Ad-hoc security, manual processes, reactive.
2. **Managed**: Basic controls, some automation, periodic reviews.
3. **Defined**: Standardized processes, documented policies, regular audits.
4. **Quantitatively managed**: Metrics-driven security, continuous monitoring.
5. **Optimizing**: Continuous improvement, threat intelligence, advanced analytics.

Higher maturity correlates with better security posture and compliance.

## 25. Further Reading

- "AWS Security Best Practices" — AWS security guidance.
- "Azure Security Best Practices" — Microsoft security guidance.
- "GCP Security Best Practices" — Google security guidance.
- "Cloud Security Alliance (CSA) Cloud Security Guidance" — comprehensive cloud security framework.
- NIST SP 800-145 — cloud computing security fundamentals.
- "Zero Trust Networks" by Evan Gilman and Doug Barth — zero trust architecture guide.
