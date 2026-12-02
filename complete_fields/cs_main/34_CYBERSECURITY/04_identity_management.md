---
id: cs-004
title: "Identity and Access Management (IAM)"
domain: cybersecurity
subdomain: identity_management
abstract: "Enterprise identity lifecycle management: provisioning and deprovisioning, single sign-on, privileged access management, federation, identity governance, joiner-mover-leaver processes, and the operational practices that keep identity systems secure at scale."
keywords: [IAM, SSO, provisioning, PAM, identity governance, joiner-mover-leaver, federation, directory services]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["NIST SP 800-63", "Microsoft Entra ID documentation", "Okta Identity Cloud docs", "ISO/IEC 24760 identity management", "SailPoint/ Saviynt IGA frameworks"]
evidence_class: widely_accepted_practice
related: [cs-003, cs-001]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/04_identity_management.md
document_type: document
last_reviewed: 2026-11-25
---

# Identity and Access Management (IAM)

IAM manages the full lifecycle of digital identities — who exists in systems, what they can access, and how that changes over time. It's the operational layer on top of the authentication/authorization primitives of treatise 03.

## 1. The Identity Lifecycle

**Joiner-Mover-Leaver (JML)** — the canonical lifecycle:

- **Joiner**: new employee/contractor — create identity, provision accounts, assign roles, issue credentials.
- **Mover**: role change — update permissions, revoke old access, grant new.
- **Leaver**: termination — revoke all access immediately, archive identity, preserve audit trail.

Failure modes: orphaned accounts (leaver retains access), excessive permissions (mover accumulates access), delayed provisioning (business friction → shadow IT).

## 2. Directory Services and Identity Stores

- **Active Directory (Microsoft)**: on-premises directory — users, groups, computers, Group Policy; Kerberos/NTLM authentication; the enterprise standard for Windows environments.
- **LDAP**: protocol for directory access — OpenLDAP, FreeIPA; vendor-neutral but complex.
- **Cloud IdPs**: Entra ID (Azure AD), Okta, Ping Identity, Google Workspace — SaaS identity providers; manage users, groups, apps, policies.
- **HR systems as source of truth**: Workday, SAP SuccessFactors — identity provisioning driven by HR records (joiner/mover/leaver events).

## 3. Provisioning and Deprovisioning

- **Automated provisioning**: SCIM (System for Cross-domain Identity Management) standard — IdP pushes user changes to apps; reduces manual account creation.
- **Role mining**: analyze actual access patterns to derive roles — bottom-up RBAC discovery.
- **Access certification/recertification**: periodic review where managers confirm users still need access — combat entitlement creep.
- **Deprovisioning is critical**: orphaned accounts are a top breach vector — automate revocation, audit for stragglers.

## 4. Single Sign-On (SSO)

- **SAML 2.0**: XML-based, enterprise standard — assertion-based SSO.
- **OIDC**: modern alternative — JWT-based, API-friendly.
- **Benefits**: one credential, centralized policy, reduced password sprawl.
- **Risks**: IdP compromise = total compromise; session hijacking at IdP level; over-permissioned federation.

## 5. Privileged Access Management (PAM)

Admin/root access requires extra controls:

- **Vaulting**: credentials stored encrypted, retrieved on demand with approval.
- **Session recording**: record admin sessions for audit.
- **Just-in-time (JIT) access**: temporary elevation — request, approve, expire.
- **Standing privileges eliminated**: no permanent admin accounts.
- **Session isolation**: admin sessions in isolated environments (PAWs, jump hosts, privileged access workstations).

## 6. Federation and Trust

- **SAML/OIDC federation**: trust relationships between organizations — B2B SSO.
- **Federated identity**: user authenticates at home IdP, accesses partner resources — no password sharing.
- **Trust frameworks**: InCommon, eduGAIN for education/research; Kantara Initiative for trust frameworks.

## 7. Identity Governance and Administration (IGA)

- **Access reviews**: periodic certification campaigns.
- **SoD (Segregation of Duties)**: prevent conflicting permissions — e.g., can't both create and approve payments.
- **Policy management**: centralized policies enforced across apps.
- **Risk scoring**: anomalous access patterns trigger review.

## 8. Machine and Non-Human Identities

Modern IAM extends beyond humans:

- **Service accounts**: apps authenticating to other apps — client credentials, workload identity.
- **API keys/secrets**: machine credentials — vaulting, rotation, short-lived tokens.
- **Workload identity**: cloud-native — Kubernetes service accounts, SPIFFE/SPIRE for workload attestation.
- **Non-human identities often outnumber humans 10:1+** — a major blind spot in traditional IAM.

## 9. Practical Considerations

- **MFA everywhere**: phishing-resistant MFA (FIDO2) for all users; risk-based step-up for sensitive operations.
- **Passwordless**: eliminate passwords where possible — FIDO2 keys, magic links (with caveats), certificate-based.
- **Continuous evaluation**: risk signals (impossible travel, new device, anomalous behavior) trigger re-authentication.
- **Identity as attack surface**: IdPs are high-value targets — protect them accordingly (treatise 07 on infrastructure).

## 10. Summary

IAM manages the identity lifecycle from provisioning through deprovisioning, with SSO for federated access, PAM for privileged elevation, IGA for governance, and emerging coverage of machine identities. The operational discipline — joiner-mover-leaver automation, access certification, orphaned account elimination — is what separates mature IAM programs from checkbox compliance.

## 11. Joiner-Mover-Leaver Automation in Detail

The JML process is where IAM programs succeed or fail operationally. A mature implementation:

**Joiner flow**:
1. HR system creates employee record (Workday, SAP SuccessFactors, BambooHR).
2. HRIS event triggers provisioning workflow — SCIM push to IdP or direct API call.
3. IdP creates user identity, assigns to groups based on role/department/location attributes.
4. Group membership drives app provisioning — user appears in Slack, GitHub, Google Workspace, etc.
5. Manager receives task to confirm/correct initial access entitlements.
6. Credentials issued (or FIDO2 key enrollment scheduled).

**Mover flow** (role change — the most commonly neglected):
1. HRIS event fires on title/department change.
2. System calculates entitlement delta — new role permissions minus old.
3. Old access revoked, new granted — ideally in a single transaction to avoid gaps or overlaps.
4. Access certification triggered for the changed entitlements.

**Leaver flow** (termination — the highest-risk failure):
1. HRIS termination event fires.
2. **Immediate**: IdP account disabled, all sessions revoked, MFA tokens invalidated.
3. **Within hours**: app access revoked via SCIM deprovisioning.
4. **Within days**: data ownership transferred (emails, files, repositories) to manager.
5. **Audit**: log records who had access, when it was revoked, what data was touched.

**Failure modes observed in real breaches**: leaver retains VPN access for weeks; contractor account never deprovisioned; shared account used by departed employee; service account owned by leaver still running.

## 12. Provisioning Protocols and Standards

- **SCIM 2.0** (RFC 7643/7644): standard REST API for user/group provisioning — IdP pushes user CRUD operations to apps. Supported by Okta, Entra ID, OneLogin; adopted by most SaaS apps.
- **SAML 2.0**: assertion-based SSO — still dominant in enterprise despite age; XML-based, complex.
- **OIDC**: modern alternative — simpler, JSON/JWT-based, better for APIs and mobile.
- **LDAP**: directory access protocol — OpenLDAP, AD LDS; legacy but still used for on-prem.
- **Workload Identity Federation**: cloud-native — Kubernetes service accounts, AWS IAM Roles for Service Accounts (IRSA), SPIFFE/SPIRE — eliminates long-lived cloud credentials.

**Provisioning anti-patterns**:
- Manual account creation (error-prone, slow, untracked).
- Direct database writes bypassing IdP (creates orphaned state).
- Shared/service accounts used by humans (no accountability).
- Periodic batch sync instead of event-driven (delays create windows of excessive access).

## 13. Privileged Access Management Patterns

PAM addresses the fact that admin credentials are the highest-value targets:

**Credential vaulting**: store privileged credentials in encrypted vault (CyberArk, BeyondTrust, HashiCorp Vault). Users request access → approval workflow → credentials released for session → session recorded → credentials rotated after use. Admins never see the actual password — the vault injects it.

**Session recording**: every privileged session captured (screen video or command log) — provides forensic evidence and deterrent. Common for database admin, server admin, network device access.

**Just-in-time (JIT) access**: no standing privileges — user requests elevation for specific task and duration (e.g., "database admin for 2 hours"). Approval → temporary credential issued → auto-expires. Eliminates the risk of permanent admin accounts being compromised.

**Privileged access workstations (PAWs)**: dedicated hardened machines for admin work — separate from daily-use laptops, no email/web browsing, application whitelisting. Prevents admin credential theft via endpoint compromise.

**Standing privilege elimination**: the goal state — every privileged action requires justification, approval, and is time-bounded. Tools like Teleport, StrongDM, and Boundary implement zero-standing-privilege access.

## 14. Identity Governance and Administration (IGA) in Practice

IGA answers: "Who has access to what, and should they?"

**Access certification campaigns**: periodic reviews where managers certify that each report's access is still needed. Typical cycle: quarterly for standard access, monthly for privileged. Findings: orphaned accounts, excessive permissions, role mismatches.

**Segregation of Duties (SoD)**: prevent conflicting permissions that enable fraud — classic example: accounts payable clerk who can both create vendors and approve payments. IGA tools detect SoD violations during provisioning.

**Role mining**: analyze actual access patterns (who accesses what) to discover natural role groupings — bottom-up RBAC. Reduces role explosion by deriving roles from usage rather than org charts.

**Entitlement management**: the complete set of permissions a user holds across all systems — often exceeds what their job requires because access accumulates over time ("entitlement creep"). IGA provides the inventory and review mechanism to combat it.

**Risk scoring**: combine signals — user role, access scope, authentication method, location, time, device — to score access risk. High-risk access triggers enhanced review or step-up authentication.

## 15. Machine and Non-Human Identity Management

Modern environments have far more machine identities than human ones:

- **Service accounts**: apps calling other apps — should use short-lived tokens (OAuth client credentials with JWT), not static passwords.
- **API keys**: often long-lived, over-privileged, embedded in code — migrate to secret managers with rotation.
- **Workload identity**: Kubernetes service accounts with projected tokens, SPIFFE IDs — cryptographic workload attestation.
- **CI/CD identities**: pipeline credentials — often god-mode access; should be scoped to specific operations.
- **IoT/device identities**: certificates, TPM-backed keys — unique per device, revocable.

**The numbers**: enterprise surveys consistently find non-human identities outnumber human identities 10:1 to 50:1 — yet receive a fraction of the governance attention. Machine identity sprawl is a major blind spot: orphaned service accounts, unused API keys, and over-privileged CI/CD tokens are common breach vectors.

## 16. Federation Patterns

Federation extends trust across organizational boundaries:

- **B2B SSO**: partner companies federate — user authenticates at their IdP, accesses your resources via SAML/OIDC assertion. No password sharing.
- **InCommon/eduGAIN**: research and education federation — thousands of institutions share trust framework.
- **Kantara Initiative**: trust framework specifications for identity assurance.
- **eIDAS** (EU): qualified electronic signatures and trust services — legal equivalence for e-signatures.

**Federation risks**: IdP compromise at partner = access to your resources; over-broad attribute release (partner gets more user data than needed); trust relationship decay (partner acquired, contract ended, but federation remains).

## 17. IAM Program Maturity Model

IAM programs evolve through maturity stages:

| Level | Characteristics | Common failures |
|---|---|---|
| **Ad hoc** | Manual provisioning, no central IdP, password spreadsheets | Orphaned accounts, no deprovisioning, inconsistent policies |
| **Managed** | Central IdP, automated JML, basic RBAC, MFA for admins | Role explosion, manual access reviews, service account sprawl |
| **Defined** | SCIM provisioning, SSO everywhere, PAM for privileged, quarterly certifications | Machine identity gaps, policy inconsistencies, shadow IT |
| **Measured** | Risk-based access, continuous evaluation, automated SoD, full IGA | Integration complexity, false positives in risk scoring |
| **Optimized** | Zero standing privilege, passwordless, continuous diagnostics, AI-assisted governance | Requires mature security culture and tooling investment |

Most organizations operate at levels 1–2; reaching level 3–4 requires sustained investment in automation and process discipline.

## 18. Exercises

1. **JML design**: Design a joiner-mover-leaver workflow for a 500-person company using Workday + Okta + Slack + GitHub + AWS. What events trigger what actions? Where are the failure points?
2. **PAM evaluation**: Compare CyberArk vs. Teleport vs. HashiCorp Vault for a cloud-native startup. Which fits? What are the tradeoffs?
3. **Access certification**: You're running a quarterly certification for 200 users. 15% have access they shouldn't. What's your remediation process? How do you prevent this recurring?
4. **Machine identity audit**: Inventory the non-human identities in a typical microservices deployment. What credentials exist? Which are long-lived vs. short-lived? What's the risk ranking?
5. **Federation risk**: Your company federates SSO with a partner via SAML. The partner is acquired by a competitor. What happens to the trust relationship? What controls should have been in place?

## 19. Further Reading

- NIST SP 800-63 — Digital Identity Guidelines (identity proofing, authentication, federation).
- ISO/IEC 24760 — Identity management framework.
- Microsoft Entra ID documentation and Zero Trust guidance.
- "Solving Identity Management in Modern Applications" (Yvonne Wilson, Abhishek Hingnikar) — practical IAM patterns.
- CSA "SDP Specification" — Software-Defined Perimeter for zero-trust access.
- Teleport documentation — zero-standing-privilege access patterns.

## 20. Directory Services Architecture

Directory services are the backbone of enterprise identity — understanding their architecture reveals both capabilities and attack surface.

**Active Directory (Microsoft)**:
- **Domain Controllers**: servers hosting AD database — authenticate users, enforce Group Policy.
- **Kerberos**: ticket-based authentication — TGT (Ticket Granting Ticket) → service tickets. Time-limited, mutual authentication.
- **NTLM**: legacy challenge-response — still used for local auth, fallback when Kerberos fails. Vulnerable to pass-the-hash, relay attacks.
- **LDAP/LDAPS**: directory access protocol — query users, groups, attributes. LDAPS encrypts; plain LDAP sends credentials cleartext.
- **Group Policy Objects (GPOs)**: centralized configuration — security settings, software deployment, registry policies. Attackers target GPOs for persistence and privesc.

**OpenLDAP/FreeIPA**:
- Open-source LDAP — flexible but requires expertise to secure.
- FreeIPA — integrated identity management (LDAP + Kerberos + DNS + CA) for Linux environments.

**Cloud IdPs**:
- **Entra ID (Azure AD)**: Microsoft's cloud identity — hybrid with on-prem AD via Azure AD Connect sync.
- **Okta**: SaaS IdP — universal directory, SSO, MFA, lifecycle management.
- **Google Workspace**: identity + productivity suite — deeply integrated with Google services.
- **Ping Identity**: enterprise federation — complex multi-protocol support.

**Attack surface**: directory services are high-value targets — compromise gives attacker access to all managed identities. AD attacks (Kerberoasting, AS-REP roasting, DCSync, Golden Ticket) are well-documented; cloud IdPs face OAuth/OIDC-specific attacks (token theft, consent phishing).

## 21. Identity Provider Selection Criteria

Choosing an IdP is a strategic decision:

| Criteria | Questions to ask |
|---|---|
| **Protocol support** | SAML, OIDC, LDAP, SCIM — which apps need which? |
| **MFA options** | FIDO2, TOTP, push, biometrics — phishing-resistant options? |
| **Lifecycle management** | Automated JML? SCIM provisioning? HR system integration? |
| **PAM integration** | Privileged access management? JIT elevation? Session recording? |
| **Federation** | B2B SSO? Multi-tenant support? Partner onboarding? |
| **Risk-based auth** | Adaptive authentication? Continuous evaluation? UEBA? |
| **Compliance** | SOC 2, ISO 27001, FedRAMP, GDPR — which certifications? |
| **Cost** | Per-user pricing? Feature tiers? Hidden costs for MFA/PAM? |
| **Vendor lock-in** | Data export? Protocol standards? Exit strategy? |

**Common mistakes**: choosing IdP for SSO only without considering lifecycle management; ignoring machine identity needs; selecting on features not used; no exit strategy.

## 22. Identity Security Operations

IAM isn't just implementation — it requires ongoing operations:

**Access reviews**: quarterly certifications for standard access, monthly for privileged. Findings: orphaned accounts, excessive permissions, role mismatches. Remediation: revoke, right-size, document exceptions.

**Orphaned account detection**: accounts with no login in 90+ days, accounts owned by departed employees, service accounts with no owner. Automated cleanup vs. manual investigation.

**Privileged access audits**: who has admin rights, when did they last use them, are they still needed? Standing privileges should be time-limited or JIT.

**MFA coverage**: % of users with MFA enrolled, % of privileged accounts with phishing-resistant MFA. Target: 100% for privileged, >95% for standard.

**Identity threat detection**: impossible travel (login from US then China in 1 hour), credential stuffing patterns, unusual access times, new device + new location. Feed into SIEM for correlation.

**Joiner/mover/leaver metrics**: time to provision, time to deprovision, % automated vs. manual, orphaned account count, access certification completion rate.

## 23. Privacy and Identity

Identity management intersects with privacy regulation:

**GDPR right to erasure**: when a user requests deletion, their identity records must be deleted — but audit logs may need retention. Anonymize vs. delete; pseudonymize where possible.

**Data minimization**: collect only necessary identity attributes — don't gather data "just in case." Each attribute is a privacy liability.

**Purpose limitation**: identity data collected for authentication shouldn't be reused for marketing, analytics, or other purposes without consent.

**Consent management**: track what users consented to, when, for what purpose — required for GDPR compliance.

**Privacy-preserving authentication**: anonymous credentials (Idemix, BBS+), selective disclosure (prove age without revealing birthdate), zero-knowledge proofs — emerging techniques for privacy-preserving identity.

## 24. Exercises (Continued)

6. **IdP evaluation**: Your company (300 employees, hybrid cloud/on-prem, uses Slack/GitHub/AWS) needs to choose between Okta, Entra ID, and Google Workspace. Score each on the criteria in §21.
7. **AD security audit**: You're assessing an on-prem AD environment. What are the top 5 attack paths? How do you detect Kerberoasting attempts?
8. **Orphaned account hunt**: Write a PowerShell script or LDAP query to find accounts with no login in 90 days. How do you distinguish legitimate service accounts?
9. **Privacy impact**: Your IAM system stores employee home addresses for badge access. Under GDPR, what are your obligations? How do you handle a deletion request?
10. **JML metrics**: Design metrics to measure your JML process effectiveness. What targets would you set for provisioning time, deprovisioning time, and orphaned accounts?

## 25. Identity Analytics and Machine Learning

Modern IAM uses analytics to detect anomalies and optimize access:

**User behavior analytics (UBA)**: baseline normal behavior per user — login times, locations, accessed resources, data volumes. Deviations trigger alerts: impossible travel, unusual data access, new device + new location.

**Risk-based authentication**: combine signals — device trust, location, time, behavior history, threat intel — to score authentication risk. High risk → step-up auth (MFA, CAPTCHA, re-auth). Low risk → streamlined access.

**Access recommendation engines**: ML suggests access based on role similarity — "users with your role typically have these permissions." Reduces over-provisioning by suggesting minimum necessary access.

**Orphaned account detection**: ML identifies accounts unlikely to be used — no login history, no resource access, owner departed. Prioritizes cleanup efforts.

**Anomaly detection in provisioning**: unusual provisioning patterns — bulk account creation, unusual role assignments, access grants outside normal hours — may indicate compromise or insider threat.

**Challenges**: false positives (legitimate unusual behavior flagged), privacy concerns (behavioral monitoring), bias in ML models, explainability (why was access denied?).

## 26. Identity in the Zero Trust Model

Zero trust architecture (NIST SP 800-207) makes identity the primary security boundary:

- **Identity is the perimeter**: no implicit trust based on network location — every request authenticated and authorized.
- **Strong identity foundation**: phishing-resistant MFA (FIDO2/WebAuthn) becomes mandatory, not optional.
- **Device identity**: certificates, TPM-backed keys — device posture informs access decisions.
- **Workload identity**: SPIFFE/SPIRE, cloud IAM roles — machine identities get same rigor as human.
- **Continuous evaluation**: risk signals (user behavior, device health, threat intel) dynamically adjust access — not just at login.
- **Policy enforcement points**: PDP/PEP architecture — policy decision point evaluates identity + context, enforcement point applies decision at resource.

**IAM's role in zero trust**: IdP becomes the policy decision point — authentication, authorization, risk evaluation all centralized. This increases IdP criticality — compromise = total compromise, requiring enhanced protection (PAM for IdP admins, hardware-backed keys, anomaly detection on IdP itself).
