---
id: st-12-12
title: "Security Testing: Vulnerability Assessment and Penetration Testing"
domain: "Software Testing"
subdomain: "Security Testing"
abstract: "A treatment of security testing as the verification of software's resistance to adversarial attack: security testing types (SAST, DAST, IAST, penetration testing, red teaming), the OWASP Top 10 vulnerability categories, common vulnerability types (injection, XSS, CSRF, authentication flaws, sensitive data exposure, broken access control), security testing methodologies, tools (Burp Suite, OWASP ZAP, Metasploit, Nmap), and the relationship between security testing and secure development practices."
keywords: [security testing, penetration testing, OWASP Top 10, SAST, DAST, vulnerability assessment, XSS, SQL injection, CSRF, Burp Suite, red team]
agent: "agent_se_testing"
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "OWASP Top 10 (owasp.org)"
  - "OWASP Testing Guide"
  - "PTES (Penetration Testing Execution Standard)"
  - "NIST SP 800-115 Technical Guide to Information Security Testing"
evidence_class: "widely_accepted_practice"
related: ["st-12-09", "st-12-06", "st-12-01"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/12_SOFTWARE_TESTING/12_security_testing.md
document_type: document
last_reviewed: 2026-11-25
---

# Security Testing

## 1. Security Testing's Distinctive Challenge

Security testing differs fundamentally from functional testing: functional tests verify the system does what it should with valid inputs; security tests verify the system **doesn't do what it shouldn't with adversarial inputs**. The attacker mindset is essential — security testers think like attackers, probing for vulnerabilities that functional tests never imagine. Security is not a feature but a property: systems are secure or insecure based on how they handle malicious input, not whether they implement security features.

## 2. Security Testing Types

- **Vulnerability assessment**: automated scanning for known vulnerabilities — SAST (static analysis), DAST (dynamic scanning), dependency scanning. Broad coverage, limited depth.
- **Penetration testing**: authorized simulated attacks by security professionals — manual, deep, realistic. Follows methodologies like PTES, OWASP Testing Guide, NIST SP 800-115.
- **Red teaming**: adversarial simulation beyond penetration testing — includes social engineering, physical access, prolonged campaigns. Tests organizational security, not just technical.
- **Bug bounty programs**: crowdsourced security testing — external researchers find and report vulnerabilities for rewards.
- **Fuzzing**: automated malformed input generation — covered separately; finds crashes and memory errors with security implications.

## 3. The OWASP Top 10

The OWASP Top 10 is the canonical web application vulnerability taxonomy — updated periodically to reflect current threat landscape:

1. **Broken Access Control**: users accessing resources they shouldn't — IDOR, privilege escalation, missing authorization checks.
2. **Cryptographic Failures**: weak encryption, improper key management, sensitive data exposure.
3. **Injection**: SQL injection, NoSQL injection, command injection, LDAP injection — untrusted input executed as code.
4. **Insecure Design**: flaws in architecture/design enabling attacks — missing threat modeling.
5. **Security Misconfiguration**: default credentials, unnecessary features, verbose error messages, unpatched systems.
6. **Vulnerable and Outdated Components**: using libraries/frameworks with known CVEs.
7. **Identification and Authentication Failures**: weak passwords, session management flaws, credential stuffing.
8. **Software and Data Integrity Failures**: insecure deserialization, unsigned updates, CI/CD pipeline compromise.
9. **Security Logging and Monitoring Failures**: insufficient logging/monitoring preventing breach detection.
10. **Server-Side Request Forgery (SSRF)**: forcing the server to make requests to unintended destinations.

## 4. Common Vulnerability Types

Beyond the Top 10, security testing covers:

- **XSS (Cross-Site Scripting)**: injecting malicious scripts into web pages — stored, reflected, DOM-based.
- **CSRF (Cross-Site Request Forgery)**: tricking users into performing unintended actions.
- **Authentication/Session flaws**: session fixation, weak session tokens, missing logout.
- **Business logic flaws**: exploiting application logic — price manipulation, race conditions, workflow bypass. These require understanding the application, not just scanning.
- **API security**: broken object-level authorization, excessive data exposure, lack of rate limiting.
- **Infrastructure**: misconfigured cloud services, open ports, weak network segmentation.

## 5. Security Testing Methodologies

- **OWASP Testing Guide**: comprehensive web application testing methodology — information gathering, configuration testing, identity management, authentication, authorization, session management, input validation, error handling, cryptography, business logic.
- **PTES (Penetration Testing Execution Standard)**: seven phases — pre-engagement, intelligence gathering, threat modeling, vulnerability analysis, exploitation, post-exploitation, reporting.
- **OSSTMM**: Open Source Security Testing Methodology Manual — scientific approach to security measurement.
- **NIST SP 800-115**: technical guide to information security testing — planning, conducting, post-testing.

## 6. Security Testing Tools

- **Burp Suite**: the industry-standard web application security testing platform — intercepting proxy, scanner, intruder (automated attacks), repeater (manual testing).
- **OWASP ZAP (Zed Attack Proxy)**: free, open-source web app scanner — automated and manual testing.
- **Nmap**: network discovery and security auditing — port scanning, service detection.
- **Metasploit**: exploitation framework — known exploits for penetration testing.
- **SQLMap**: automated SQL injection detection and exploitation.
- **Nikto**: web server vulnerability scanner.
- **Snyk/Dependabot**: dependency vulnerability scanning.

## 7. Security Testing in the Development Lifecycle

Security testing shifts left into development: **SAST in CI** (every commit scans for vulnerabilities), **DAST in staging** (pre-release dynamic scanning), **IAST** (runtime instrumentation during testing), **dependency scanning** (vulnerable libraries), **threat modeling** (design-time security analysis), and **secure code review** (manual inspection). The principle: security is everyone's responsibility — developers write secure code, security teams provide tools and expertise, testing verifies the result.

## 8. Limitations and Challenges

Security testing cannot guarantee security — it finds known vulnerability patterns, not novel attack vectors. Penetration tests are point-in-time snapshots; new vulnerabilities emerge continuously. The economics: comprehensive security testing is expensive; organizations must balance security investment against risk — not every application needs penetration testing, but every application needs basic security hygiene (patching, secure configuration, input validation).

## 9. Summary

Security testing verifies software's resistance to adversarial attack through vulnerability assessment, penetration testing, and red teaming. Its foundation is the attacker mindset — thinking like an adversary to find what functional testing misses. The OWASP Top 10 provides the canonical vulnerability taxonomy; tools like Burp Suite and OWASP ZAP automate much of the work. Security testing is essential but not sufficient — it complements secure development practices, not replaces them.

## Extended Material

## 10. Threat Modeling: The Design-Time Security Test

The most cost-effective security testing happens before code exists. **Threat modeling** systematically asks: what are we building, what can go wrong, what will we do about it? The dominant framework is **STRIDE**, which categorizes threats by violating a security property:

- **S**poofing (authentication): impersonating a user or service — mitigations: strong authentication, mutual TLS.
- **T**ampering (integrity): modifying data or code — mitigations: integrity checks, input validation, signing.
- **R**epudiation (non-repudiation): denying actions — mitigations: audit logging, digital signatures.
- **I**nformation disclosure (confidentiality): exposing data — mitigations: encryption, access control, data minimization.
- **D**enial of service (availability): disrupting service — mitigations: rate limiting, redundancy, resource quotas.
- **E**levation of privilege (authorization): gaining unauthorized rights — mitigations: least privilege, RBAC, input validation.

The process: draw a data-flow diagram of the system → identify trust boundaries (where data crosses from untrusted to trusted zones) → enumerate threats per element using STRIDE → rank by risk (likelihood × impact) → assign mitigations → verify mitigations are tested. Tools: Microsoft Threat Modeling Tool, OWASP Threat Dragon, IriusRisk. Threat modeling converts security from reactive scanning into designed-in properties — and its output directly generates security test cases.

## 11. Worked Example: SQL Injection Testing

Consider a login endpoint: `SELECT * FROM users WHERE name='$input' AND pass='$input2'`. A security test proceeds systematically:

1. **Fingerprint**: submit `'` — observe a 500 error revealing SQL syntax in the error message (error-based detection).
2. **Confirm injectability**: submit `' OR '1'='1` in the name field with any password — if login succeeds, injection confirmed (authentication bypass).
3. **Map the database**: use boolean-based blind techniques — `' AND 1=1--` (true → normal response) vs `' AND 1=2--` (false → different response) to infer structure; `UNION SELECT` to extract schema.
4. **Assess impact**: enumerate tables, extract credential hashes, test for stacked queries (`'; DROP TABLE users--` on backends that allow it).
5. **Test defenses**: does the parameterized-query fix hold? Does the WAF block the payload? Are error messages suppressed?
6. **Document**: the finding report includes reproduction steps, affected endpoint, data exposed, severity (CVSS), and remediation (parameterized queries, least-privilege DB user, WAF as defense-in-depth).

The same methodology generalizes: fingerprint → confirm → enumerate → assess → verify fix → report. Each vulnerability class has its own payload grammar but identical process structure.

## 12. Authentication and Session Testing

Authentication testing verifies identity mechanisms resist attack:

- **Credential testing**: default credentials, weak password policy, credential stuffing (replayed breach passwords), brute-force resistance (rate limiting, lockout, CAPTCHA).
- **Multi-factor bypass**: SMS/OTP interception, MFA fatigue attacks, backup-code weaknesses, "remember me" cookie abuse.
- **Session management**: session fixation (attacker-set session ID), session hijacking (stolen tokens), insufficient entropy in session IDs, missing logout invalidation, cookie flags (Secure, HttpOnly, SameSite), concurrent session limits.
- **Password reset flows**: token entropy, token expiry, host-header poisoning in reset links, user enumeration via reset responses.
- **OAuth/OIDC**: redirect-URI validation, state parameter (CSRF), token leakage via referer, scope escalation.

Tools: Burp Suite's session analysis modules, OWASP ZAP, dedicated tools like AuthMatrix, and manual protocol analysis — authentication bugs are subtle enough that tooling assists but rarely replaces expert review.

## 13. Authorization and Access Control Testing

**Broken access control** is the OWASP Top 10's #1 category — consistently the most prevalent vulnerability class. Testing approaches:

- **Horizontal privilege escalation (IDOR)**: user A accesses user B's resources by manipulating identifiers — `/api/orders/123` → `/api/orders/124`. Test every object reference.
- **Vertical privilege escalation**: user accesses admin functions — `/admin/users` accessible to regular users, API endpoints missing role checks.
- **Function-level access**: UI hides a button but the API endpoint remains callable — the classic "security through obscurity" failure.
- **Mass assignment**: submitting extra parameters (`"role": "admin"`) that the backend blindly binds — test parameter pollution on every form.
- **JWT attacks**: algorithm confusion (`alg: none`, RS256→HS256), weak secrets, missing expiry, claim tampering.

The systematic method: enumerate every endpoint and object reference, map required roles, then test each with credentials at each privilege level. Authorization bugs are enumerable — unlike injection, they don't require payload creativity, just thorough matrix coverage.

## 14. Business Logic Testing

The hardest security testing category: **business logic flaws** exploit the application's intended functionality in unintended ways. Automated scanners largely miss them; they require understanding what the application is *supposed* to do:

- **Price/quantity manipulation**: negative quantities, integer overflow in totals, coupon stacking, currency rounding exploits.
- **Race conditions**: concurrent requests exploiting time-of-check/time-of-use gaps — double-spending, coupon reuse, inventory overselling. Testing requires parallel request tooling.
- **Workflow bypass**: skipping steps in multi-step processes (checkout without payment, approval without review) by manipulating state parameters.
- **Abuse of legitimate features**: referral bonuses, free-trial resets, review manipulation, scraping at scale.

Detection methods: manual penetration testing by testers who understand the domain, property-based testing of invariants ("total price must equal sum of items minus valid discounts"), and adversarial review of business rules. Business logic flaws cause outsized damage precisely because they use the system as designed — no exploit payload exists to signature.

## 15. API Security Testing

Modern applications are API-first; API security testing differs from web UI testing:

- **OWASP API Security Top 10**: broken object-level authorization (BOLA — the API's IDOR), broken authentication, broken object property-level authorization (excessive data exposure), unrestricted resource consumption, broken function-level authorization, SSRF, security misconfiguration, improper inventory management (shadow/legacy APIs), unsafe consumption of third-party APIs.
- **Methodology**: enumerate the API surface (OpenAPI spec if available, otherwise discovery via traffic analysis), authenticate at each role level, then systematically test object references, function access, rate limits, and input validation on every endpoint.
- **GraphQL-specific**: introspection abuse, query depth/complexity attacks (nested queries causing resource exhaustion), batching attacks bypassing rate limits.
- **gRPC/protobuf**: schema-aware fuzzing, metadata manipulation, stream abuse.

Tools: Burp Suite (with OpenAPI import), Postman collections for systematic testing, Schemathesis for property-based API fuzzing from OpenAPI specs, dedicated API scanners.

## 16. Security Testing Program Economics

A mature security testing program balances depth against cost:

| Layer | Cost | Coverage | Frequency |
|---|---|---|---|
| SAST in CI | Low | Broad, shallow | Every commit |
| Dependency scanning | Low | Known CVEs | Every commit |
| DAST on staging | Medium | Attack surface | Pre-release |
| Penetration test | High | Deep, realistic | Annual / major releases |
| Red team | Very high | Full adversary simulation | Periodic / threat-driven |
| Bug bounty | Variable | Crowdsourced depth | Continuous |

The economics favor shifting left: a vulnerability caught in code review costs ~10× less to fix than one caught in production (industry estimates consistently show this multiplier). Bug bounty programs complement internal testing by paying for results only — though triage costs and program management are real overhead. The optimal portfolio depends on application criticality, threat exposure, and regulatory requirements — a healthcare app warrants more depth than an internal wiki.

## 17. Exercises

1. Threat-model a simple web app (user accounts, file uploads, payment processing) using STRIDE. Produce at least 12 threats mapped to mitigations, then convert three mitigations into concrete security test cases.
2. Hand-craft SQL injection payloads against a deliberately vulnerable test app (e.g., OWASP Juice Shop or WebGoat). Document which detection technique each payload uses.
3. For an API you use daily, enumerate its object-level authorization surface: list endpoints taking object IDs, then reason about what a BOLA test would check for each.
4. Research the CVSS scoring system: score a hypothetical SQL injection exposing user credentials, and a hypothetical verbose error message. Compare the vectors and explain the score difference.
5. Design a race-condition test for a coupon-redemption endpoint: specify the parallel request pattern, the tooling, and the invariant that defines success/failure.

## 18. Further Reading

- OWASP Testing Guide and OWASP API Security Top 10 (owasp.org) — canonical free references.
- *The Web Application Hacker's Handbook* (Stuttard & Pinto) — the penetration testing classic.
- *Security Engineering* (Ross Anderson) — the deepest treatment of security as a systems property.
- NIST SP 800-115 — technical guide to information security testing and assessment.
- PTES documentation — penetration testing execution standard.
- *Threat Modeling: Designing for Security* (Shostack) — practical threat modeling methodology.

## 19. Cryptographic and Data Protection Testing

Security testing extends to how data is protected:

- **Encryption verification**: is TLS correctly configured (protocol versions, cipher suites, certificate validation)? Are sensitive fields encrypted at rest? Test with SSL Labs-style scanners and manual verification — "encrypted" claims require evidence.
- **Key management**: are keys hardcoded, committed to repositories, or stored alongside the data they protect? Test for secrets in git history, environment variables, logs.
- **Data exposure**: verbose error messages leaking stack traces, API responses returning excessive fields (the API equivalent of over-posting), debug endpoints in production, sensitive data in URLs (logged in proxies and browser history).
- **Hashing**: passwords should use adaptive functions (bcrypt, scrypt, Argon2) with per-user salts — test for MD5/SHA1 usage, missing salts, fast hashes on passwords.
- **Certificate and PKI**: expired certs, self-signed certs in production, missing certificate pinning where warranted, weak key sizes.

The testing question is always: "what would an attacker learn or do with access to this data/artifact?" — and then verifying the protection matches the sensitivity.

## 20. Infrastructure and Cloud Security Testing

Modern attack surface includes cloud infrastructure:

- **Configuration auditing**: public S3 buckets, open security groups, overly permissive IAM policies (`*:*` actions), unencrypted storage, missing logging (CloudTrail, GuardDuty).
- **Container security**: running as root, privileged containers, mounted Docker socket, vulnerable base images, secrets in image layers.
- **Network segmentation**: can a compromised frontend reach the database directly? Test lateral movement paths.
- **Serverless**: over-permissioned Lambda roles, event injection, function URL exposure.
- **CI/CD pipeline**: script injection via PR titles/branch names, poisoned pipeline execution, artifact tampering, secrets exposure in build logs.

Tools: Checkov/tfsec for IaC scanning, Trivy/Grype for container and dependency scanning, Prowler/ScoutSuite for cloud posture, Nuclei for template-based vulnerability scanning.

## 21. Mobile Application Security Testing

Mobile adds platform-specific concerns:

- **Local storage**: sensitive data in unencrypted SQLite, SharedPreferences/UserDefaults, or files accessible on rooted/jailbroken devices.
- **Transport security**: certificate pinning bypass, cleartext traffic, TLS misconfiguration.
- **Platform mechanisms**: iOS Keychain/Android Keystore usage, biometric authentication bypass, deep-link hijacking, intent/spoofing attacks, WebView JavaScript bridges.
- **Binary protections**: obfuscation quality, anti-tampering, root/jailbreak detection (and its bypass).
- **Platform testing**: MASVS (Mobile Application Security Verification Standard) provides the test checklist; OWASP MSTG the methodology.

Tools: MobSF (automated static+dynamic), Frida (runtime instrumentation), Objection (exploration toolkit), platform-specific tools (apktool, jadx for Android; class-dump, Hopper for iOS).

## 22. The Security Testing Report

A professional security test produces actionable output, not just vulnerability lists:

1. **Executive summary**: risk posture in business terms — what could happen, how likely, what it costs.
2. **Scope and methodology**: what was tested, what was excluded, rules of engagement, tools used.
3. **Findings**: each with severity (CVSS score), affected component, reproduction steps, evidence (screenshots, requests/responses), business impact, and remediation recommendation with priority.
4. **Positive observations**: what was done well — security testing isn't only about failures; recognizing good practices motivates keeping them.
5. **Strategic recommendations**: systemic improvements — missing security champions, absent secure SDLC practices, unpatched dependency policies.

Report quality determines whether findings get fixed: a finding without reproduction steps gets deferred; a finding with business impact and clear remediation gets scheduled.

## 23. Exercises (continued)

6. Run OWASP ZAP or Burp Suite's spider against a deliberately vulnerable app (OWASP Juice Shop, WebGoat, DVWA). Triage the first ten findings: which are true positives, which are false positives, and what does the precision tell you about scanner utility?
7. Audit a real codebase for secrets: search git history for API keys, passwords, private keys using tools like truffleHog or gitleaks. Document your methodology and any findings.
8. Design a security regression test suite: given three fixed vulnerabilities, write tests that would have caught each *before* the fix — demonstrating how security findings should generate permanent tests.

## 24. Security Testing in the AI Era

Emerging considerations worth noting: LLM-integrated applications introduce new attack surfaces — prompt injection (malicious instructions in user input hijacking model behavior), excessive agency (tools the model can invoke without adequate authorization), sensitive information disclosure through model outputs, and unbounded consumption (token-cost attacks). Testing these requires adversarial evaluation of model behavior alongside traditional security testing of the surrounding application. The principle generalizes: every new component class brings new vulnerability classes, and the testing methodology must evolve with the technology.
