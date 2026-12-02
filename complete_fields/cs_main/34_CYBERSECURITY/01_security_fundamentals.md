---
id: cs-001
title: "Security Foundations: Threat Models, CIA Triad, and Defense in Depth"
domain: cybersecurity
subdomain: foundations
abstract: "The conceptual foundations of cybersecurity: the CIA triad and its extensions, threat actors and motivations, security architecture principles, defense in depth, zero trust, risk management frameworks, and the adversarial mindset that underlies all security engineering."
keywords: [CIA triad, threat model, defense in depth, zero trust, risk management, security architecture, threat actors]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["NIST SP 800-53", "NIST CSF 2.0", "Saltzer & Schroeder 1975 protection principles", "Microsoft Zero Trust guidance", "ISO/IEC 27001"]
evidence_class: widely_accepted_practice
related: [cs-002, cs-003, cs-016]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/01_security_fundamentals.md
document_type: document
last_reviewed: 2026-11-25
---

# Security Foundations

Cybersecurity is the practice of protecting systems, data, and users from unauthorized access, misuse, or damage. This treatise establishes the conceptual vocabulary every security engineer uses.





## 1. The CIA Triad and Extensions

The classic triad:

- **Confidentiality**: information accessible only to authorized parties — encryption, access control.
- **Integrity**: data and systems unaltered by unauthorized parties — hashing, digital signatures, change control.
- **Availability**: systems and data accessible when needed — redundancy, DoS mitigation, backups.

Extensions in modern practice:

- **Authenticity**: verifying identity of entities — authentication, PKI.
- **Non-repudiation**: parties cannot deny actions — digital signatures, audit logs.
- **Privacy**: personal data protection beyond confidentiality — GDPR, data minimization.

Security properties trade against each other and against usability — perfect security that prevents all use is worthless.

## 2. Threat Actors and Motivations

- **Nation-states**: advanced persistent threats (APTs) — long dwell times, supply chain focus, intelligence objectives.
- **Cybercriminals**: ransomware, fraud, extortion — financial motivation, ransomware-as-a-service ecosystems.
- **Hacktivists**: ideological — DDoS, defacement, data leaks.
- **Insiders**: employees, contractors — accidental (negligence) or malicious (disgruntlement, espionage).
- **Script kiddies / opportunists**: automated scanning, known exploits — low sophistication, high volume.

Attack economics: defenders must protect everything; attackers need one weakness. This asymmetry shapes defense strategy.

## 3. Security Architecture Principles

**Saltzer & Schroeder's 1975 principles** remain foundational:

- **Economy of mechanism**: simpler = more secure.
- **Fail-safe defaults**: deny by default.
- **Complete mediation**: check every access — no cached authorization.
- **Open design**: security through obscurity is not security.
- **Separation of privilege**: require multiple conditions for access.
- **Least privilege**: minimal permissions necessary.
- **Least common mechanism**: shared mechanisms minimized.
- **Psychological acceptability**: security that users circumvent is useless.

## 4. Defense in Depth

Layered security: no single control is perfect, so multiple independent controls overlap — perimeter (firewall), network (segmentation), host (hardening), application (secure coding), data (encryption), human (training). An attacker must breach every layer; defenders need only stop them at one.

Complementary: **zero trust** — never trust, always verify; every request authenticated/authorized regardless of network location. Identity becomes the perimeter.

## 5. Risk Management

Security is risk management, not risk elimination:

- **NIST RMF**: categorize → select → implement → assess → authorize → monitor.
- **FAIR model**: factor risk into loss event frequency and magnitude.
- **Risk = likelihood × impact**: prioritize by expected loss, not worst case.
- **Accept/transfer/mitigate/avoid**: risk treatment options — sometimes accepting risk is rational (cost > benefit).

## 6. Security Metrics and Governance

- **Mean time to detect (MTTD) / respond (MTTR)**: incident response KPIs.
- **Patch latency**: time from CVE publication to remediation.
- **Coverage metrics**: % systems with EDR, MFA coverage, backup success rates.
- **Compliance ≠ security**: ISO 27001/SOC 2 certify processes, not outcomes — checkbox compliance can coexist with breaches (see treatise 16).

## 7. The Adversarial Mindset

Security engineering requires thinking like an attacker: what can go wrong, what assets matter, what assumptions can be violated. Threat modeling (treatise 02) operationalizes this — but the mindset pervades every layer from design to operations.

## 8. Summary

Cybersecurity foundations rest on: CIA triad for property definitions, threat actor models for adversary understanding, Saltzer-Schroeder principles for architecture, defense in depth for layered protection, zero trust for modern perimeter-less environments, and risk management for rational prioritization. Every subsequent treatise applies these concepts to specific domains.

## 9. Formal Definitions of Security Properties

Informal descriptions of confidentiality, integrity, and availability hide a great deal of precision that matters when reasoning about protocols and systems formally.

### 9.1 Confidentiality as indistinguishability

A system provides confidentiality for a secret $m$ if an adversary who observes the system's outputs cannot distinguish which of two candidate secrets was used. Formally, a public-key encryption scheme is *IND-CPA secure* (indistinguishable under chosen-plaintext attack) if no probabilistic polynomial-time adversary can win the following game with probability meaningfully better than $1/2$:

1. The challenger generates a key pair $(pk, sk)$ and gives $pk$ to the adversary.
2. The adversary adaptively submits two equal-length messages $m_0, m_1$.
3. The challenger samples a uniform bit $b \in \{0,1\}$ and returns $c^* = \mathrm{Enc}(pk, m_b)$.
4. The adversary outputs a guess $b'$ and wins if $b' = b$.

A symmetric-key analogue, IND-CCA (indistinguishability under chosen-ciphertext attack), additionally gives the adversary a decryption oracle for all ciphertexts *except* $c^*$. The security parameter $\lambda$ (e.g., key length) makes "meaningfully better" formal: the adversary's advantage must be negligible in $\lambda$, i.e., smaller than $1/p(\lambda)$ for every polynomial $p$. This is the standard vocabulary of provable security — see the cryptography treatises in this corpus for details.

### 9.2 Integrity as authenticity plus unforgeability

Integrity in the cryptographic sense is usually expressed through *message authentication*: a MAC scheme lets a verifier distinguish tags produced under the shared key from tags produced without it. A signature scheme provides *existential unforgeability under chosen-message attack* (EUF-CMA): the adversary may obtain signatures on messages of its choice but cannot produce a valid signature on a *new* message. The subtlety — "new" means not previously queried — is what makes the definition workable; without it, even an honestly signing oracle trivially "forges" signatures on messages it already signed.

At the system level, integrity additionally means state transitions preserve invariants: an authorized state machine may only move along permitted edges. Access-control failures are integrity failures because they permit state transitions the policy forbids.

### 9.3 Availability as a quantitative property

Unlike confidentiality and integrity, availability admits a quantitative formulation: a system is available to a degree measured by, for example, the fraction of requests served within a latency bound over a time window. Service-level objectives (SLOs) express this as targets such as "99.9% of requests complete in under 300 ms over a 30-day window." Denial-of-service attacks are attacks on this quantitative property; mitigations (rate limiting, redundancy, scrubbing) raise the cost to the attacker rather than eliminating the threat entirely.

### 9.4 The fundamental tension

The three properties compete. Encryption provides confidentiality and integrity but consumes CPU and adds latency, trading against availability. Logging supports non-repudiation and detection but records sensitive data, trading against confidentiality. Availability mechanisms like caching can serve stale data, trading against integrity. A security engineer's core skill is articulating which property is being sacrificed and whether the trade is acceptable for the asset in question.

## 10. A Worked Risk Calculation

Risk management becomes concrete when applied to a real decision. Consider a small e-commerce company deciding whether to migrate its payment database to a managed database service.

**Asset**: customer payment records, 200,000 rows. Estimated impact if confidentiality fails: regulatory fines, card-brand penalties, fraud losses, reputational damage — the company estimates single-event loss magnitude at approximately $2.4M.

**Threat events and likelihoods** (annualized):

| Threat event | Annual likelihood (pre-migration) | Annual likelihood (post-migration) | Loss if realized |
|---|---|---|---|
| SQL injection exposes card data | 15% | 3% (provider WAF + parameterized defaults) | $2.4M |
| Insider exfiltration | 8% | 4% (provider access controls + audit) | $1.8M |
| Ransomware encrypts DB host | 12% | 2% (managed backups, no host access) | $0.9M recovery + downtime |
| Provider outage (availability) | — | 5% | $0.15M lost sales/day × 1 day |

**Annualized loss expectancy (ALE)** = sum over events of likelihood × impact:

- Pre-migration: $0.15 \times 2.4M + 0.08 \times 1.8M + 0.12 \times 0.9M = $360K + $144K + $108K = **$612K/year**.
- Post-migration: $0.03 \times 2.4M + 0.04 \times 1.8M + 0.02 \times 0.9M + 0.05 \times 0.15M = $72K + $72K + $18K + $7.5K = **$169.5K/year**, plus migration cost ~$80K one-time and ongoing service fees.

The risk treatment decision: the migration reduces expected annual loss by ~$442K. If the recurring service cost is below that, migration is a rational *mitigate* decision. Note the residual provider-outage risk — risk treatment never eliminates risk; it reshapes it. This is the FAIR-style factorization in miniature: loss event frequency × loss magnitude, summed over scenarios.

## 11. Security Architecture Patterns

Beyond principles, practitioners use recurring structural patterns:

- **Defense in depth** (already covered): overlapping independent controls.
- **Secure enclave / trusted execution environment**: hardware-isolated memory regions (Intel SGX, ARM TrustZone, AMD SEV) where code runs protected from the host OS — used for key protection, DRM, and confidential computing.
- **Air gap**: physical isolation of networks — strong but erodes through supply chain (Stuxnet crossed an air gap via USB), maintenance laptops, and human couriers.
- **Bastion host / jump server**: a hardened, monitored gateway as the sole entry point to a sensitive network — concentrates logging and authentication.
- **Demilitarized zone (DMZ)**: a buffer network between internet and internal systems where public-facing services live.
- **Policy enforcement point / policy decision point separation**: as in XACML and zero-trust architectures, the component that decides (PDP) is separated from the component that enforces (PEP), enabling centralized policy and distributed enforcement.
- **Kill chain disruption**: rather than blocking a single attack, defenders identify stages of intrusion (reconnaissance → weaponization → delivery → exploitation → installation → C2 → actions on objectives) and place controls that break the chain at multiple stages.

## 12. Security Economics and Incentive Problems

Security outcomes depend on incentives, not just technology. Several well-documented incentive problems shape the field:

- **Information asymmetry**: buyers cannot easily evaluate a product's security before purchase, so vendors underinvest — the "market for lemons" dynamic. Responses include security certifications (SOC 2, ISO 27001), bug bounty programs (which convert private vulnerability knowledge into public signals), and liability regimes.
- **Externalities**: an insecure IoT device harms not only its owner but the whole network (botnets like Mirai). Private cost < social cost → under-provisioning of security → regulatory intervention (e.g., IoT security labeling laws, Cyber Resilience Act).
- **Liability gaps**: when breached firms bear little cost relative to the harm they cause, underinvestment persists. Breach disclosure laws and SEC cyber disclosure rules (2023) attempt to internalize costs.
- **Tragedy of the commons in vulnerability disclosure**: researchers, vendors, and users have conflicting interests over when and how vulnerabilities are published — coordinated disclosure (e.g., 90-day norms) is a social convention, not a law.

Understanding these incentive structures explains why security technology alone does not produce security outcomes, and why governance, insurance, and regulation are part of the security stack.

## 13. Common Fallacies and Counterexamples

- **"Security through obscurity"**: hiding implementation details as the *primary* control. Counterexample: every major DRM scheme, closed-source voting machine, and proprietary cipher (e.g., A5/1) has fallen to public analysis. Obscurity can be a *layer*, never the foundation.
- **"We are too small to be targeted"**: automated scanners do not discriminate by size; small organizations are frequently hit precisely because they lack defenses — they are soft targets in ransomware campaigns.
- **"Compliance equals security"**: organizations can pass audits while remaining breachable; compliance certifies process conformance, not adversarial resilience (see treatise 16).
- **"The attacker is rational, so raise cost uniformly"**: attackers are heterogeneous; nation-states tolerate high cost, opportunists do not. Defense should be tuned to the threat actor, not averaged over all attackers.
- **"More security features = more security"**: each added control adds attack surface and failure modes; a complex configuration is often less secure than a simple one (economy of mechanism).

## 14. Exercises

1. **CIA mapping**: For each of the following incidents, identify which CIA properties were violated and which extensions apply: (a) ransomware encrypting a hospital's records; (b) an attacker modifying a bank transfer amount; (c) a whistleblower leaking internal memos; (d) a user denying they approved a transaction.
2. **Risk calculation**: Using the worked example in §10, recompute the post-migration ALE if the provider outage likelihood rises to 12% and lasts two days on average. Does the decision change?
3. **Principle identification**: A banking app allows any authenticated user to call `/admin/reset` but the button is hidden in the UI. Which Saltzer–Schroeder principles are violated? What is the correct fix?
4. **Threat actor analysis**: Contrast the likely TTPs, dwell time, and objectives of a ransomware affiliate versus a nation-state APT targeting the same organization. How does this change defense priorities?
5. **Formal reasoning**: Explain why IND-CPA security says nothing about integrity, and why a scheme can be IND-CPA secure yet malleable (hint: think about what the adversary is allowed to submit).

## 15. Further Reading

- Ross Anderson, *Security Engineering* (free online) — the most comprehensive free text; covers economics, psychology, and engineering.
- Bruce Schneier, *Secrets and Lies* and *Liars and Outliers* — threat modeling and trust/trustee analysis.
- NIST SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments* — the canonical risk methodology.
- NIST Cybersecurity Framework 2.0 — govern, identify, protect, detect, respond, recover.
- Saltzer & Schroeder, "The Protection of Information in Computer Systems" (1975) — the foundational principles paper.
- Werling et al., "SoK: All You Ever Wanted to Know About Security and Privacy Metrics" — survey of security measurement.

## 16. The Security Lifecycle: From Asset to Adversary

A complete security program operates as a continuous loop rather than a set of disconnected activities:

**Asset identification** → **threat modeling** → **control selection** → **implementation** → **verification** → **monitoring** → **incident response** → **lessons learned** → back to asset identification.

Each phase produces inputs for the next: threat models inform control selection; monitoring detects control failures; incidents reveal modeling gaps; lessons learned update the threat model.

**Asset identification** answers: what do we protect, and why? Assets include data (customer records, source code, credentials), systems (servers, applications, networks), and capabilities (reputation, operational continuity, legal compliance). Not all assets are equal — a public marketing website and a payment processing system have vastly different protection requirements.

**Control selection** maps threats to mitigations using frameworks: NIST 800-53 (comprehensive control catalog), CIS Controls (prioritized essentials), ISO 27001 Annex A (management system controls). The art is selecting the *minimum sufficient* controls — not the maximum available.

**Verification** asks: do the controls actually work? Penetration testing, red teaming, vulnerability scanning, configuration audits — each verifies different aspects. A control that exists but isn't tested is an assumption, not a control.

**Monitoring** provides continuous verification: SIEM correlation, anomaly detection, log analysis, threat intelligence feeds. The question shifts from "is the system secure?" (unanswerable) to "are we detecting attacks?" (measurable).

**Incident response** activates when monitoring detects compromise: contain, eradicate, recover, learn. The incident itself becomes a threat model input — what worked, what failed, what was missed.

## 17. Security Domains and Their Relationships

The cybersecurity field spans multiple domains, each with distinct concerns but shared foundations:

- **Application security**: web apps, APIs, mobile apps — OWASP Top 10, secure coding, SAST/DAST.
- **Network security**: firewalls, IDS/IPS, segmentation, TLS, VPNs — treatise 07.
- **Endpoint security**: EDR, antivirus, hardening, patching — treatise 06, 10.
- **Cloud security**: IAM, shared responsibility, misconfiguration, CSPM — treatise 09.
- **Identity security**: authentication, authorization, IAM, PAM — treatises 03–04.
- **Data security**: encryption, DLP, classification, privacy — treatises 08, 16.
- **Infrastructure security**: servers, storage, virtualization, container platforms — treatise 06.
- **Supply chain security**: dependencies, vendors, CI/CD, SBOM — treatise 15.
- **Physical security**: data centers, device theft, tailgating — often overlooked but critical.
- **Human security**: security awareness, phishing training, social engineering — the weakest link in most organizations.

These domains overlap — an application vulnerability exploited through network access compromised via phishing is one incident touching three domains. Security architects must reason across boundaries.

## 18. The Role of Standards and Regulations

Security doesn't happen in a vacuum — external frameworks shape practice:

**Voluntary frameworks**: NIST CSF, ISO 27001, CIS Controls — provide structure without mandate. Organizations adopt for best practices, customer assurance, or competitive advantage.

**Regulatory requirements**: GDPR (EU privacy), HIPAA (US healthcare), PCI-DSS (payment cards), SOX (financial reporting), CCPA/CPRA (California privacy), NIS2 (EU network security), SEC cyber disclosure rules. Each mandates specific controls and breach notification timelines.

**Industry standards**: PCI-DSS for payment processing, FedRAMP for US government cloud, Common Criteria for product certification, FIPS 140-3 for cryptographic modules.

**The compliance-security gap**: regulations set minimum floors, not ceilings. An organization can be fully compliant and still breachable — compliance certifies process conformance, not adversarial resilience. Conversely, organizations can exceed compliance requirements and still fail audits if documentation is poor.

**Certification landscape**: SOC 2 (service organizations), ISO 27001 (ISMS), PCI DSS (payments), HITRUST (healthcare), FedRAMP (government cloud). Each has different scope, cost, and market recognition.

## 19. Security Careers and Skill Development

The cybersecurity field offers diverse roles:

- **Security engineer**: builds and maintains security controls — firewalls, IAM, SIEM, EDR.
- **Security architect**: designs secure systems — threat modeling, security patterns, architecture review.
- **Penetration tester**: ethical hacker — finds vulnerabilities before attackers do (treatise 13).
- **Security analyst/SOC**: monitors, detects, responds to incidents (treatise 16).
- **GRC (Governance, Risk, Compliance)**: policy, audit, compliance management.
- **Security researcher**: discovers new vulnerabilities, develops exploits, publishes research.
- **DFIR (Digital Forensics and Incident Response)**: investigates breaches, recovers evidence (treatise 14).
- **Security product manager**: builds security tools and services.

**Skill development path**: foundational knowledge (networks, OS, programming) → security fundamentals (this corpus) → specialization (cloud, appsec, DFIR, GRC) → hands-on practice (CTF, labs, bug bounty) → professional experience.

**Certifications**: CompTIA Security+, CISSP, CEH, OSCP, cloud security certs (AWS/Azure/GCP Security), CISSP for management. Certifications validate knowledge but don't replace experience — hands-on skills matter more in practice.

## 20. The Future of Cybersecurity

Emerging trends shaping the field:

- **AI/ML in security**: anomaly detection, threat hunting, malware analysis — but also AI-powered attacks (deepfakes, automated phishing, adversarial ML).
- **Quantum computing**: threatens RSA/ECC encryption — post-quantum cryptography (NIST standardized algorithms in 2024) migration is underway.
- **Zero trust everywhere**: perimeter dissolution — identity becomes the primary security boundary.
- **Cloud-native security**: containers, Kubernetes, serverless — new attack surfaces requiring new skills.
- **Supply chain security**: SolarWinds, Log4j — dependency risks driving SBOM requirements and software attestation.
- **Security automation**: SOAR platforms, automated response — reducing MTTR from hours to seconds.
- **Privacy engineering**: GDPR, CCPA — privacy by design, data minimization, differential privacy.

The fundamentals in this corpus — CIA triad, threat modeling, defense in depth, risk management — remain constant even as technologies evolve. The tools change; the principles endure.
