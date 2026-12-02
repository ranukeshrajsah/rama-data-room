---
id: cs-010
title: "Endpoint and Mobile Security"
domain: cybersecurity
subdomain: endpoint_security
abstract: "Endpoint and mobile device security: EDR/XDR platforms, endpoint hardening, mobile threat models, MDM/EMM solutions, app sandboxing, BYOD risks, and the unique security challenges of smartphones, tablets, and IoT devices."
keywords: [EDR, XDR, endpoint security, MDM, mobile security, BYOD, app sandboxing, device hardening]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["MITRE ATT&CK for Endpoint", "NIST SP 800-124 mobile device security", "Apple iOS Security Guide", "Android Security documentation", "CIS Benchmarks"]
evidence_class: widely_accepted_practice
related: [cs-006, cs-007, cs-016]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/10_endpoint_mobile_security.md
document_type: document
last_reviewed: 2026-11-25
---

# Endpoint and Mobile Security

Endpoints — laptops, desktops, mobile devices — are where users interact with systems and where most breaches begin. Endpoint security has evolved from antivirus to EDR/XDR platforms.

## 1. Endpoint Detection and Response (EDR)

The modern endpoint security platform:

- **Telemetry collection**: process execution, file changes, network connections, registry modifications, user behavior — continuous monitoring.
- **Behavioral detection**: ML/anomaly detection — identify suspicious patterns (living-off-the-land, credential dumping, lateral movement).
- **Response capabilities**: isolate host, kill process, quarantine file, collect forensic artifacts — automated or analyst-driven.
- **MITRE ATT&CK mapping**: detections mapped to adversary techniques — coverage analysis.
- **Leading platforms**: CrowdStrike Falcon, Microsoft Defender for Endpoint, SentinelOne, Palo Alto Cortex XDR.

**XDR** (Extended Detection and Response): EDR + network + email + cloud telemetry correlated — broader visibility, more context.

## 2. Endpoint Hardening

- **OS hardening**: CIS benchmarks (treatise 06) — minimal attack surface.
- **Application whitelisting**: AppLocker (Windows), Santa (macOS) — only approved executables run.
- **Disk encryption**: BitLocker, FileVault, LUKS — protect data at rest on lost devices.
- **Secure boot**: UEFI Secure Boot, Apple Secure Enclave — verified boot chain.
- **Patch management**: OS and application updates — endpoint agents automate.
- **Browser security**: extensions control, site isolation, Safe Browsing — browsers are attack vectors.

## 3. Mobile Security (iOS/Android)

### 3.1 Platform security models

- **iOS**: sandboxed apps, code signing, Secure Enclave for keys, App Store review — strong security model.
- **Android**: Linux kernel + app sandboxing, Play Protect scanning, verified boot — more open, more fragmentation.

### 3.2 Mobile-specific threats

- **Malicious apps**: sideloading (Android), fake apps, permission abuse — MDM restricts sideloading.
- **Network attacks**: rogue Wi-Fi, MITM — VPN, certificate pinning.
- **Physical access**: lost/stolen devices — encryption, remote wipe, strong passcodes.
- **OS fragmentation**: old Android versions unpatched — enforce minimum OS versions.
- **Jailbreak/root**: bypasses platform security — detect and restrict compliance.

### 3.3 Mobile Device Management (MDM/EMM)

- **Profile management**: enforce passcode policies, disable camera, restrict apps.
- **App management**: push/remove apps, wrap for secure access.
- **Containerization**: separate work/personal data — Android Work Profile, Apple User Enrollment.
- **Conditional access**: device compliance gates access — managed devices only.
- **Geofencing/fencing**: restrict access by location.

## 4. BYOD (Bring Your Own Device)

Personal devices on corporate networks — risks:

- **Data leakage**: corporate data on personal devices — containerization, DLP.
- **Compliance**: personal device may not meet security standards — conditional access.
- **Privacy**: employer monitoring personal devices — legal/ethical issues.
- **Solutions**: container apps (managed work profile), VDI (virtual desktop — data stays in datacenter), CYOD (corporate-owned personally enabled — preferred).

## 5. IoT and OT Security

Internet of Things devices — constrained resources, long lifecycles:

- **Default credentials**: Mirai botnet exploited default passwords — change on deployment.
- **No patching**: devices never updated — network segmentation critical.
- **Protocol security**: MQTT/CoAP often unencrypted — VPN/tunneling.
- **OT (Operational Technology)**: industrial control systems — safety-critical, legacy protocols, air-gap assumptions breaking down.

## 6. Data Loss Prevention (DLP)

Prevent sensitive data exfiltration:

- **Endpoint DLP**: monitor file transfers, USB, clipboard, print — block or alert.
- **Network DLP**: inspect traffic for sensitive patterns (credit cards, SSNs).
- **Cloud DLP**: SaaS data protection — Microsoft Purview, Symantec.

## 7. Summary

Endpoint security evolved from antivirus to EDR/XDR platforms with behavioral detection and automated response. Mobile devices add platform-specific threats — managed through MDM/EMM with containerization for BYOD. IoT/OT devices require network segmentation and compensating controls due to unpatchable firmware. Endpoint hardening remains essential — every device is a potential entry point.

## 8. EDR Telemetry and Detection Engineering

What an EDR actually collects determines what it can detect. The core telemetry classes are: process events (creation, termination, command lines, parent-child relationships), file events (create, modify, delete, rename), registry events on Windows (key and value writes under autorun and configuration paths), network events (connections, DNS resolutions, TLS SNI where visible), and in-memory events on some platforms (module loads, injected threads). Each class maps to ATT&CK tactics: process creation covers execution, file and registry writes cover persistence, network telemetry covers command-and-control.

Detection engineering for endpoints follows the same detect-respond-measure loop as SIEM detection, but at higher fidelity because the sensor sees kernel-level events. A canonical example is detecting credential dumping: the technique (T1003) involves reading LSASS memory or the SAM database. Static signatures miss renamed tools, but behavioral rules catch the *pattern* — a non-system process opening a handle to `lsass.exe` with `PROCESS_VM_READ` access. Modern EDRs ship these as behavioral models; custom detections are written against the telemetry schema (e.g., Sysmon event IDs on Windows: Event ID 10 is ProcessAccess, Event ID 1 is process creation with command line). Sysmon is worth singling out: a free Microsoft tool that logs precisely the events analysts need, making it the standard telemetry source for detection engineering on Windows endpoints even when a commercial EDR is absent.

Response automation is where EDR pays for itself operationally. Common automated responses: isolate the host from the network (keeping management plane access for the agent), kill a malicious process tree, quarantine a file by hash, and trigger a forensic triage collection. The isolation action is the highest-value one during active intrusion — it stops lateral movement instantly while preserving the host for investigation. A subtlety worth teaching: isolation should preserve connectivity to the EDR cloud so the agent keeps reporting; naive implementations that cut all network access blind the SOC at the worst moment.

EDR limitations deserve honest treatment. Living-off-the-land techniques using signed, legitimate binaries (PowerShell, WMI, certutil) generate telemetry that looks benign unless correlated across events — a single `powershell.exe` spawn is normal; `powershell.exe` spawned by `winword.exe` spawning `rundll32.exe` with an encoded command is not. Memory-only malware leaves minimal disk artifacts. And encrypted traffic limits network visibility — EDR compensates with endpoint-side inspection (TLS decryption at the agent is rare and privacy-sensitive), process lineage analysis, and behavioral ML. The durable lesson: EDR raises attacker cost but does not replace patching, least privilege, and user training.

## 9. Endpoint Hardening: A Worked Checklist

Hardening is most concrete when expressed as verifiable settings. For a Windows endpoint, a defensible baseline includes: BitLocker with TPM+PIN, Secure Boot enabled and verified in firmware (not just OS setting), UAC at default prompt level, LAPS-managed local administrator passwords (unique per device, auto-rotated), attack surface reduction rules enabled (blocking Office child processes, script-based execution from Office, credential theft from LSASS), PowerShell Constrained Language Mode or at least Script Block Logging to a protected channel, Windows Defender Application Control or AppLocker policy in enforce mode for high-risk roles, and automatic patching with a defined deferral window. macOS equivalents: FileVault, System Integrity Protection (do not disable), Gatekeeper, MDM-enforced configuration profiles, and restricted sudo.

For Linux endpoints the baseline shifts: full-disk encryption via LUKS, SSH key-only authentication with `PasswordAuthentication no`, sudo restricted to specific commands via sudoers, unattended-upgrades or equivalent patching, auditd rules on sensitive paths, and no direct root login. The common thread across platforms is that hardening is configuration-as-code: baselines should be expressed as policies (Intune, Jamf, Ansible, CIS-CAT) applied automatically, not as manual checklists performed once. A hardened laptop that drifts back to defaults after a user "fixes" a problem is not hardened — it is hardened at one point in time.

Browser hardening deserves its own mention because browsers are the largest attack surface on most endpoints: disable unnecessary extensions via policy, enforce HTTPS-First or HTTPS-Only mode, enable site isolation, deploy DNS-layer filtering (secure DNS or a filtering resolver) to block known-malicious domains before page load, and segregate browsing profiles for high-risk roles. Password managers with phishing-resistant MFA (FIDO2/passkeys) close the credential-theft loop that makes endpoint compromise so damaging.

## 10. Mobile Threat Model Formalization

Mobile security is easier to reason about with an explicit threat model. Assets: device integrity (OS and firmware uncompromised), data confidentiality (corporate and personal data on device), authentication (device unlock and app-level auth), and availability (device remains usable). Adversaries: physical access attackers (lost/stolen device, forensic extraction), network attackers (rogue Wi-Fi, ISP-level interception), malicious apps (store or sideloaded), and platform-level attackers (jailbreak exploits, baseband vulnerabilities).

Platform mitigations map to these threats directly. iOS's app sandboxing plus code-signing requirement means only Apple-reviewed, entitlements-declared code runs; the Secure Enclave keeps biometric templates and key operations in hardware where software cannot read them; data protection classes tie file encryption keys to the device passcode. Android's model is similar in intent — app sandboxing via Linux UIDs, verified boot detecting firmware tampering, Play Protect scanning — but fragmentation means the *version* of Android determines which mitigations exist: a device stuck on an unpatched version lacks the most recent sandbox escapes and TLS fixes. This is why MDM policies that enforce minimum OS versions and block devices below a security patch level are not bureaucratic — they are the only mechanism that forces the upgrade treadmill to keep moving.

The mobile network threat deserves precision: TLS protects content but metadata (destinations, timing, SNI) leaks; certificate pinning in apps prevents rogue-CA MITM but breaks on legitimate cert rotation; and on hostile networks, VPN with certificate-based authentication protects both. Physical threats drive the device-passcode and remote-wipe requirements — a 6-digit PIN with escalating delays and biometric fallback balances usability against forensic resistance; full-device encryption ensures a powered-off device yields nothing without the passcode-derived key.

## 11. MDM/EMM Policy Design Patterns

Effective mobile management separates three policy layers. **Device compliance policies** define the minimum security posture for corporate access: passcode required with minimum length/complexity, encryption enabled, OS version within N months of current, jailbreak/root detection enforced, screen lock timeout. **Configuration profiles** push settings: Wi-Fi certificates, VPN endpoints, restrictions (disable camera in certain apps, block untrusted USB accessories, prevent backup of corporate data). **App management** controls the app lifecycle: required apps auto-installed, app allow-lists for managed devices, per-app VPN or app wrapping for legacy apps that cannot be sandboxed.

A practical pattern for BYOD is the work-profile model: corporate apps and data live in a managed container with separate encryption keys, separate backup policy, and remote wipe scoped to the work profile only — wiping the container without touching personal data. This resolves the privacy tension: the employer's wipe capability is technically bounded to corporate data. The alternative — full-device management of personal devices — creates legal exposure under employee monitoring laws and GDPR works-council requirements in Europe, so most organizations prefer containerization or CYOD.

Conditional access then enforces the policies at authentication time: a device reporting non-compliant (jailbroken, unpatched, no passcode) receives limited or no access regardless of valid credentials. This closes the loop — policies without enforcement are suggestions.

## 12. IoT and OT Segmentation Patterns

IoT devices fail the patching assumption that underpins endpoint security, so architecture must assume compromise. The standard pattern is a three-zone design: an untrusted IoT zone on its own VLAN with no route to the corporate LAN, a management zone reachable only from a bastion/jump host for administration, and the corporate zone isolated from both. Network access control can quarantine newly attached devices until they pass a posture check. For protocols, prefer TLS-wrapped MQTT (port 8883) and vendor gateways that terminate insecure protocols at the edge rather than exposing devices directly. Device inventory is the foundational control — you cannot segment what you cannot enumerate, and most organizations discover their IoT sprawl only after a breach or an audit. For OT specifically, the Purdue model segmentation levels and the principle that safety systems must remain functional even when the corporate network is compromised are the governing ideas: safety instrumented systems should have no dependency on enterprise IT, and remote access to OT should be brokered, recorded, and time-limited.

## 13. Exercises

1. **EDR detection design.** Write a Sigma or Sysmon-based detection for a specific technique (e.g., T1059.001 PowerShell, T1003.001 LSASS access). Specify the telemetry source, the condition, and one false-positive scenario.
2. **Hardening baseline.** Produce a hardening checklist for a fleet of developer laptops you manage: choose ten settings, state the rationale for each, and identify which can be enforced by policy versus which require user education.
3. **Mobile policy review.** Given an MDM console, design compliance rules that would block access from: a jailbroken iPhone, an Android device 18 months behind on patches, a device with no passcode, and a corporate device with a non-compliant app sideloaded.
4. **IoT segmentation.** Draw a network diagram for a building with 200 IoT sensors, corporate Wi-Fi, and an OT-controlled HVAC system. Place zones, firewalls, and the single management path; justify each boundary.

## 14. Further Reading

- MITRE ATT&CK for Enterprise — technique-level taxonomy underpinning EDR detection coverage.
- NIST SP 800-124 Rev. 2 (Guidelines for Managing the Security of Mobile Devices) — the authoritative mobile-device management guidance.
- Apple Platform Security guide and Android Security documentation — vendor-maintained platform security references.
- SANS posters on endpoint forensics and Sysmon configuration — practical detection engineering references.
- CIS Benchmarks for Windows, macOS, Linux, and mobile platforms — hardening baselines.

## 17. Emerging Endpoint Challenges

Two trends are reshaping endpoint security faster than the defensive stack can adapt. First, the endpoint is dissolving: modern work happens in browsers, SaaS apps, and ephemeral cloud workstations, so "the endpoint" increasingly means a browser session plus a set of API tokens rather than a managed laptop. Browser isolation and secure web gateways are the architectural response — rendering untrusted content remotely so that a compromised web page never touches the endpoint — but adoption is still partial. Second, AI-assisted attacks compress the exploitation timeline: generative tools produce convincing phishing content, polymorphic malware variants, and working exploit code at machine speed. The defensive counter is automation on both sides — EDR and SOAR pipelines that respond to detections without waiting for analyst triage, plus detection content updated continuously rather than quarterly. The durable principle remains unchanged from the antivirus era: the endpoint is where identity meets data, and every control that raises attacker cost there — hardening, EDR, DLP, patching — compounds multiplicatively rather than additively.

## 15. Endpoint Data Protection and DLP Deep Dive

Endpoint DLP sits at the last point where data can be intercepted before it leaves the device, which makes it both powerful and frustrating — it sees everything, including the legitimate things employees do all day. The control hierarchy is worth stating explicitly. Preventive controls block the action outright: USB storage devices disabled by policy (with exceptions via encrypted, managed devices), print restrictions on documents tagged confidential, clipboard restrictions across trust boundaries, and email gateway rules that prevent sensitive attachments leaving the organization. Detective controls observe and alert: file access to sensitive shares, uploads to personal cloud storage (Dropbox, personal Gmail), and copy operations involving classified data. The detective layer matters because prevention always leaks — determined users find channels the policy missed.

Channel coverage is where DLP programs succeed or fail. The channels that matter most, in rough order of exfiltration frequency: web uploads (any browser form or cloud sync client), email attachments and links, removable media, and clipboard/paste into personal messaging. Network DLP complements endpoint DLP by inspecting content in transit — but it is increasingly blind to encrypted SaaS traffic, which is why endpoint DLP (which sees data before encryption) is the stronger layer for modern environments. Content inspection methods range from simple keyword/regex matching (high false positives) to document fingerprinting (exact or near-match of known sensitive documents) to ML classifiers trained on labeled examples. Fingerprinting is the most precise and is how mature programs protect crown-jewel documents like M&A term sheets or source code.

A realistic DLP rollout is a tuning exercise, not a deployment. Start in monitor-only mode for 60-90 days to learn the organization's actual data flows, then convert the highest-confidence detections to block mode. Expect false positives on shared drives, backups, and legitimate collaboration; every block rule needs an exception path or helpdesk ticket volume will teach employees to route around the control. Metrics that matter: exfiltration attempts blocked, policy exceptions granted, and time-to-tune — not raw alert counts.

## 16. Incident Patterns Specific to Endpoints

Endpoint compromise rarely looks like the malware demos of the 2000s. The modal modern endpoint intrusion begins with a phished credential or a malicious document exploit, then moves to living-off-the-land execution: a macro-enabled document spawns PowerShell, which downloads a second-stage payload, which injects into a legitimate process like `explorer.exe` or `svchost.exe`. Detection opportunities exist at every hop — Office spawning a shell is anomalous, PowerShell with encoded commands is anomalous, unsigned binaries injected into signed processes are anomalous — which is why EDR correlation across process trees is more valuable than any single signature.

Ransomware on endpoints adds a distinctive forensic signature: rapid, parallel encryption of user files with entropy changes visible in file-system telemetry, followed by ransom-note drops and shadow-copy deletion (`vssadmin delete shadows`). The defensive playbook at the endpoint level is containment first — network isolation stops encryption from spreading to mapped shares — then backup restoration from immutable/offline copies. Endpoint backup agents that snapshot continuously are the single highest-ROI control against ransomware; organizations that rely solely on nightly backups to a connected NAS lose the day's work and sometimes the backup too.

Insider threat cases are the hardest endpoint problem because the attacker uses authorized access legitimately. Behavioral indicators are subtle: unusual access times, bulk file access outside job role, USB usage on a device that never uses USB, or data access shortly before resignation. UEBA (user and entity behavior analytics) tools correlate identity, endpoint, and data-access telemetry to surface these outliers; DLP provides the artifact-level evidence when an alert fires. The forensic lesson from insider cases is that endpoint telemetry retained for months is what converts suspicion into provable timeline — another argument for immutable, long-retention endpoint logs.
