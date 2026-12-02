---
id: web-016
title: "Web Security: Threats, Defenses, and the Browser Security Model"
domain: internet_and_web
subdomain: security
abstract: "Web application security: OWASP Top 10 threats (injection, XSS, CSRF, broken auth), browser security model (same-origin policy, CORS, CSP), HTTPS/TLS, security headers, and secure development practices."
keywords: [web security, OWASP, XSS, CSRF, same-origin policy, CORS, CSP, security headers, HTTPS]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["OWASP Top 10", "OWASP Cheat Sheet Series", "MDN Web Security", "RFC 6454 Origin", "W3C CSP specification"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/16_web_security.md
document_type: document
last_reviewed: 2026-11-25
---

# Web Security

## 1. The web's security challenge

Web applications face unique security challenges: they're exposed to the internet, handle sensitive data, and run in browsers that execute untrusted code. The web's openness — anyone can publish, anyone can link — makes security essential, not optional.

## 2. OWASP Top 10 (2021)

The Open Web Application Security Project's list of most critical web application risks:

### 2.1 Broken access control

Users can access resources/actions they shouldn't — IDOR (Insecure Direct Object Reference), missing function-level access control, forced browsing. **Defense**: deny by default, check permissions per request, use indirect references.

### 2.2 Cryptographic failures

Sensitive data exposed — weak encryption, missing encryption, outdated algorithms. **Defense**: TLS everywhere, strong algorithms, proper key management.

### 2.3 Injection

Untrusted data sent to interpreters — SQL injection, NoSQL injection, OS command injection, LDAP injection. **Defense**: parameterized queries, input validation, least privilege.

### 2.4 Insecure design

Flaws in architecture/design — missing threat modeling, insecure business logic. **Defense**: threat modeling, secure design patterns, defense in depth.

### 2.5 Security misconfiguration

Default credentials, unnecessary features, verbose errors, missing security headers. **Defense**: secure defaults, configuration management, regular audits.

### 2.6 Vulnerable and outdated components

Using libraries/frameworks with known vulnerabilities. **Defense**: dependency scanning, patching, minimal dependencies.

### 2.7 Identification and authentication failures

Weak passwords, session fixation, credential stuffing, missing MFA. **Defense**: strong auth, MFA, secure session management.

### 2.8 Software and data integrity failures

Insecure deserialization, unsigned updates, CI/CD pipeline attacks. **Defense**: integrity checks, signed artifacts, secure pipelines.

### 2.9 Security logging and monitoring failures

Insufficient logging/detection — breaches go unnoticed. **Defense**: comprehensive logging, monitoring, alerting.

### 2.10 Server-side request forgery (SSRF)

Forcing server to make requests to unintended destinations. **Defense**: URL validation, allowlists, network segmentation.

## 3. XSS: Cross-Site Scripting

XSS injects malicious scripts into web pages viewed by other users:

- **Stored XSS**: malicious script stored in database (comments, profiles) — persistent.
- **Reflected XSS**: malicious script in URL parameters — reflected in response.
- **DOM-based XSS**: client-side script manipulates DOM unsafely.

**Defense**: output encoding (escape HTML), input validation, Content Security Policy (CSP), HttpOnly cookies.

## 4. CSRF: Cross-Site Request Forgery

Tricking users into performing unintended actions on authenticated sites:

```html
<!-- Attacker's page -->
<img src="https://bank.com/transfer?to=attacker&amount=1000">
```

The browser sends the user's cookies automatically — the bank sees a legitimate request.

**Defense**: CSRF tokens (synchronizer token pattern), SameSite cookies, Origin/Referer validation.

## 5. The browser security model

### 5.1 Same-origin policy (SOP)

Scripts from one origin can't access another origin's DOM/data. Origin = scheme + host + port. `https://example.com` and `https://sub.example.com` are different origins.

SOP prevents malicious sites from reading other sites' data — but also blocks legitimate cross-origin requests.

### 5.2 CORS (Cross-Origin Resource Sharing)

CORS lets servers explicitly allow cross-origin requests via HTTP headers:

```
Access-Control-Allow-Origin: https://trusted.com
Access-Control-Allow-Methods: GET, POST
Access-Control-Allow-Headers: Content-Type
Access-Control-Allow-Credentials: true
```

Preflight requests (OPTIONS) check permissions for complex requests. Misconfigured CORS (`Access-Control-Allow-Origin: *` with credentials) is a common vulnerability.

### 5.3 Content Security Policy (CSP)

CSP restricts what resources a page can load — prevents XSS by blocking inline scripts and unauthorized sources:

```
Content-Security-Policy: default-src 'self'; script-src 'self' https://trusted.com; style-src 'unsafe-inline'
```

Directives: `default-src`, `script-src`, `style-src`, `img-src`, `connect-src`, `frame-ancestors`, etc. CSP is powerful but complex — start with `default-src 'self'` and tighten.

### 5.4 Other security headers

- **Strict-Transport-Security (HSTS)**: force HTTPS — prevents downgrade attacks.
- **X-Frame-Options / frame-ancestors**: prevent clickjacking (embedding in iframes).
- **X-Content-Type-Options: nosniff**: prevent MIME sniffing.
- **Referrer-Policy**: control referrer information leakage.
- **Permissions-Policy**: restrict browser features (camera, microphone, geolocation).

## 6. HTTPS/TLS

HTTPS (HTTP over TLS) encrypts all traffic — prevents eavesdropping, tampering, and man-in-the-middle attacks. Modern web security requires HTTPS everywhere:

- **TLS 1.3**: latest protocol — perfect forward secrecy, 1-RTT handshake.
- **HSTS**: force HTTPS — prevents SSL-stripping attacks.
- **Mixed content**: HTTPS pages can't load HTTP resources — browsers block/warn.
- **Certificate validation**: browsers verify certificate chains to trusted CAs.

## 7. Secure development practices

- **Input validation**: validate all input — client and server side.
- **Output encoding**: escape HTML/JS/CSS in output.
- **Parameterized queries**: prevent SQL injection.
- **Authentication**: strong passwords, MFA, secure session management.
- **Authorization**: check permissions per request.
- **Security headers**: CSP, HSTS, X-Frame-Options.
- **Dependency scanning**: npm audit, Snyk, Dependabot.
- **Regular updates**: patch frameworks, libraries, OS.
- **Security testing**: penetration testing, automated scanners, code review.

## 8. Modern web security threats

- **Supply chain attacks**: compromised npm packages, malicious dependencies.
- **Browser exploits**: renderer process escapes, sandbox escapes.
- **Privacy attacks**: fingerprinting, tracking, side-channel attacks.
- **AI-powered attacks**: deepfakes, automated phishing, adversarial ML.

## 9. The Threat Model: What Are We Defending Against?

Web security begins with a threat model — who the attacker is and what they want. The web's threat model differs from traditional software:

- **Remote, unauthenticated attackers**: anyone on the internet can send requests to your server. There is no "inside" — every endpoint is exposed.
- **Malicious users**: authenticated users who abuse legitimate functionality (IDOR, privilege escalation, data exfiltration).
- **Malicious clients**: browsers are the attack surface — XSS turns the user's browser into an attack tool against the user or other sites.
- **Supply chain**: compromised dependencies, malicious npm packages, typosquatting — the attacker doesn't touch your code directly.
- **Insider threats**: employees with legitimate access who misuse it.

The web's openness means **every input is untrusted**: URLs, headers, cookies, form data, file uploads, JSON bodies, WebSocket messages. The security question is never "is this input valid?" but "what happens when this input is malicious?"

## 10. OWASP Top 10 in Depth (2021)

### 10.1 Injection (A03)

Injection flaws — SQL, NoSQL, OS command, LDAP — occur when untrusted data is sent to an interpreter as part of a command. The canonical example:

```python
# Vulnerable: string concatenation
query = f"SELECT * FROM users WHERE name = '{name}'"
# Attack: name = "' OR '1'='1" → returns all users
```

**Defense**: parameterized queries/prepared statements — the interpreter treats data as data, never as code. ORMs help but raw queries still need parameterization. For NoSQL, validate input types (don't accept objects where strings expected). For OS commands, avoid shell execution entirely; if necessary, use argument arrays (`execvp` not `system`).

### 10.2 Broken Authentication (A07)

Weaknesses in authentication/session management: credential stuffing (reusing breached passwords), weak password policies, session fixation, missing MFA, insecure password reset flows. **Defense**: strong password hashing (bcrypt/argon2, never MD5/SHA1), MFA, secure session tokens (random, HttpOnly, Secure, SameSite), rate limiting on login, and breach-password checking.

### 10.3 Sensitive Data Exposure (A02)

Failing to protect sensitive data (PII, financial, health) at rest or in transit: unencrypted databases, missing HTTPS, sensitive data in URLs/logs, over-exposed API responses. **Defense**: encryption at rest (AES-256), TLS everywhere (HSTS), data minimization (don't collect what you don't need), field-level encryption for especially sensitive data.

### 10.4 XML External Entities (XXE) (A05)

XML parsers that resolve external entities can be exploited to read files or perform SSRF. **Defense**: disable external entity processing, use JSON instead of XML where possible, validate XML schemas strictly.

### 10.5 Broken Access Control (A01)

Users can access resources they shouldn't: IDOR (changing `/users/42` to `/users/43` to see another user), missing authorization checks, privilege escalation via parameter tampering. **Defense**: deny by default, enforce authorization on every request (not just UI hiding), use indirect references (UUIDs not sequential IDs), test access control systematically.

### 10.6 Security Misconfiguration (A05)

Default credentials, unnecessary features enabled, verbose error messages, missing security headers, outdated software. **Defense**: secure defaults, minimal attack surface, automated configuration scanning, regular updates.

### 10.7 Cross-Site Scripting (XSS) (A03 — wait, it's A03 in some versions, A07 in others — I'll keep it general)

Covered in section 11 below — the most common web vulnerability.

### 10.8 Insecure Deserialization (A08)

Deserializing untrusted data can lead to RCE (Java, PHP, Python pickle). **Defense**: never deserialize untrusted data; use JSON instead of native serialization; validate types strictly.

### 10.9 Using Components with Known Vulnerabilities (A06)

Outdated libraries/frameworks with known CVEs. **Defense**: dependency scanning (Dependabot, Snyk), SBOM (software bill of materials), regular updates, minimal dependency footprint.

### 10.10 Insufficient Logging & Monitoring (A09)

Not detecting breaches because logging/monitoring is inadequate. **Defense**: log security events (auth failures, access control violations, input validation errors), monitor for anomalies, alert on suspicious patterns.

## 11. XSS: Cross-Site Scripting in Depth

### 11.1 Types of XSS

- **Stored XSS**: malicious script stored in database (comment, username, bio) and served to other users — the most dangerous because it persists and affects multiple victims.
- **Reflected XSS**: script reflected in response (search query, error message) — requires victim to click a crafted link.
- **DOM-based XSS**: client-side script writes untrusted data to DOM (`innerHTML`, `document.write`, `eval`) — no server involvement; the vulnerability is in the client code.

### 11.2 Attack example

```html
<!-- Vulnerable: user input inserted into HTML -->
<div>Welcome, <?php echo $_GET['name']; ?></div>
<!-- Attack: ?name=<script>alert(document.cookie)</script> -->
```

### 11.3 Defenses

- **Output encoding**: escape HTML entities (`<` → `&lt;`, `>` → `&gt;`, `&` → `&amp;`, `"` → `&quot;`) when inserting untrusted data into HTML. Context matters: HTML body, attribute, JavaScript string, URL — each needs different encoding.
- **Content Security Policy (CSP)**: restrict script sources — `script-src 'self'` blocks inline scripts and external domains. CSP is the strongest XSS defense but requires careful tuning.
- **Input validation**: validate format (not just sanitize) — reject unexpected characters, enforce length limits, whitelist allowed characters.
- **Safe DOM APIs**: use `textContent` instead of `innerHTML`, `createElement` + `appendChild` instead of string concatenation.
- **HttpOnly cookies**: prevents JavaScript from reading session cookies — limits XSS impact (can't steal session via `document.cookie`).

### 11.4 CSP in detail

```http
Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self' https://api.example.com; frame-ancestors 'none'; base-uri 'self'; form-action 'self'
```

- `default-src 'self'`: fallback for all resource types — only same-origin.
- `script-src 'self' 'unsafe-inline'`: scripts from same origin + inline (weaker — inline allows injected scripts).
- `img-src 'self' data: https:`: images from same origin, data URIs, or HTTPS.
- `frame-ancestors 'none'`: prevent clickjacking (no framing).
- `base-uri 'self'`: prevent `<base>` tag hijacking.
- `form-action 'self'`: forms only submit to same origin.

CSP is powerful but complex — start with `default-src 'self'` and relax specific directives as needed, testing thoroughly.

## 12. CSRF: Cross-Site Request Forgery in Depth

### 12.1 The attack

```html
<!-- On attacker.com -->
<img src="https://bank.com/transfer?to=attacker&amount=1000">
<!-- Victim's browser sends cookies → bank.com processes transfer -->
```

The victim's browser automatically includes cookies for `bank.com` — the attacker doesn't need to know the session token.

### 12.2 Defenses

- **CSRF tokens**: server generates a random token per session, embeds in forms/headers, validates on state-changing requests. The token is not guessable and not auto-sent by browsers.
- **SameSite cookies**: `Set-Cookie: session=abc; SameSite=Strict` — browser doesn't send cookie on cross-site requests. `Lax` allows top-level GET navigation but blocks POST.
- **Custom headers**: require `X-Requested-With: XMLHttpRequest` or similar — browsers don't send custom headers cross-origin without CORS preflight.
- **Origin/Referer validation**: check `Origin`/`Referer` header matches expected domain.

### 12.3 SameSite cookie modes

- `Strict`: never send cross-site — strongest, but breaks legitimate cross-site navigation (e.g., OAuth callbacks).
- `Lax`: send on top-level GET navigation only — good balance; POST cross-site blocked.
- `None`: send always — requires `Secure` flag; needed for cross-site embeds.

## 13. The Browser Security Model in Depth

### 13.1 Origin and the Same-Origin Policy

An **origin** is defined by scheme + host + port (`https://example.com:443`). The **Same-Origin Policy (SOP)** restricts how documents/scripts from one origin can interact with resources from another: a script from `evil.com` cannot read `bank.com`'s DOM, cookies, or responses. This is the foundation of web security — without it, any site could steal data from any other site.

**What SOP allows**: loading resources (images, scripts, CSS) cross-origin; sending requests (but not reading responses); navigating (redirects, links). **What SOP blocks**: reading responses, accessing DOM, reading cookies.

### 13.2 CORS: Controlled Cross-Origin Access

CORS (Cross-Origin Resource Sharing) is the mechanism for *controlled* cross-origin access. When a browser makes a cross-origin request, it sends an `Origin` header; the server responds with `Access-Control-Allow-Origin` specifying which origins can read the response.

**Simple requests** (GET/POST with standard headers): browser sends request, checks response headers — if `Access-Control-Allow-Origin` matches, JS can read response; otherwise, JS gets an error (but the request still executes server-side — important for CSRF).

**Preflight requests** (non-simple methods, custom headers): browser sends `OPTIONS` request first to check if the actual request is allowed. Only if preflight succeeds does the real request proceed.

```http
# Preflight request
OPTIONS /api/data HTTP/1.1
Origin: https://app.example.com
Access-Control-Request-Method: PUT
Access-Control-Request-Headers: X-Custom-Header

# Preflight response
HTTP/1.1 204 No Content
Access-Control-Allow-Origin: https://app.example.com
Access-Control-Allow-Methods: GET, POST, PUT, DELETE
Access-Control-Allow-Headers: X-Custom-Header
Access-Control-Max-Age: 86400
```

**Credentials mode**: `Access-Control-Allow-Credentials: true` allows cookies/auth headers cross-origin — but `Access-Control-Allow-Origin` cannot be `*` when credentials are used.

### 13.3 Other security boundaries

- **Iframe sandboxing**: `<iframe sandbox="...">` restricts iframe capabilities — no scripts, forms, popups, same-origin access.
- **CORP/COEP/COOP**: Cross-Origin Resource/Embedder/Opener Policy headers — control resource embedding and cross-origin window access.
- **Site Isolation**: browsers put different sites in separate processes — prevents Spectre side channels and renderer exploits from accessing other sites' data.

## 14. Security Headers Reference

| Header | Purpose | Example |
|---|---|---|
| `Strict-Transport-Security` | Force HTTPS | `max-age=31536000; includeSubDomains; preload` |
| `Content-Security-Policy` | Restrict resource/script sources | See section 11.4 |
| `X-Content-Type-Options` | Prevent MIME sniffing | `nosniff` |
| `X-Frame-Options` | Prevent clickjacking | `DENY` or `SAMEORIGIN` |
| `Referrer-Policy` | Control referrer leakage | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Restrict browser features | `camera=(), microphone=(), geolocation=()` |
| `Cross-Origin-Opener-Policy` | Isolate window.opener | `same-origin` |
| `Cross-Origin-Embedder-Policy` | Require CORP for embedded resources | `require-corp` |
| `Cross-Origin-Resource-Policy` | Control cross-origin embedding | `same-origin` |

These headers are cheap to add and prevent entire vulnerability classes — `X-Content-Type-Options: nosniff` alone prevents MIME-sniffing XSS; `X-Frame-Options` prevents clickjacking.

## 15. Secure Development Lifecycle

### 15.1 Shift-left security

Security isn't a phase — it's continuous:

- **Design**: threat modeling, security requirements, architecture review.
- **Develop**: secure coding guidelines, input validation, output encoding, parameterized queries.
- **Test**: SAST (static analysis), DAST (dynamic scanning), penetration testing, dependency scanning.
- **Deploy**: security headers, TLS configuration, access controls, monitoring.
- **Operate**: incident response, vulnerability management, security updates.

### 15.2 Security testing types

- **SAST**: analyzes source code for vulnerabilities (Semgrep, SonarQube, CodeQL).
- **DAST**: scans running application (OWASP ZAP, Burp Suite).
- **IAST**: instruments application during testing (runtime analysis).
- **Penetration testing**: manual/expert testing simulating real attacks.
- **Dependency scanning**: checks for known-vulnerable packages (npm audit, Snyk).

### 15.3 Bug bounty and responsible disclosure

Many organizations run bug bounty programs (HackerOne, Bugcrowd) — paying researchers to find vulnerabilities. This crowdsources security testing and is more effective than internal testing alone for large attack surfaces.

## 16. Exercises and Further Reading

**Exercises.** (a) Given a login form, describe three CSRF defenses and their trade-offs. (b) Write a CSP header that allows scripts from `self` and `https://cdn.example.com` but blocks inline scripts and eval. (c) Explain why `SameSite=Lax` is better than `Strict` for most applications. (d) A stored XSS vulnerability exists in a comment field — describe the attack chain and three defenses. (e) Design a security header set for a banking application — which headers are critical and why?

**Further Reading.** OWASP Top 10 and Cheat Sheet Series are canonical; *The Web Application Hacker's Handbook* covers offensive techniques; MDN Web Security docs cover browser security model; RFC 6454 (Origin), RFC 6265 (Cookies), and W3C CSP spec are normative; PortSwigger Web Security Academy has free practical labs.

## 17. Modern Threats and Emerging Defenses

### 17.1 Supply chain attacks

The 2020 SolarWinds compromise and repeated npm package compromises (e.g., event-stream, ua-parser-js) showed that attackers target dependencies, not applications directly. A single malicious package can exfiltrate credentials from thousands of downstream applications. Defenses:

- **Minimal dependencies**: fewer packages = smaller attack surface.
- **Lock files + integrity checks**: `package-lock.json`, `npm ci` verify hashes.
- **Dependency review**: check package maintainers, download counts, and update frequency before adding.
- **SBOM**: generate a software bill of materials for audit and vulnerability tracking.
- **Private registries**: proxy npm/PyPI through a controlled registry that scans packages.

### 17.2 MFA fatigue and passkeys

MFA fatigue attacks bombard users with push notifications until they approve one — bypassing MFA entirely. Defenses: number-matching MFA (user must enter the number shown on screen), rate limiting push attempts, and phishing-resistant MFA (FIDO2/WebAuthn passkeys) which cryptographically bind authentication to the origin — a phishing site can't relay the credential.

### 17.3 Client-side security and privacy

Browser fingerprinting (canvas, fonts, WebGL) and tracking (third-party cookies, fingerprinting) are privacy threats. Defenses: privacy-preserving APIs (Privacy Sandbox proposals), fingerprinting resistance in browsers (Firefox's RFP, Safari's ITP), and user education.

### 17.4 AI-powered attacks

Deepfakes enable sophisticated phishing and fraud; LLM-powered tools automate vulnerability discovery and exploit generation. Defenses: deepfake detection, content provenance (C2PA), and security awareness training that covers AI-generated content. The attack surface keeps evolving; the defense must evolve with it — and the browser security model provides the foundation, but only if developers use it correctly — headers, validation, encoding, and authentication are all necessary, none sufficient alone.

## 18. Summary

Web security requires defense in depth: HTTPS everywhere, security headers, input validation, output encoding, secure authentication, and regular updates. The OWASP Top 10 covers the most critical risks; the browser security model (SOP, CORS, CSP) provides the foundation. Understanding web security means understanding that the web's openness requires constant vigilance — security is not a feature, it's a process.
