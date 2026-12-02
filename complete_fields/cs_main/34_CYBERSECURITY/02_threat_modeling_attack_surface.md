---
id: cs-002
title: "Threat Modeling and Attack Surface Analysis"
domain: cybersecurity
subdomain: threat_modeling
abstract: "Systematic approaches to identifying and prioritizing threats: STRIDE methodology, attack trees, MITRE ATT&CK framework, attack surface mapping, data flow diagrams, and the process of integrating threat modeling into the secure development lifecycle."
keywords: [threat modeling, STRIDE, attack trees, MITRE ATT&CK, attack surface, data flow diagram, DREAD]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Shostack — Threat Modeling: Designing for Security", "Microsoft STRIDE documentation", "MITRE ATT&CK framework", "Sindre & Opdahl 2000 STRIDE paper"]
evidence_class: widely_accepted_practice
related: [cs-001, cs-005, cs-008]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/02_threat_modeling_attack_surface.md
document_type: document
last_reviewed: 2026-11-25
---

# Threat Modeling and Attack Surface Analysis

Threat modeling is the disciplined process of identifying what can go wrong before it does. It's not a one-time activity but a continuous practice integrated into design and development.

## 1. The Threat Modeling Process

Standard workflow (Shostack's model):

1. **Define scope**: what system/component are we analyzing?
2. **Model the system**: data flow diagrams (DFDs) showing processes, data stores, external entities, and trust boundaries.
3. **Identify threats**: apply structured methodology (STRIDE) to each element.
4. **Prioritize**: rank threats by likelihood and impact (DREAD or risk matrix).
5. **Mitigate**: design controls for high-priority threats.
6. **Validate**: verify mitigations actually address the threats.

## 2. STRIDE Methodology

Microsoft's mnemonic applied per DFD element:

- **S**poofing: impersonating another user/system — authentication failures.
- **T**ampering: unauthorized data modification — integrity failures.
- **R**epudiation: denying actions — missing audit logging.
- **I**nformation disclosure: exposing data — confidentiality failures.
- **D**enial of service: degrading availability.
- **E**levation of privilege: gaining unauthorized rights — authorization failures.

Each threat type maps to violated CIA properties: Spoofing→Authenticity, Tampering→Integrity, Repudiation→Non-repudiation, Info disclosure→Confidentiality, DoS→Availability, EoP→Authorization.

## 3. Attack Trees

Hierarchical decomposition of attack goals:

- Root node: attacker's ultimate objective.
- Child nodes: sub-goals required (AND = all needed, OR = any suffices).
- Leaves: concrete attack techniques.

Example: "Steal customer data" → AND("Gain network access", "Find database", "Extract data") → each expands to specific techniques. Attack trees reveal single points of failure — if one AND branch is very hard, the whole attack is hard.

## 4. MITRE ATT&CK

A knowledge base of real-world adversary tactics, techniques, and procedures (TTPs):

- **Tactics**: adversary goals (initial access, execution, persistence, privilege escalation, defense evasion, credential access, discovery, lateral movement, collection, exfiltration, impact).
- **Techniques**: specific methods (spearphishing, pass-the-hash, living-off-the-land).
- **Procedures**: documented real-world examples.

ATT&CK provides a shared vocabulary for threat intelligence, detection engineering, and gap analysis. Unlike STRIDE (design-time), ATT&CK is empirical — based on observed attacks.

## 5. Attack Surface Analysis

The attack surface is everything an attacker can interact with:

- **External**: public APIs, web apps, network services, exposed ports.
- **Internal**: authenticated APIs, inter-service communication, admin interfaces.
- **Supply chain**: third-party dependencies, vendor access, CI/CD pipelines.
- **Human**: social engineering vectors, phishing.

Mapping the attack surface: enumerate all entry points, data flows, and trust boundaries. Every exposed service is potential attack surface — minimize by default (don't expose what isn't needed).

## 6. Data Flow Diagrams

Visual models showing:
- **Processes**: active components transforming data.
- **Data stores**: databases, files, message queues.
- **External entities**: users, third-party systems.
- **Data flows**: information movement between elements.
- **Trust boundaries**: where control/trust level changes (internet→DMZ→internal).

DFDs make implicit trust assumptions explicit — critical for finding where threats live.

## 7. Practical Considerations

- **Threat modeling ≠ security audit**: proactive design-time vs. reactive assessment.
- **Tooling**: Microsoft Threat Modeling Tool, OWASP Threat Dragon, IriusRisk — automate DFD generation and threat enumeration.
- **Scale**: large systems need component-level modeling, not monolithic analysis.
- **Evolution**: threats change — new technologies, attack techniques; threat models must be revisited.
- **False positives**: not every theoretical threat is worth mitigating — risk-based prioritization is essential.

## 8. Integration with SDLC

Threat modeling belongs in:
- **Requirements**: security requirements from threat analysis.
- **Design**: architecture review with threat model.
- **Development**: secure coding guided by identified threats.
- **Testing**: security test cases derived from threat model.
- **Deployment**: verify mitigations in production.
- **Operations**: threat model informs detection rules and incident response.

## 9. Summary

Threat modeling systematizes security thinking: DFDs model the system, STRIDE enumerates threat types, attack trees decompose objectives, ATT&CK catalogs real techniques, and risk prioritization focuses mitigation effort. Integrated into the SDLC, it shifts security left — finding flaws at design time when they're cheapest to fix.

## 10. A Complete STRIDE Worked Example

Consider a minimal file-sharing web application with these DFD elements:

- **External entity**: User (browser).
- **Process**: Web frontend (server-rendered app).
- **Process**: File service (stores/retrieves files).
- **Data store**: File repository (S3 bucket or filesystem).
- **Data flows**: User→Frontend (HTTPS), Frontend→FileService (internal RPC), FileService→Repository (read/write), Frontend→User (HTML).

Applying STRIDE to each element:

**User (external entity)** — Spoofing: attacker impersonates a legitimate user (credential theft, session hijack). Repudiation: user denies uploading a malicious file (no audit trail binding actions to identity).

**Web frontend (process)** — Tampering: attacker modifies requests in transit (if not TLS). Information disclosure: error pages leak stack traces or internal paths. Elevation of privilege: user reaches admin endpoints via IDOR (see treatise 08).

**File service (process)** — Tampering: attacker injects path-traversal payloads (`../../etc/passwd`) to read arbitrary files. DoS: attacker requests huge files repeatedly, exhausting bandwidth. EoP: service runs as root unnecessarily — a file-write bug becomes full compromise.

**File repository (data store)** — Information disclosure: bucket misconfigured public (see treatise 09/16 for cloud misconfigurations). Tampering: attacker overwrites files if write path lacks integrity checks.

**Trust boundaries**: the internet→frontend boundary is the primary one; frontend→file-service is a second boundary (compromise of frontend should not automatically grant repository-wide access). The model makes this explicit: file-service should enforce per-user authorization independently of the frontend.

**Prioritization**: the highest-risk finding is typically the path-traversal/tampering path through the file service, because it combines high likelihood (common bug class) with high impact (arbitrary file read). The fix — canonicalize paths, enforce a root directory jail, validate against an allowlist — is cheap at design time and expensive post-deployment.

## 11. Attack Trees in Depth

Attack trees ( Schneier, 1999) formalize adversary goals as Boolean formulas. Building one rigorously:

**Step 1 — Define the root goal precisely.** "Compromise the corporate network" is too vague; "exfiltrate the customer database" is actionable.

**Step 2 — Decompose into sub-goals with AND/OR.** For "exfiltrate customer DB":

```
Exfiltrate customer DB
├── AND: gain foothold on internal network
│   ├── OR: phish credentials → VPN access
│   ├── OR: exploit exposed service (unpatched Exchange)
│   └── OR: compromised vendor laptop (supply chain)
├── AND: locate and reach the database
│   ├── network scanning → find DB subnet
│   └── OR: stolen DB credentials / pass-the-hash
└── AND: extract data without detection
    ├── OR: bulk query during business hours (blend in)
    ├── OR: compress+encrypt → DNS tunneling exfil
    └── AND: disable/blind audit logging
```

**Step 3 — Annotate leaves with cost, skill, and detection probability.** This enables *attack cost analysis*: the cheapest path to the root is the adversary's likely path; the defender should raise the cost of that path specifically.

**Step 4 — Identify single points of failure.** If every branch requires a working VPN credential, strengthening VPN authentication (phishing-resistant MFA) collapses many attack paths at once. Conversely, if the tree shows one cheap leaf enabling everything (e.g., an internet-facing admin panel), that leaf is the priority remediation.

Attack trees complement STRIDE: STRIDE finds threat types per component; attack trees reason about composite attack paths and cost.

## 12. DREAD and Risk Prioritization

DREAD (Damage, Reproducibility, Exploitability, Affected users, Discoverability) was Microsoft's early prioritization scheme. It has fallen out of favor because:

- **Discoverability** rewards obscurity — a threat that's hard to find gets deprioritized even if catastrophic.
- **Reproducibility** conflates exploit reliability with impact.
- Scores are ordinal but treated as cardinal — summing 1–10 scales produces false precision.

Modern practice uses simpler ordinal matrices: likelihood (rare/unlikely/possible/likely/almost certain) × impact (negligible/minor/moderate/major/severe), or CVSS-style scoring for vulnerabilities. The qualitative matrix is honest about uncertainty; DREAD's pseudo-precision is not.

A more defensible prioritization heuristic for threat-model outputs:

1. **Blast radius**: how many assets/users affected if realized?
2. **Attacker cost**: how much skill/time/money to execute?
3. **Detectability**: would existing controls notice it in progress?
4. **Recoverability**: how fast can you restore after it happens?

Threats scoring high on blast radius and low on attacker cost/detectability get mitigated first.

## 13. Attack Surface Metrics and Measurement

Attack surface can be quantified to track improvement:

- **Exposed services count**: number of internet-facing ports/endpoints — each is a potential entry point. Measured via external scans (Shodan, Censys show what attackers see).
- **Entry point enumeration**: every form, API endpoint, file upload, import feature, webhook receiver.
- **Privilege boundaries crossed per request**: how many trust zones a typical request traverses — fewer is better.
- **Time-to-patch on exposed vulnerabilities**: mean time from CVE disclosure to remediation for internet-facing assets.
- **Authentication surface**: number of distinct login mechanisms, password reset flows, account recovery paths — each is an attack path.

**Worked example — attack surface reduction**: A company exposes 340 internet-facing services across its perimeter. Analysis shows 180 are legacy applications only used by 12 internal employees who could reach them via VPN instead. Migrating those 180 behind VPN removes 53% of the attack surface — a larger security gain than most control upgrades. This is the "shrink the surface" principle: attack surface reduction is often cheaper and more effective than adding detection.

## 14. Threat Modeling Methods Beyond STRIDE

- **PASTA** (Process for Attack Simulation and Threat Analysis): risk-centric, seven stages from business objectives to attack simulation — good for compliance-driven contexts.
- **LINDDUN**: privacy-focused threat modeling — maps to privacy threats (linkability, identifiability, non-repudiation, detectability, disclosure, unawareness, non-compliance) rather than security threats.
- **PLOT4ai**: for AI/ML systems — covers threats to models (data poisoning, model theft, adversarial examples) that STRIDE doesn't naturally express.
- **Attack trees / kill chains / diamond model**: Diamond Model (adversary-capability-infrastructure-victim) structures intrusion analysis.

Choosing a method: STRIDE for software design, PASTA for risk assessment, LINDDUN for privacy, ATT&CK for detection coverage and threat intelligence.

## 15. Common Threat Modeling Mistakes

- **Modeling the happy path only**: DFDs that show intended flows miss abuse cases — include error paths, admin functions, batch jobs, integrations.
- **Trusting the network**: drawing a box around "internal network" as trusted — zero-trust thinking says every hop is a boundary.
- **One-time exercise**: threat model written once and never updated — new features, new integrations, new threat intel require revisiting.
- **Ignoring the human element**: STRIDE covers technical threats but not social engineering — phishing, pretexting, physical access need separate analysis.
- **Mitigation without validation**: assuming a control works without testing — threat model items need verification that mitigations actually address the threat.
- **Analysis paralysis**: modeling everything at maximum depth — scope to high-risk components; a good-enough model updated regularly beats a perfect model never finished.

## 16. Exercises

1. **STRIDE application**: For a password-reset flow (user requests reset → email with token → user submits new password), enumerate STRIDE threats for each DFD element. Which are most critical?
2. **Attack tree construction**: Build an attack tree for "deface the company website." Identify the cheapest path and the single point of failure whose hardening would most reduce overall risk.
3. **Attack surface audit**: Inventory your current project's exposed surface: open ports, public APIs, third-party integrations, admin interfaces, CI/CD access. Rank by attack surface contribution.
4. **Prioritization exercise**: Given three threats — (a) SQLi on internal admin tool, (b) XSS on public marketing site, (c) unpatched VPN concentrator — rank by risk using the §12 heuristics and justify.
5. **DFD critique**: Find a public architecture diagram (e.g., a cloud reference architecture) and identify where trust boundaries should be drawn that the diagram doesn't show.

## 17. Further Reading

- Adam Shostack, *Threat Modeling: Designing for Security* (Wiley) — the definitive practical text.
- Michael Howard & David LeBlanc, *Writing Secure Code* — STRIDE origins in Microsoft SDL.
- MITRE ATT&CK knowledge base — tactics, techniques, procedures, real-world examples.
- OWASP Threat Modeling Cheat Sheet and Threat Dragon tool.
- Schneier, "Attack Trees" (Dr. Dobb's Journal, 1999) — the original attack tree paper.
- NIST SP 800-154, *Data-Centric System Threat Modeling* — data-focused methodology.

## 18. Threat Modeling Tool Comparison

| Tool | Methodology | Strengths | Weaknesses | Best for |
|---|---|---|---|---|
| **Microsoft Threat Modeling Tool** | STRIDE, DFD-based | Free, Windows-only, integrates with SDL | Desktop app, dated UI, limited collaboration | Microsoft-centric teams |
| **OWASP Threat Dragon** | STRIDE, attack trees | Open-source, web-based, collaborative | Less feature-rich, manual DFD creation | Distributed teams, open-source |
| **IriusRisk** | Multiple (STRIDE, LINDDUN, PASTA) | Commercial, templates, compliance mapping | Cost, learning curve | Enterprise, regulated industries |
| **ThreatModeler** | Auto-generated from architecture | Enterprise scale, integrations | Expensive, complex | Large organizations |
| **OWASP pytm** | Automated from code | Python-based, generates from application code | Limited to Python/web apps | DevSecOps pipelines |

**Manual vs. automated**: tools accelerate DFD creation and threat enumeration but can't replace analyst judgment. The tool generates candidate threats; the analyst prioritizes, mitigates, and validates. Automated threat modeling from code (pytm, SD Elements) is emerging but still requires human review.

## 19. Threat Intelligence Integration

Threat modeling isn't static — it should incorporate threat intelligence:

**ATT&CK mapping**: map identified threats to ATT&CK techniques — "our SQL injection finding maps to T1190 (Exploit Public-Facing Application)." This connects design-time threats to observed adversary behavior.

**Threat-informed defense**: if threat intel shows your industry targeted by ransomware groups using specific TTPs, prioritize mitigations for those techniques.

**Vulnerability intel**: CVE feeds, exploit databases (Exploit-DB, Metasploit), CISA KEV — inform which threats are actively exploited vs. theoretical.

**Industry ISACs**: Information Sharing and Analysis Centers (FS-ISAC for financial, H-ISAC for healthcare) — sector-specific threat intelligence sharing.

## 20. Threat Modeling for Emerging Technologies

**IoT/OT systems**: different constraints — legacy protocols, safety-critical, long lifecycles, physical consequences. Threat modeling must consider physical safety, not just data security. Purdue Model segmentation, IEC 62443 standard.

**AI/ML systems**: new threat categories — data poisoning (corrupt training data), model extraction (steal model via queries), adversarial examples (crafted inputs to mislead), model inversion (recover training data). LINDDUN and PLOT4ai address these.

**Cloud-native**: threats shift from network perimeter to API calls, IAM misconfigurations, container escapes, serverless function abuse. Threat model the cloud control plane, not just workloads.

**Blockchain/smart contracts**: reentrancy, integer overflow, access control bugs — formal verification increasingly used. Threat modeling focuses on economic incentives and consensus assumptions.

## 21. Attack Surface Reduction Strategies

Systematic attack surface reduction:

1. **Inventory everything**: Shodan/Censys scans show what attackers see — every open port, service, certificate.
2. **Eliminate unnecessary exposure**: close unused ports, remove default services, disable unused features.
3. **Move internal-only services behind VPN/ZTNA**: don't expose what only employees need.
4. **Minimize public APIs**: version, document, rate-limit, authenticate — or eliminate entirely.
5. **Reduce dependency surface**: fewer third-party libraries = fewer CVEs (SCA scanning helps quantify).
6. **Consolidate entry points**: fewer login mechanisms, fewer admin interfaces = fewer attack paths.
7. **Network segmentation**: isolate critical systems — even if compromised, blast radius limited.

**Metrics**: exposed service count, internet-facing endpoint count, mean time to patch exposed vulnerabilities, % of services requiring authentication.

## 22. Exercises (Continued)

6. **Tool evaluation**: Install OWASP Threat Dragon and model a simple web app. Compare the experience to manual STRIDE analysis — what did the tool automate? What did you still need to do manually?
7. **ATT&CK mapping**: Take three threats from your threat model and map each to ATT&CK techniques. Are there ATT&CK techniques your system is vulnerable to that you didn't consider?
8. **Emerging tech threat model**: Threat model a smart thermostat or industrial sensor. What threats exist that don't apply to a web app? How does physical safety change priorities?
9. **Surface reduction ROI**: Your org has 200 internet-facing services. Analysis shows 80 are only used internally. Estimate the risk reduction from moving them behind VPN — consider both security gain and operational cost.
10. **Threat intel integration**: Subscribe to a sector ISAC or CISA alerts. How would you integrate threat intel into your threat modeling process? What specific intel would change your priorities?

## 23. Threat Modeling Metrics and Continuous Improvement

Threat modeling effectiveness can be measured:

- **Coverage**: % of system components/components with threat models — target: 100% of internet-facing, 80% of internal.
- **Threats identified**: count of threats per component — trending up initially (better analysis), then stabilizing.
- **Mitigation rate**: % of high-risk threats with implemented mitigations — target: >90%.
- **Escape rate**: vulnerabilities found in production that threat modeling should have caught — target: decreasing.
- **Time to model**: how long threat modeling takes per feature — should decrease with tooling and experience.
- **False positive rate**: % of identified threats deemed not worth mitigating — target: <30%.

**Continuous improvement**: after incidents, revisit threat models — what was missed? After new features, incremental modeling. After threat intel updates, reassess priorities. Threat modeling is a living document, not a one-time deliverable.

## 24. Threat Modeling in Agile/Scrum

Integrating threat modeling into agile development:

**Sprint planning**: identify features with security implications — authentication changes, new data flows, third-party integrations trigger threat modeling.

**Definition of Done**: security requirements included — "threat model completed for new API endpoints," "security test cases written," "SAST scan clean."

**Incremental modeling**: don't re-model entire system — model deltas (new components, changed data flows, new trust boundaries).

**Security champions**: embed threat modeling expertise in teams — champions facilitate sessions, not gatekeepers.

**Timeboxing**: threat modeling sessions should be focused — 2-hour workshops for feature-level analysis, not week-long exercises.

**Tooling**: OWASP Threat Dragon for collaborative modeling, pytm for automated generation from code, IriusRisk for enterprise scale.

## 25. Common Threat Modeling Frameworks Summary

| Framework | Focus | Methodology | Output |
|---|---|---|---|
| **STRIDE** | Software threats | Per-element analysis | Threat list per component |
| **PASTA** | Risk assessment | 7-stage process | Risk-ranked threats |
| **LINDDUN** | Privacy threats | Privacy-specific categories | Privacy threat list |
| **Attack trees** | Attack paths | Goal decomposition | Attack cost analysis |
| **ATT&CK** | Adversary behavior | TTP catalog | Detection coverage map |
| **Diamond Model** | Intrusion analysis | Adversary-capability-infrastructure-victim | Campaign analysis |
| **Kill chain** | Attack lifecycle | 7-stage intrusion model | Defense-in-depth mapping |

Choose based on context: STRIDE for design, PASTA for risk, LINDDUN for privacy, ATT&CK for detection, attack trees for cost analysis.
