---
id: cs-005
title: "Secure Software Development Lifecycle (SSDLC)"
domain: cybersecurity
subdomain: secure_sdlc
abstract: "Integrating security throughout the software development lifecycle: security requirements, threat modeling in design, secure coding standards, SAST/DAST/SCA testing, security gates, vulnerability management, and the operational practices that make security a continuous process rather than a checkbox."
keywords: [SSDLC, secure coding, SAST, DAST, SCA, security gates, vulnerability management, DevSecOps]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["OWASP SAMM", "Microsoft SDL", "NIST SP 800-218 SSDF", "BSIMM", "OWASP Top 10"]
evidence_class: widely_accepted_practice
related: [cs-002, cs-008, cs-015]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/05_secure_sdlc.md
document_type: document
last_reviewed: 2026-11-25
---

# Secure Software Development Lifecycle (SSDLC)

Security can't be bolted on — it must be integrated into every phase of development. The SSDLC formalizes this: security requirements in planning, threat modeling in design, secure coding in development, security testing in QA, and vulnerability management in operations.

## 1. Lifecycle Phases

### 1.1 Requirements and Planning

- **Security requirements**: derive from threat model, compliance needs (GDPR, HIPAA, PCI-DSS), and business risk.
- **Security champions**: embedded security advocates in dev teams — bridge security and engineering.
- **Risk assessment**: what data is handled, what threats matter, what compliance applies.

### 1.2 Design

- **Threat modeling** (treatise 02): identify threats before code is written — cheapest time to fix.
- **Security architecture review**: authentication/authorization design, data flow, trust boundaries.
- **Secure by default**: deny-by-default, least privilege, fail-safe defaults.
- **Cryptography decisions**: use vetted libraries, don't roll your own (treatise 35).

### 1.3 Development

- **Secure coding standards**: OWASP Cheat Sheets, CERT Secure Coding, language-specific guidelines.
- **Common pitfalls**: injection, broken auth, sensitive data exposure, XXE, broken access control, security misconfiguration, XSS, insecure deserialization, vulnerable components, insufficient logging (OWASP Top 10 2021).
- **Secrets management**: never hardcode credentials — vaults, environment variables, secret managers (HashiCorp Vault, AWS Secrets Manager, Azure Key Vault).
- **Code review**: security-focused review — peer review catches logic flaws tools miss.

### 1.4 Testing

- **SAST** (Static Application Security Testing): source code analysis — finds injection, hardcoded secrets, insecure patterns. Tools: Semgrep, SonarQube, Checkmarx, Fortify.
- **DAST** (Dynamic Application Security Testing): runtime testing — sends malicious inputs to running app. Tools: OWASP ZAP, Burp Suite.
- **SCA** (Software Composition Analysis): dependency vulnerability scanning — finds known CVEs in libraries. Tools: Snyk, Dependabot, OWASP Dependency-Check.
- **IAST** (Interactive AST): hybrid — instruments running app for accurate findings.
- **Fuzzing**: automated input mutation to find crashes/bugs — AFL++, libFuzzer, OSS-Fuzz.
- **Penetration testing**: manual exploitation by security professionals (treatise 13).

### 1.5 Deployment

- **Security gates**: automated checks before release — SAST clean, SCA no critical CVEs, DAST findings triaged.
- **Infrastructure as Code security**: scan Terraform/CloudFormation for misconfigurations — Checkov, tfsec.
- **Secrets scanning**: detect credentials in code/commits — GitGuardian, truffleHog.
- **SBOM** (Software Bill of Materials): inventory of components — increasing regulatory requirement (US Executive Order 14028, EU CRA).

### 1.6 Operations

- **Vulnerability management**: patch prioritization by CVSS + exploitability + asset criticality.
- **Runtime protection**: WAF, RASP, EDR — detect/prevent attacks in production.
- **Logging and monitoring**: security events, anomaly detection — feed SIEM (treatise 16).
- **Incident response**: prepared plans for breaches (treatise 14).

## 2. DevSecOps Integration

Traditional security gates slow development; DevSecOps embeds security in CI/CD:

- **Shift left**: security checks early — pre-commit hooks, IDE plugins, PR checks.
- **Automation**: security tests as pipeline stages — no manual bottleneck.
- **Fast feedback**: security findings in minutes, not weeks.
- **Security as code**: policies as code — OPA (Open Policy Agent), Vault policies.

## 3. Frameworks and Standards

- **OWASP SAMM**: Software Assurance Maturity Model — five business functions (governance, design, implementation, verification, operations) with maturity levels.
- **Microsoft SDL**: Security Development Lifecycle — 12 practices from training to incident response.
- **NIST SSDF** (SP 800-218): Secure Software Development Framework — four groups (prepare org, protect software, produce well-secured software, respond to vulnerabilities).
- **BSIMM**: Building Security In Maturity Model — data-driven from real organizations.

## 4. Metrics and Measurement

- **Vulnerability density**: findings per KLOC.
- **Time to remediate**: critical/high severity SLA.
- **Security test coverage**: % code scanned, % apps tested.
- **Escape rate**: vulns found post-release vs. pre-release — measures SSDLC effectiveness.
- **MTTR** (mean time to respond): incident response speed.

## 5. Common Failure Modes

- **Checkbox compliance**: process without outcomes — audits pass, breaches happen.
- **Tool without process**: SAST installed but findings ignored — noise without triage.
- **Security vs. velocity conflict**: security treated as blocker, not enabler — teams route around it.
- **Third-party blind spot**: dependencies and vendors outside SSDLC scope — supply chain risk (treatise 15).
- **No ownership**: security everyone's job = no one's job — need accountable owners.

## 6. Summary

The SSDLC integrates security into every development phase: requirements from threat models, secure design patterns, secure coding standards, automated testing (SAST/DAST/SCA/fuzzing), security gates in CI/CD, and operational vulnerability management. Frameworks (SAMM, SDL, SSDF) provide structure; DevSecOps makes it fast enough to sustain; metrics prove it works.

## 7. Security Requirements Engineering

Security requirements translate threat analysis into testable specifications. A security requirement must be:

- **Specific**: "The system shall encrypt all PII at rest using AES-256-GCM" — not "the system shall be secure."
- **Measurable**: testable via inspection, test, or demonstration.
- **Traceable**: linked to a threat or compliance obligation.
- **Prioritized**: ranked by risk, not just listed.

**Deriving requirements from threats** (STRIDE → requirement):

| STRIDE threat | Example requirement |
|---|---|
| Spoofing | "All API requests shall include a valid JWT verified against the IdP JWKS endpoint" |
| Tampering | "All database queries shall use parameterized statements; no string concatenation for SQL" |
| Repudiation | "All financial transactions shall be logged with user ID, timestamp, amount, and action" |
| Information disclosure | "Error responses shall not include stack traces, internal paths, or SQL queries" |
| Denial of service | "The login endpoint shall enforce rate limiting of 5 attempts/minute per IP" |
| Elevation of privilege | "All admin endpoints shall verify role=admin server-side on every request" |

**Compliance-driven requirements**: PCI-DSS (payment cards), HIPAA (healthcare), GDPR (privacy), SOC 2 (service organizations), FedRAMP (US government cloud). Each mandates specific controls — map them to your threat model rather than treating compliance as the security program.

## 8. Secure Coding Deep Dive

### 8.1 Injection prevention

The root cause of all injection vulnerabilities: **untrusted data interpreted as code**. The universal fix: keep data and code separate.

**SQL injection** — vulnerable vs. safe:

```python
# VULNERABLE: string concatenation
query = f"SELECT * FROM users WHERE name = '{username}'"

# SAFE: parameterized query
cursor.execute("SELECT * FROM users WHERE name = ?", (username,))
```

Parameterized queries work because the database driver sends the query structure and data separately — the database never interprets user input as SQL syntax. ORMs help but don't eliminate risk: raw SQL fragments, `LIKE` patterns, `ORDER BY` clauses, and dynamic table/column names still need parameterization or strict allowlisting.

**OS command injection** — never pass user input to `os.system()` or `subprocess` with `shell=True`. Use argument arrays:

```python
# VULNERABLE
os.system(f"convert {filename} output.png")

# SAFE
subprocess.run(["convert", filename, "output.png"], shell=False)
```

Even with `shell=False`, validate filenames — an attacker can still pass `../../etc/passwd` as a path argument.

### 8.2 Input validation

**Whitelist > blacklist**: define what valid input looks like, reject everything else.

```python
def validate_email(email: str) -> bool:
    return bool(re.fullmatch(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', email))

def validate_user_id(user_id: str) -> int:
    # Must be a positive integer within range
    if not user_id.isdigit():
        raise ValueError("Invalid user ID")
    uid = int(user_id)
    if uid <= 0 or uid > MAX_USER_ID:
        raise ValueError("User ID out of range")
    return uid
```

**Validation layers**: client-side (UX only, not security), API gateway (early rejection), application logic (business rules), database constraints (last line of defense).

### 8.3 Output encoding

Context determines encoding:

- **HTML context**: encode `<`, `>`, `&`, `"`, `'` → `&lt;`, `&gt;`, `&amp;`, `&quot;`, `&#x27;`
- **JavaScript context**: escape for JS string context — different rules
- **URL context**: percent-encode special characters
- **SQL context**: parameterized queries (not encoding)
- **Header context**: strip CR/LF to prevent header injection

**XSS prevention**: use framework auto-escaping (React, Vue, Angular escape by default); for raw HTML, use a sanitizer like DOMPurify; implement CSP as defense-in-depth.

### 8.4 Secrets management

**Never**: hardcode in source, commit to git, store in environment variables visible to all processes, embed in client-side code.

**Always**: use a secrets manager (HashiCorp Vault, AWS Secrets Manager, Azure Key Vault, Doppler), inject at runtime, rotate regularly, audit access.

**Detection**: tools like GitGuardian, truffleHog scan repos for leaked credentials — integrate into CI/CD.

## 9. Security Testing Methodology

### 9.1 SAST (Static Analysis)

Analyzes source code without execution — finds injection patterns, hardcoded secrets, insecure crypto, unsafe deserialization.

**Strengths**: finds issues early, no running app needed, covers all code paths.
**Weaknesses**: false positives, misses runtime/context-dependent issues, requires triage effort.

**Tools**: Semgrep (open-source, custom rules), SonarQube, Checkmarx, Fortify, CodeQL (GitHub's semantic analysis).

### 9.2 DAST (Dynamic Analysis)

Tests running application — sends malicious inputs, observes responses.

**Strengths**: finds real exploitable issues, no source access needed, tests actual deployment.
**Weaknesses**: coverage gaps (only tests reachable paths), requires running app, can miss logic flaws.

**Tools**: OWASP ZAP, Burp Suite, Nikto, Nuclei.

### 9.3 SCA (Software Composition Analysis)

Scans dependencies for known CVEs.

**Process**: generate SBOM → match against CVE database → prioritize by exploitability and reachability.

**Tools**: Snyk, Dependabot, OWASP Dependency-Check, GitHub Advisory Database.

### 9.4 IAST and RASP

- **IAST** (Interactive Application Security Testing): instruments the running app — combines SAST's code awareness with DAST's runtime context. Tools: Contrast Security, Hdiv.
- **RASP** (Runtime Application Self-Protection): embedded in the app — detects and blocks attacks in real-time. Tools: OpenRASP, Imperva RASP.

### 9.5 Fuzzing

Automated input mutation to find crashes and memory bugs — critical for parsers, file format handlers, protocol implementations.

**Coverage-guided fuzzers**: AFL++, libFuzzer — mutate inputs, measure code coverage, prioritize interesting paths.
**Grammar-based fuzzers**: for structured inputs (JSON, XML, protocols).
**OSS-Fuzz**: Google's continuous fuzzing service for open-source projects.

## 10. CI/CD Security Integration

Security checks as pipeline stages:

```yaml
# Example GitHub Actions security pipeline
name: Security Scan
on: [pull_request]

jobs:
  sast:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: semgrep/semgrep-action@v1
        with:
          config: p/security-audit

  sca:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4

  secrets:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: trufflesecurity/trufflehog@main
        with:
          path: .
          base: ${{ github.event.repository.default_branch }}
          head: HEAD

  container-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: docker build -t app:test .
      - uses: aquasecurity/trivy-action@master
        with:
          image-ref: app:test
          severity: CRITICAL,HIGH
```

**Security gates**: define pass/fail criteria — e.g., "no critical SAST findings," "no high-severity CVEs in dependencies," "all secrets scan clean." Gates should block merge, not just warn.

**Shift-left practices**:
- Pre-commit hooks: run secrets scan, lint security rules locally.
- IDE plugins: real-time SAST feedback while coding.
- PR checks: automated security tests on every pull request.
- Developer security training: secure coding workshops, OWASP Top 10 awareness.

## 11. Vulnerability Management Lifecycle

Found vulnerabilities need systematic handling:

1. **Discovery**: SAST/DAST/SCA findings, penetration tests, bug bounty reports, CVE feeds, incident reports.
2. **Triage**: assess severity (CVSS + exploitability + asset criticality), assign owner, set SLA.
3. **Remediation**: patch, mitigate, or accept risk — document decision.
4. **Verification**: confirm fix works, no regression.
5. **Closure**: update tracking, notify stakeholders.

**SLA targets** (typical):

| Severity | Time to remediate |
|---|---|
| Critical | 24–48 hours |
| High | 7 days |
| Medium | 30 days |
| Low | 90 days |

**Risk acceptance**: sometimes the right answer is "won't fix" — document why, get sign-off, set review date. Formal risk acceptance prevents vulnerabilities from being silently ignored.

## 12. SSDLC Framework Comparison

| Framework | Focus | Maturity model | Best for |
|---|---|---|---|
| **OWASP SAMM** | Software security practices | 5 functions × 3 maturity levels | Measuring security program maturity |
| **Microsoft SDL** | Secure development process | 12 practices | Microsoft-centric organizations |
| **NIST SSDF** (SP 800-218) | Secure software practices | 4 groups | Government/regulated, supply chain |
| **BSIMM** | Real-world security data | 12 practices from observations | Benchmarking against industry |
| **OWASP DSOMM** | DevSecOps maturity | 5 activities | DevOps/DevSecOps teams |

## 13. Metrics That Matter

**Leading indicators** (predict future security):
- Security requirements coverage (% of features with defined security requirements)
- Security test coverage (% of code scanned, % of endpoints tested)
- Mean time to remediate (MTTR) for critical vulnerabilities
- Developer security training completion rate

**Lagging indicators** (measure past performance):
- Vulnerabilities found in production (escape rate)
- Security incidents per release
- Mean time to detect/respond (MTTD/MTTR)
- Compliance audit findings

**Anti-metrics** (measure activity, not outcomes):
- Number of SAST rules configured (more ≠ better)
- Number of security meetings held
- Number of policies written (documents ≠ enforcement)

## 14. Exercises

1. **Threat-to-requirement**: For each STRIDE threat in a login system, write a specific, testable security requirement.
2. **Secure coding**: Identify the vulnerability in this code and fix it:
   ```python
   def get_user(request):
       user_id = request.args.get('id')
       query = "SELECT * FROM users WHERE id = " + user_id
       return db.execute(query).fetchone()
   ```
3. **CI/CD design**: Design a security pipeline for a Node.js/React app with PostgreSQL. Which tools at which stages? What are the gates?
4. **SAST triage**: Your SAST tool reports 200 findings. How do you triage? What's your false-positive rate tolerance?
5. **Vulnerability SLA**: A critical RCE is found in a dependency used by your payment service. Walk through the remediation process — who decides, what SLAs apply, how do you verify?

## 15. Further Reading

- OWASP SAMM — Software Assurance Maturity Model.
- Microsoft Security Development Lifecycle documentation.
- NIST SP 800-218 — Secure Software Development Framework (SSDF).
- OWASP Cheat Sheet Series — secure coding guidance for every vulnerability class.
- "The Tangled Web" by Michal Zalewski — browser security deep-dive.
- "The Web Application Hacker's Handbook" by Stuttard & Pinto — offensive perspective for defenders.
- BSIMM reports — real-world security practice data from hundreds of organizations.

## 16. Threat Modeling Integration in Practice

Threat modeling isn't a separate activity — it's woven into the SSDLC:

**Requirements phase**: derive security requirements from anticipated threats. "The system will handle payment data" → PCI-DSS requirements, encryption at rest, access logging.

**Design phase**: full threat model — DFD, STRIDE analysis, attack trees, risk prioritization. Output: security architecture decisions, control requirements, test cases.

**Development phase**: secure coding guided by threat model — if threat model identified SQL injection risk, developers use parameterized queries; if XSS risk, output encoding required.

**Testing phase**: security test cases derived from threat model — each identified threat gets a test verifying the mitigation works.

**Deployment phase**: verify mitigations in production — penetration test confirms threat model assumptions; configuration audit validates hardening.

**Operations phase**: threat model informs detection rules — if threat model identified credential stuffing risk, SIEM rules detect anomalous login patterns.

**Iteration**: new features trigger incremental threat modeling — don't re-model the whole system, just the new/changed components.

## 17. Security Champion Programs

Security champions are embedded security advocates within development teams — the bridge between security and engineering.

**Role**: not security experts, but developers who care about security — they receive training, attend security meetings, review code for security issues, advocate for secure practices within their team.

**Activities**:
- Security code review (peer review with security lens)
- Threat modeling participation
- Security tooling feedback (SAST/DAST findings, false positives)
- Security awareness for teammates
- Escalation point for security questions

**Benefits**: security expertise distributed across teams, faster feedback loops, security becomes part of team culture rather than external gatekeeper.

**Challenges**: time allocation (champions need protected time for security work), skill development (ongoing training), burnout (security work is demanding), recognition (security work often invisible until it fails).

## 18. Secure Code Review Checklist

Manual code review catches what tools miss — logic flaws, business logic abuse, context-dependent vulnerabilities.

**Authentication/Authorization**:
- [ ] Auth checks on every endpoint — no unauthenticated access to sensitive data.
- [ ] Authorization checks object-level — user can only access own resources.
- [ ] Session management: secure cookies, proper expiry, regeneration on privilege change.
- [ ] Password handling: hashed, salted, no plaintext storage or transmission.

**Input/Output**:
- [ ] Input validation: whitelist, type/length/format checks.
- [ ] Output encoding: context-appropriate (HTML, JS, URL).
- [ ] Parameterized queries for all database access.
- [ ] File upload: type validation, size limits, safe storage, no execution.

**Data Protection**:
- [ ] Sensitive data encrypted at rest and in transit.
- [ ] Secrets in vault/environment, not code.
- [ ] PII minimized — collect only what's needed.
- [ ] Error messages generic — no stack traces, internal paths, SQL errors.

**Dependencies/Supply Chain**:
- [ ] Dependencies pinned, verified, from trusted sources.
- [ ] SBOM generated, SCA scanned.
- [ ] No known critical CVEs in dependencies.

**Logging/Monitoring**:
- [ ] Security events logged: auth failures, access violations, admin actions.
- [ ] Logs centralized, immutable, retained appropriately.
- [ ] No sensitive data in logs (passwords, tokens, PII).

## 19. DevSecOps Metrics Dashboard

Track security metrics in the same dashboard as development metrics:

| Metric | Target | Measurement |
|---|---|---|
| Security test coverage | >80% code scanned | SAST/SCA coverage reports |
| Critical vuln remediation | <48 hours | Vulnerability tracker SLA |
| High vuln remediation | <7 days | Vulnerability tracker SLA |
| Dependency freshness | <90 days since release | SCA dependency age |
| Secret scan findings | 0 in production | GitGuardian/truffleHog |
| Security gate pass rate | >95% | CI/CD pipeline stats |
| Escape rate | <5% vulns found post-release | Incident reports |
| MTTR (security incidents) | <4 hours | Incident response metrics |

**Leading vs. lagging**: leading indicators (test coverage, remediation time) predict future security; lagging indicators (escape rate, incidents) measure past performance. Balance both.

## 20. Exercises (Continued)

6. **Champion program design**: Design a security champion program for a 50-developer team. What training, time allocation, and recognition?
7. **Code review**: Review this code for security issues:
   ```javascript
   app.get('/api/users/:id', (req, res) => {
     const user = db.findUser(req.params.id);
     res.json(user);
   });
   ```
8. **Metrics dashboard**: Design a security metrics dashboard for your team. Which metrics matter most? How do you visualize them?
9. **Pipeline failure**: Your security gate blocks a release due to SAST findings, but the release is urgent (security patch). What's your process?
10. **SSDF mapping**: Map NIST SSDF practices to your SSDLC phases. Are there gaps?
