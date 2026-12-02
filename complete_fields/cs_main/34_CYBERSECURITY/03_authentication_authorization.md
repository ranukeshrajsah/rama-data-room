---
id: cs-003
title: "Authentication, Authorization, and Access Control"
domain: cybersecurity
subdomain: access_control
abstract: "The three pillars of access management: authentication factors and protocols (passwords, MFA, WebAuthn), authorization models (RBAC, ABAC, ReBAC, capability-based), session management, OAuth 2.0/OIDC flows, and the practical implementation of secure access control."
keywords: [authentication, MFA, WebAuthn, RBAC, ABAC, OAuth, OIDC, session management, access control]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["NIST SP 800-63B digital identity", "OAuth 2.0 RFC 6749", "OpenID Connect Core", "WebAuthn spec (W3C)", "Ferraiolo & Kuhn RBAC 1992"]
evidence_class: officially_specified
related: [cs-001, cs-004]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/03_authentication_authorization.md
document_type: document
last_reviewed: 2026-11-25
---

# Authentication, Authorization, and Access Control

Access control answers three questions: **who are you** (authentication), **what can you do** (authorization), and **how is that enforced** (access control mechanisms). Confusing these is a common source of vulnerabilities.

## 1. Authentication

### 1.1 Factors

Something you **know** (password, PIN), **have** (token, phone), or **are** (biometric). Multi-factor authentication (MFA) requires ≥2 different factor types — significantly raises attack cost.

### 1.2 Passwords

- **Storage**: never plaintext; salted + slow hash (bcrypt, Argon2id, scrypt, PBKDF2). NIST 800-63B recommends Argon2id or PBKDF2 with appropriate parameters.
- **Policies**: length > complexity (NIST dropped periodic forced rotation — it encourages weak patterns); breach corpus screening; no security questions (they're just weak passwords).
- **Attacks**: brute force, dictionary, credential stuffing (reusing breached passwords), phishing, keylogging.

### 1.3 Modern authentication

- **TOTP/HOTP**: time-based one-time passwords (RFC 6238) — better than SMS (SIM-swap vulnerable) but phishable.
- **Push notifications**: convenient but vulnerable to MFA fatigue/push bombing.
- **FIDO2/WebAuthn**: phishing-resistant — cryptographic challenge-response bound to origin; hardware keys (YubiKey) or platform authenticators (Touch ID, Windows Hello). The modern standard for high-assurance auth.
- **Biometrics**: fingerprint, face — convenient but irrevocable if compromised; used as unlock factors, not sole auth.

### 1.4 Federated authentication

- **OAuth 2.0**: authorization framework — delegates access without sharing passwords. Grant types: authorization code (with PKCE for public clients), client credentials (service-to-service), device flow (TVs/IoT), implicit (deprecated).
- **OpenID Connect (OIDC)**: authentication layer on OAuth — ID tokens (JWT) carry identity claims; standard for SSO.
- **SAML**: XML-based enterprise SSO — older but still widespread in enterprise.

## 2. Authorization Models

### 2.1 RBAC (Role-Based Access Control)

Users assigned roles; roles assigned permissions. Simple, auditable, scalable — enterprise standard. Variants: hierarchical RBAC (role inheritance), constrained RBAC (separation of duties).

Example: "Editor" role can create/edit content but not delete; "Admin" can do everything.

### 2.2 ABAC (Attribute-Based Access Control)

Policies evaluate attributes: user attributes (department, clearance), resource attributes (classification, owner), environment (time, location, device). XACML is the standard language.

Example: "Allow access if user.department == resource.department AND user.clearance >= resource.classification AND time within business hours."

More flexible than RBAC but harder to audit and reason about — policy explosion risk.

### 2.3 ReBAC (Relationship-Based)

Google's Zanzibar model: permissions derived from relationship tuples — "Alice is editor of Document X". Powers Google Drive, GitHub, Slack. Scales to billions of tuples; requires specialized infrastructure.

### 2.4 Capability-based security

Unforgeable tokens grant specific permissions — object-capability languages (E, Cap'n Proto), macaroons (Google's decentralized caveats). Elegant but requires programming-language or protocol-level support; rare in mainstream systems.

### 2.5 ACLs and DAC/MAC

- **ACLs**: per-resource lists of allowed principals — simple but hard to manage at scale.
- **DAC** (Discretionary): owners control access — Windows file permissions default.
- **MAC** (Mandatory): system-enforced labels — military multilevel security (Bell-LaPadula no-read-up/no-write-down).

## 3. Session Management

After authentication, sessions maintain state:

- **Session tokens**: cryptographically random, stored in cookies (HttpOnly, Secure, SameSite) or memory — never in URLs.
- **Session fixation/hijacking**: regenerate token on login, bind to IP/user-agent where feasible, timeout on inactivity.
- **Token lifetimes**: access tokens short-lived (minutes), refresh tokens longer with rotation — limits exposure window.
- **Concurrent sessions**: allow multiple but provide visibility/revocation — "log out other sessions" feature.

## 4. Implementation Pitfalls

- **Authentication ≠ authorization**: verifying identity doesn't grant permissions — check authorization on every request (complete mediation).
- **IDOR/BOLA**: Insecure Direct Object References — authenticated user accesses others' resources by changing IDs (e.g., /api/users/123 → /api/users/456). OWASP API Top 10 #1.
- **Privilege escalation**: horizontal (access peer's data) and vertical (gain admin) — enforce server-side, never trust client claims.
- **JWT pitfalls**: algorithm confusion (RS256→HS256), missing audience/expiry validation, sensitive data in tokens (they're readable).
- **Default deny**: start with no permissions, grant explicitly — fail-safe defaults.

## 5. Practical Architecture

Modern systems: Identity Provider (IdP — Okta, Entra ID, Auth0, Keycloak) handles authentication; Policy Decision Point (PDP) evaluates authorization; Policy Enforcement Point (PEP) enforces at resource. Centralized auth reduces duplication but creates single points of failure and high-value targets.

## 6. Summary

Authentication verifies identity through factors (passwords, MFA, WebAuthn, federation). Authorization determines permissions through models (RBAC, ABAC, ReBAC, capabilities). Sessions bridge the two, maintaining state securely. Implementation pitfalls — IDOR, privilege escalation, token misuse — are where most access control vulnerabilities live; server-side enforcement and default-deny are the defenses.

## 7. Password Storage: A Worked Derivation

Why are salted, slow hashes the standard? Work through the attacker's math.

**The attacker's problem**: given a stolen database of password hashes, recover plaintext passwords. Two attacker strategies:

1. **Precomputation**: rainbow tables map hashes→passwords. Defeated by *salting* — each password gets a unique random salt, so identical passwords produce different hashes and precomputed tables are useless.
2. **Brute force / dictionary**: try candidate passwords, hash each, compare. Defeated by *slow hashing* — make each guess expensive.

**Fast hash (SHA-256)**: ~10⁹ hashes/second on a GPU. A 10-character password with 62-char alphabet has ~59.5 bits of entropy; at 10⁹ guesses/sec, exhaustive search takes ~2^59.5 / 10⁹ ≈ 24 days — feasible for a motivated attacker with a GPU cluster.

**Slow hash (bcrypt cost 12)**: ~10³ hashes/second per core. Same password space takes ~24,000 days per core — centuries on realistic hardware. Argon2id adds memory-hardness: it requires large memory per hash, defeating GPU/ASIC parallelism that makes fast-hash brute force cheap.

**PBKDF2** (NIST-approved): iterated HMAC — 600,000 iterations is the current OWASP/NIST recommendation for SHA-256. The iteration count is the "cost factor" analogous to bcrypt's work factor.

**Key derivation vs. password storage**: KDFs like PBKDF2/Argon2id serve double duty — deriving encryption keys from passphrases (where you *want* deterministic output) and verifying passwords (where you store salt+hash and compare). Never store plaintext or unsalted fast hashes.

**Practical parameters** (OWASP Password Storage Cheat Sheet, 2023):

| Algorithm | Parameter | Recommended |
|---|---|---|
| Argon2id | memory / iterations / parallelism | 19 MiB / 2 / 1 (or per RFC 9106) |
| bcrypt | cost factor | ≥12 (aim 13+ for high-value) |
| scrypt | N / r / p | N=2^17, r=8, p=1 |
| PBKDF2-HMAC-SHA256 | iterations | ≥600,000 |

## 8. Session Management Deep Dive

Sessions are the practical bridge between authentication (once) and authorization (every request). The security properties required:

- **Unpredictability**: session tokens must be cryptographically random — ≥128 bits of entropy. Sequential IDs or timestamp-based tokens are trivially guessable.
- **Binding**: token should be bound to the authenticated context. Options: IP binding (breaks mobile users behind CGNAT), user-agent binding (weak, spoofable), or device fingerprinting (privacy concerns). Most production systems rely on short lifetimes + TLS instead of strict binding.
- **Transport security**: `Secure` flag (HTTPS only), `HttpOnly` (not accessible to JavaScript — mitigates XSS token theft), `SameSite=Strict` or `Lax` (mitigates CSRF).
- **Lifecycle**: regenerate token on privilege change (login, role change, password reset) to prevent session fixation; expire on inactivity (typical: 15–30 min) and absolute lifetime (8–24h); provide "log out all sessions" for compromise response.
- **Server-side state**: opaque tokens stored server-side allow instant revocation; JWTs are self-contained and stateless but require short expiry or a revocation list for timely invalidation.

**Session fixation attack**: attacker obtains a valid session ID (e.g., by tricking user into clicking a link with a known session ID), then waits for the user to authenticate — the attacker's known ID is now bound to the victim's authenticated session. Fix: regenerate the session token at login.

**Session hijacking**: attacker steals the token — via XSS (if not HttpOnly), network sniffing (if not TLS/Secure), or malware. Defenses: HttpOnly+Secure+SameSite, TLS, short lifetimes, anomaly detection on token use.

## 9. Authorization Model Comparison

Choosing an authorization model is an architectural decision with long-term consequences:

| Model | Strengths | Weaknesses | Best for |
|---|---|---|---|
| **ACL** | Simple, per-resource granularity | Doesn't scale; hard to audit globally | Filesystems, small systems |
| **RBAC** | Simple to understand/audit; role hierarchy | Role explosion; can't express context | Enterprise apps, admin functions |
| **ABAC** | Expressive — any attribute; fine-grained | Complex policies; hard to reason about; policy explosion | Dynamic/contextual access (time, location, risk) |
| **ReBAC** | Relationship-based; scales to billions of tuples; matches mental model of sharing | Requires specialized infra (Zanzibar); eventual consistency | Google Drive, GitHub, Slack, Figma |
| **Capability** | Unforgeable, least privilege by construction | Requires language/protocol support; revocation is hard | OS kernels, distributed systems, macro systems |
| **DAC/MAC** | OS-level enforcement; MAC for high-security | MAC complexity; DAC too permissive | File systems, military/regulated environments |

**Hybrid reality**: most production systems combine models — RBAC for coarse-grained roles, ABAC for contextual policies (e.g., "admins can access during business hours from managed devices"), ReBAC for resource-level sharing (document permissions). The key is a centralized policy decision point so rules aren't scattered across services.

## 10. OAuth 2.0 and OIDC Flows in Detail

OAuth 2.0 is an *authorization* framework — it delegates access without sharing passwords. OpenID Connect adds *authentication* on top via ID tokens.

**Authorization Code + PKCE** (the modern standard for web and mobile):

1. Client generates `code_verifier` (random 43–128 chars) and `code_challenge` = BASE64URL(SHA256(verifier)).
2. Client redirects user to authorization server with `client_id`, `redirect_uri`, `scope`, `state`, `code_challenge`, `code_challenge_method=S256`.
3. User authenticates and consents; server redirects back with `code` and `state`.
4. Client exchanges `code` + `code_verifier` at token endpoint for `access_token` (and optionally `id_token`, `refresh_token`).

PKCE prevents authorization-code interception attacks — even if an attacker steals the code, they can't exchange it without the verifier. Required for public clients (mobile, SPA) per OAuth 2.1 draft.

**Client Credentials** (service-to-service): client authenticates directly with `client_id` + `client_secret` (or mTLS/private_key_jwt), receives access token — no user involved.

**Device Authorization Grant** (TVs, CLI tools): device shows code, user authorizes on another device, device polls for token — solves input-constrained devices.

**Common OAuth vulnerabilities**:

- **Redirect URI manipulation**: attacker registers `https://evil.com` as redirect — mitigated by exact-match redirect URI validation.
- **State parameter missing**: CSRF on OAuth flow — `state` must be random and validated.
- **Token leakage**: tokens in URLs get logged in browser history/referer headers — use Authorization header or secure cookies.
- **Scope creep**: requesting broader scopes than needed — request minimum scopes.
- **Implicit flow**: deprecated — access tokens in URL fragments leak via browser history.

## 11. Implementation Checklist

A practical checklist for secure access control implementation:

**Authentication**:
- [ ] Passwords: Argon2id/bcrypt with current parameters, breached-password screening, no composition rules beyond length.
- [ ] MFA: phishing-resistant (FIDO2/WebAuthn) for high-value accounts; TOTP as fallback; avoid SMS.
- [ ] Session tokens: ≥128-bit random, Secure+HttpOnly+SameSite, regenerate on login, expire appropriately.
- [ ] Rate limiting on login/registration/reset endpoints.
- [ ] Account lockout or progressive delay (but avoid trivial DoS via lockout).

**Authorization**:
- [ ] Server-side enforcement on every request — never trust client-side checks.
- [ ] Object-level authorization (BOLA prevention) — verify the authenticated user owns/can access the specific resource.
- [ ] Default deny — start with no permissions, grant explicitly.
- [ ] Separation of duties for sensitive operations.
- [ ] Audit logging of authorization decisions for sensitive actions.

**Federation**:
- [ ] OAuth: authorization code + PKCE, exact redirect URI matching, minimal scopes.
- [ ] OIDC: validate `iss`, `aud`, `exp`, `nonce`; use JWKS for signature verification.
- [ ] JWT: pin algorithms (don't allow `none` or algorithm confusion), validate all claims.

## 12. Exercises

1. **Password hashing**: Given bcrypt cost 12 at ~250ms per hash on a modern CPU, estimate the time to exhaust a 8-character lowercase password space (26^8 ≈ 2×10^11) on a single core vs. a 1000-core cluster.
2. **Authorization design**: Design an authorization model for a multi-tenant SaaS where tenants have admins, editors, viewers, and guests. Which model(s) fit? Draw the role/permission matrix.
3. **OAuth flow trace**: Trace a complete authorization-code+PKCE flow for a mobile app. Identify where each security property (confidentiality of code, integrity of state, authentication of client) is enforced.
4. **Session analysis**: Your app uses JWT access tokens (15-min expiry) + refresh tokens (30-day). An attacker steals a refresh token. What can they do? What mitigations reduce the blast radius?
5. **IDOR hunt**: Given an API with endpoints `/api/users/{id}/profile`, `/api/orders/{id}`, `/api/files/{id}/download` — describe how you'd test for BOLA and what server-side checks prevent it.

## 13. Further Reading

- NIST SP 800-63B-4, *Digital Identity Guidelines* — authentication assurance levels (AAL1/2/3), password requirements.
- RFC 6749 (OAuth 2.0), RFC 7636 (PKCE), OpenID Connect Core 1.0.
- W3C WebAuthn Level 2 — the phishing-resistant authentication standard.
- Ferraiolo & Kuhn, "Role-Based Access Controls" (1992) — RBAC foundations.
- Google Zanzibar paper — relationship-based authorization at scale.
- OWASP Authentication Cheat Sheet and Authorization Cheat Sheet.

## 14. Authentication Assurance Levels (NIST 800-63)

NIST defines three Authentication Assurance Levels (AALs) that map identity proofing + authentication strength to risk:

| AAL | Requirements | Use case |
|---|---|---|
| **AAL1** | Single-factor or multi-factor with any authenticator | Low-risk: forum accounts, content access |
| **AAL2** | Two distinct factors (or phishing-resistant single factor) | Standard enterprise: email, SaaS apps |
| **AAL3** | Hardware-based authenticator + verifier impersonation resistance | High-risk: government, finance, healthcare admin |

**AAL3 specifics**: requires hardware cryptographic authenticator (FIDO2 security key, PIV card), verifier impersonation resistance (phishing-resistant protocol like WebAuthn), and hardware-based verifier. Used for accessing Controlled Unclassified Information (CUI) in US federal systems.

**Risk-based authentication**: dynamically adjust AAL based on context — login from new device/country/AS triggers step-up authentication (additional factor or re-auth). Continuous evaluation replaces static "always AAL2" with adaptive "AAL2 normally, AAL3 for sensitive operations."

## 15. Authorization Edge Cases and Patterns

**Time-based access**: "Access allowed 9am–5pm weekdays" — ABAC handles this naturally; RBAC requires role variants or temporal constraints.

**Location-based access**: "VPN required for admin access" or "block access from embargoed countries" — environmental attributes in ABAC.

**Device-based access**: "Managed devices only for sensitive data" — device posture (MDM enrollment, OS patch level, disk encryption) as authorization attribute.

**Delegation**: "Alice can act on behalf of Bob" — OAuth `act_as` claim, SAML delegation, or capability delegation. Common in enterprise (executives delegate to assistants).

**Break-glass access**: emergency admin access when normal auth fails — sealed credentials, dual-control activation, extensive logging, mandatory post-incident review.

**Service-to-service authorization**: mTLS with SPIFFE IDs, OAuth client credentials with scoped tokens, or capability tokens — machine identities need the same rigor as human auth.

## 16. Token Security Deep Dive

**JWT structure**: `header.payload.signature` — base64url-encoded JSON. Header specifies algorithm; payload contains claims (iss, sub, aud, exp, iat, custom); signature proves integrity.

**JWT vulnerabilities**:
- **Algorithm confusion**: server accepts both RS256 (asymmetric) and HS256 (symmetric). Attacker changes `alg` to HS256 and signs with public key as HMAC secret → forged tokens. Fix: pin algorithm, reject `none`.
- **Missing validation**: not checking `exp`, `aud`, `iss` → expired/wrong-audience tokens accepted. Fix: validate all claims.
- **Sensitive data in payload**: JWT is base64, not encrypted — anyone can read claims. Never put passwords, PII, or secrets in tokens.
- **Key management**: weak secrets, exposed private keys → token forgery. Use strong secrets (≥256 bits), rotate keys, store in HSM/KMS.

**Token storage**:
- **localStorage**: accessible to JavaScript → XSS can steal tokens. Avoid for sensitive apps.
- **HttpOnly cookies**: not accessible to JavaScript → XSS can't steal directly, but CSRF risk (mitigate with SameSite).
- **Memory only**: most secure but lost on page refresh — requires re-auth or silent refresh.

**Refresh token rotation**: each use of refresh token issues new refresh token, invalidates old — detects token theft (old token reuse = compromise signal).

## 17. Common Authentication Anti-Patterns

- **Security questions**: "mother's maiden name" — just weak passwords with public answers. Phishing, social media, data breaches expose answers.
- **Password hints**: "your pet's name" — same problem.
- **SMS 2FA**: SIM-swap attacks, SS7 interception, phishing. Better than nothing, worse than TOTP/WebAuthn.
- **"Remember me" tokens**: long-lived tokens that bypass auth — if stolen, persistent access. Use short-lived + refresh instead.
- **Client-side auth checks**: JavaScript validates password before sending — attacker bypasses client entirely. Always validate server-side.
- **Hardcoded credentials**: API keys, service passwords in source code — leaked via git, decompilation. Use secrets management.
- **Shared accounts**: multiple users share one login — no accountability, can't revoke individually. Each user needs unique identity.

## 18. Exercises (Continued)

6. **AAL mapping**: Your healthcare app handles patient records (high sensitivity) and appointment scheduling (lower sensitivity). What AAL for each? What step-up triggers?
7. **JWT analysis**: Decode this JWT (it's a training example): `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c` — what claims are present? What's missing for production use?
8. **Delegation design**: Design a delegation system where a manager can approve expenses on behalf of their team. What authorization model fits? How do you audit who actually approved?
9. **Token theft response**: Your SIEM detects a refresh token being used from two different IPs simultaneously. What's your incident response? How do you revoke without disrupting legitimate user?
10. **Anti-pattern audit**: Find three authentication anti-patterns in a real application you use. What are the risks? How would you fix them?

## 19. Federated Identity Patterns

Federation extends trust across organizational boundaries — understanding patterns prevents misuse.

**Hub-and-spoke**: central IdP federates to multiple service providers — user authenticates once at hub, accesses all spokes. Common in enterprise (Okta → Slack, GitHub, AWS).

**Mesh federation**: multiple IdPs trust each other pairwise — complex but flexible for B2B partnerships.

**Identity brokering**: broker translates between protocols — SAML IdP front-end, OIDC back-end. Needed when apps support different protocols.

**Home realm discovery**: determine which IdP to use based on email domain — `user@company.com` → company IdP, `user@gmail.com` → Google. Common in multi-tenant SaaS.

**Attribute release policies**: control what user attributes are shared with relying parties — minimize data exposure. "Need-to-know" applies to identity attributes too.

**Trust framework governance**: InCommon, Kantara — legal/operational frameworks governing federation trust. Federation isn't just technical — it's contractual and procedural.
