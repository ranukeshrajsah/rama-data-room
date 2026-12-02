---
id: cr-007
title: "Public Key Infrastructure and X.509 Certificates"
domain: cryptography
subdomain: pki
abstract: "Public key infrastructure: X.509 certificate structure and fields, certificate chains and trust anchors, certificate authorities and registration authorities, revocation mechanisms (CRL, OCSP, stapling), certificate transparency, and the operational challenges of PKI at internet scale."
keywords: [PKI, X.509, certificate, CA, certificate chain, revocation, OCSP, certificate transparency]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["RFC 5280 PKIX", "ITU-T X.509", "RFC 6962 certificate transparency", "Mozilla CA policy", "CA/Browser Forum baseline requirements"]
evidence_class: officially_specified
related: [cr-006, cr-008]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/07_pkix_certificates.md
document_type: document
last_reviewed: 2026-11-25
---

# Public Key Infrastructure (PKI)

PKI solves the key distribution problem: how does Alice know Bob's public key is really his? Certificates bind public keys to identities via trusted third parties — Certificate Authorities (CAs).

## 1. X.509 Certificate Structure

An X.509 certificate (RFC 5280) is a signed data structure containing:

- **Version**: v1/v2/v3 — v3 adds extensions.
- **Serial number**: unique identifier per CA.
- **Signature algorithm**: identifies signature scheme (SHA-256 with RSA, ECDSA-with-SHA256).
- **Issuer**: Distinguished Name of issuing CA.
- **Validity**: notBefore, notAfter — time bounds.
- **Subject**: Distinguished Name of entity (CN=example.com, O=Org, C=US).
- **Subject Public Key Info**: algorithm + public key.
- **Extensions** (v3): key usage, extended key usage, SAN (Subject Alternative Names — the actual domain names), basic constraints (CA:TRUE/FALSE), CRL distribution points, authority info access (OCSP URL).

## 2. Certificate Chains and Trust

```
Root CA → Intermediate CA → Leaf certificate
```

- **Root CA**: self-signed, trusted anchor — pre-installed in trust stores (OS/browser).
- **Intermediate CA**: signs leaf certs — kept offline for security; allows key compromise recovery without changing trust store.
- **Leaf certificate**: end-entity — server/client authentication.

**Chain validation**: verify each signature up to trusted root — path building, name constraints, policy constraints.

## 3. Certificate Authorities

- **Public CAs**: DigiCert, Let's Encrypt, Sectigo, GlobalSign — issue publicly trusted certs; governed by CA/Browser Forum baseline requirements.
- **Private CAs**: enterprise-internal — Microsoft AD CS, HashiCorp Vault PKI, step-ca — for internal services, device certs.
- **Let's Encrypt**: free, automated via ACME protocol — HTTPS adoption driver; 90-day certs force automation.
- **Web PKI**: browser/OS trust stores — Mozilla, Microsoft, Apple, Chrome Root Program — curated lists of trusted CAs.

## 4. Revocation

Certificates are valid until expiry — but keys get compromised. Revocation mechanisms:

- **CRL** (Certificate Revocation List): CA publishes list of revoked serial numbers — downloaded periodically; size/scalability issues.
- **OCSP** (Online Certificate Status Protocol): real-time query to CA — faster but adds latency, privacy concerns (CA sees who checks what).
- **OCSP stapling**: server staples OCSP response to handshake — eliminates client query, improves privacy/performance; must-staple extension enforces it.
- **CRLite/CRLSets**: compressed revocation filters — Firefox's approach.
- **Short-lived certs**: 24-48 hour certificates reduce need for revocation — emerging trend.

## 5. Certificate Transparency (CT)

Public append-only logs of issued certificates (RFC 6962):

- **Purpose**: detect mis-issued certificates — CAs must log all certs; monitors detect unauthorized issuance.
- **Mechanism**: Merkle tree logs, signed tree heads, gossip protocols for consistency.
- **Enforcement**: Chrome requires CT for all publicly trusted certs.
- **Notable catches**: DigiNotar breach (2011) — fraudulent Google certs detected via CT logs.

## 6. ACME Protocol

Automated Certificate Management Environment — Let's Encrypt's protocol:

- **Challenge-response**: prove domain control via HTTP-01, DNS-01, or TLS-ALPN-01 challenges.
- **Automation**: certbot, acme.sh, cert-manager — fully automated issuance/renewal.
- **Rate limits**: prevent abuse — 50 certs/domain/week.

## 7. PKI Failure Modes

- **CA compromise**: fraudulent cert issuance — DigiNotar (2011), Symantec distrust (2017-2018).
- **Validation failures**: domain validation bypass — researchers found ways to get certs for domains they didn't control.
- **Misissuance**: CA errors — CT logs now catch these.
- **Trust store bloat**: hundreds of trusted CAs — any can issue for any domain (the "too many trusted CAs" problem).

## 8. Modern Alternatives and Evolutions

- **DANE**: DNS-based Authentication of Named Entities — bind certs to DNS via TLSA records — bypasses CA system.
- **HPKP** (deprecated): HTTP Public Key Pinning — too dangerous, abandoned.
- **Let's Encrypt + automation**: short-lived certs + automation reducing PKI operational burden.
- **Post-quantum certificates**: hybrid certificates in transition — treatise 35/15.

## 9. Summary

PKI binds public keys to identities through certificate chains rooted in trusted CAs. X.509 certificates carry identity, key, validity, and policy extensions. Revocation via CRL/OCSP/stapling handles compromised keys; Certificate Transparency detects mis-issuance. The system works despite complexity — Web PKI secures the internet's HTTPS — but CA compromise and validation failures remain systemic risks. Automation (ACME) and short-lived certificates are reducing operational burden.

## 10. X.509 Certificate Fields in Detail

### 10.1 Distinguished Names and SANs

The certificate's Subject field contains a **Distinguished Name (DN)** — a sequence of attribute-value pairs like C=US, O=Example Corp, CN=www.example.com. However, modern certificates rely on the **Subject Alternative Name (SAN)** extension, which lists the actual DNS names, IP addresses, or email addresses the certificate is valid for. Browsers ignore the CN field and use only SANs — a change made because CN was ambiguous and poorly validated.

SAN entries can include:
- **dNSName**: domain names (e.g., example.com, *.example.com for wildcards).
- **iPAddress**: IP addresses in binary form.
- **rfc822Name**: email addresses.
- **uniformResourceIdentifier**: URIs.
- **otherName**: custom OID-based names.

Wildcard certificates (*.example.com) match one level of subdomain — they don't match example.com itself or a.b.example.com. This limitation forces organizations to either enumerate subdomains or use multiple wildcard levels (which are increasingly restricted by CA policy).

### 10.2 Key Usage and Extended Key Usage

**Key Usage** extension constrains what the key can be used for:
- digitalSignature: sign data (not certificates).
- keyEncipherment: RSA key transport encryption.
- keyAgreement: DH/ECDH key agreement.
- keyCertSign: sign certificates (CA certificates only).
- cRLSign: sign CRLs.
- encipherOnly/decipherOnly: modifiers for keyAgreement.

**Extended Key Usage (EKU)** further constrains the certificate's purpose:
- serverAuth: TLS server authentication.
- clientAuth: TLS client authentication.
- codeSigning: code signing certificates.
- emailProtection: S/MIME.
- timeStamping: timestamp authorities.
- OCSPSigning: OCSP responder certificates.

These constraints prevent certificate misuse — a code-signing certificate cannot be used for TLS server authentication, and a CA certificate cannot be used for end-entity authentication.

### 10.3 Basic Constraints and Path Length

The **Basic Constraints** extension distinguishes CA certificates from end-entity certificates:

- CA:TRUE — this certificate can sign other certificates.
- CA:FALSE — end-entity certificate.
- pathLenConstraint: maximum number of intermediate CA certificates below this CA — prevents overly deep chains.

A certificate with CA:TRUE and pathLenConstraint=0 can sign end-entity certificates but not other CA certificates — this is the "issuing CA" pattern. A root CA typically has CA:TRUE with no path length constraint (can sign intermediates which can sign further intermediates).

## 11. Certificate Chain Validation Algorithm

### 11.1 The Validation Process

Chain validation is more complex than "verify signatures up to root":

1. **Build the chain**: start from the leaf certificate, find the issuer by matching Issuer DN to Subject DN of candidate issuers, repeat until reaching a self-signed root or a trusted certificate.
2. **Verify signatures**: each certificate's signature must verify under the issuer's public key.
3. **Check validity period**: current time must be within notBefore and notAfter for every certificate in the chain.
4. **Check revocation**: each certificate must not be revoked (via CRL or OCSP).
5. **Check name constraints**: if any CA in the chain has name constraints, the leaf's SANs must fall within the permitted namespaces.
6. **Check policy constraints**: certificate policies must be consistent — a CA can require specific policies in subordinate certificates.
7. **Check key usage**: each certificate's key usage must permit the operation being performed.
8. **Check EKU**: the leaf certificate's EKU must include the required purpose (e.g., serverAuth for TLS).

### 11.2 Trust Anchors and Path Building

A **trust anchor** is a certificate explicitly trusted by the relying party — typically a root CA in the trust store. The trust anchor need not be self-signed (though most roots are). Path building can be complex when multiple issuers exist or when cross-certification is used — different trust stores may build different valid paths to the same leaf.

**Cross-certification** allows two PKI hierarchies to trust each other's certificates — common in enterprise mergers or government PKIs. The bridge CA pattern uses a central CA that cross-certifies with multiple roots, simplifying trust management.

## 12. Revocation Mechanisms in Detail

### 12.1 CRL (Certificate Revocation List)

A CRL is a signed list of revoked certificate serial numbers, published by the CA at a URL specified in the certificate's CRL Distribution Points extension.

**CRL structure**: version, signature algorithm, issuer, thisUpdate/nextUpdate times, list of revoked certificates (serial number, revocation date, reason code), CRL extensions (authority key identifier, delta CRL indicator).

**Problems**:
- **Size**: large CAs have CRLs with millions of entries — downloading is expensive.
- **Freshness**: CRLs are updated periodically (daily or hourly) — a revoked certificate may remain valid until the next CRL.
- **Privacy**: downloading a CRL reveals which CA issued your certificate — minor privacy leak.

**Delta CRLs**: incremental updates that list only changes since the last full CRL — reduces bandwidth.

### 12.2 OCSP (Online Certificate Status Protocol)

OCSP provides real-time revocation checking: the client sends a request with the certificate's serial number and issuer to the OCSP responder, which returns a signed response indicating good, revoked, or unknown.

**OCSP request**: CertID (hash of issuer name + issuer key + serial number).
**OCSP response**: responseStatus (successful, malformed, internal error, tryLater, sigRequired), responseBytes (BasicOCSPResponse with cert status, thisUpdate, nextUpdate, signature).

**Problems**:
- **Privacy**: the OCSP responder sees which certificates are being checked — reveals browsing patterns.
- **Availability**: if the responder is down, validation fails (unless soft-fail is configured).
- **Latency**: adds a network round-trip to certificate validation.

### 12.3 OCSP Stapling

OCSP stapling allows the server to include the OCSP response in the TLS handshake — the client doesn't need to query the responder directly. This improves privacy (the CA doesn't see the client's IP) and performance (no extra round-trip).

**Must-staple extension**: a certificate can require stapling — clients must reject connections without a stapled response. This prevents attackers from stripping the stapled response to bypass revocation checking.

**OCSP Must-Staple problems**: if the OCSP responder is down, clients cannot connect — availability dependency on the responder. Let's Encrypt provides OCSP stapling but has experienced outages.

### 12.4 CRLite and Compressed Revocation

Firefox's CRLite uses compressed revocation filters — a Bloom filter or similar data structure that allows efficient "is this certificate revoked?" queries without downloading the full CRL. This reduces bandwidth while maintaining revocation checking.

**Let's Encrypt's approach**: short-lived certificates (90 days) reduce the need for revocation — a compromised key is only valid for a short period. Combined with OCSP stapling, this provides reasonable security without the overhead of traditional revocation.

## 13. Certificate Transparency in Detail

### 13.1 The CT Log Structure

CT logs are append-only Merkle trees of certificates. Each log entry contains:
- The certificate (or precertificate).
- A timestamp.
- The log's signature on the entry.

The Merkle tree structure allows efficient proofs: a **Signed Certificate Timestamp (SCT)** proves a certificate is in the log, and a **consistency proof** proves the log hasn't been tampered with.

### 13.2 SCT Delivery

CAs must deliver SCTs to certificate subscribers. Three delivery methods:
- **X.509 extension**: SCTs embedded in the certificate itself.
- **TLS extension**: SCTs delivered during the TLS handshake (OCSP stapling-like).
- **DNS**: SCTs published in DNS records.

Browsers require at least two SCTs from different logs for publicly trusted certificates.

### 13.3 Gossip Protocols

CT's security relies on **gossip protocols** — monitors exchange signed tree heads (STHs) to detect log equivocation (a log signing two different tree heads for the same tree size). If a log equivocates, monitors can prove it and the log is distrusted.

**Sunlight** (RFC 6962bis) standardizes the gossip protocol — monitors periodically exchange STHs and check consistency.

### 13.4 Notable CT Detections

- **DigiNotar (2011)**: fraudulent Google certificates detected via CT logs — led to DigiNotar's bankruptcy.
- **Symantec misissuance**: hundreds of misissued certificates detected — led to Symantec's distrust by browsers (2017-2018).
- **Various domain validation bypasses**: researchers used CT logs to discover certificates issued for domains they didn't control.

## 14. ACME Protocol in Detail

### 14.1 Challenge Types

ACME supports three challenge types for domain validation:

- **HTTP-01**: the CA requests a file at http://domain/.well-known/acme-challenge/token — the client must serve the token. Proves HTTP control of the domain.
- **DNS-01**: the CA requests a TXT record at _acme-challenge.domain — the client must publish the token. Proves DNS control — works for wildcard certificates and non-HTTP services.
- **TLS-ALPN-01**: the CA requests a TLS connection with a special ALPN protocol — the client must present a certificate containing the token. Proves TLS control without HTTP.

### 14.2 ACME Protocol Flow

1. **Account creation**: client creates an account with the CA (public key + contact info).
2. **Order**: client requests a certificate for specific domains.
3. **Challenge**: CA issues challenges for each domain — client must complete all challenges.
4. **Validation**: CA validates the challenges — checks the HTTP file, DNS record, or TLS certificate.
5. **Issuance**: CA issues the certificate — client downloads and installs it.
6. **Renewal**: repeat the process before expiry — automated via certbot, acme.sh, cert-manager.

### 14.3 Rate Limits and Abuse Prevention

ACME CAs impose rate limits to prevent abuse:
- **Certificates per domain**: typically 50/week (Let's Encrypt).
- **Failed validation attempts**: limited retries per domain per hour.
- **New orders per account**: limited to prevent mass issuance.

These limits balance automation convenience with abuse prevention — a compromised ACME account cannot issue unlimited certificates.

## 15. Enterprise and Private PKI

### 15.1 Active Directory Certificate Services (AD CS)

Microsoft's AD CS is the dominant enterprise PKI — integrates with Active Directory for identity management. Certificates are issued to domain-joined machines and users for:
- Smart card logon.
- Code signing.
- Document encryption (EFS).
- Wireless authentication (802.1X).

AD CS vulnerabilities have been exploited in attacks (e.g., PetitPotam + ESC1/ESC8 chains) — misconfigured certificate templates allow privilege escalation.

### 15.2 Private CA Software

- **HashiCorp Vault PKI**: cloud-native PKI — dynamic secrets, short-lived certificates, ACME support.
- **step-ca**: Let's Encrypt's open-source CA — simple, secure, ACME-compatible.
- **Smallstep**: commercial step-ca with advanced features.
- **EJBCA**: enterprise CA — supports complex policies, HSM integration.

### 15.3 Device Identity PKI

IoT devices need certificates for mutual TLS authentication. Challenges:
- **Provisioning**: how does a device get its initial certificate? (Factory-installed, enrollment protocols like EST/SCEP, or manufacturer CAs.)
- **Lifecycle**: device certificates need renewal — automated enrollment or short-lived certs.
- **Revocation**: compromised devices must be revoked — CRL/OCSP at scale.

## 16. DANE and DNS-Based Authentication

### 16.1 DANE (DNS-based Authentication of Named Entities)

DANE binds TLS certificates to DNS records via TLSA records — bypassing the CA system entirely:

TLSA record format: _443._tcp.example.com TLSA 3 1 1 <hash of certificate>

Usage fields:
- **Certificate usage**: 0 (PKIX-validated), 1 (trust anchor), 2 (domain-issued), 3 (domain-issued, no validation).
- **Selector**: 0 (full certificate), 1 (public key).
- **Matching type**: 0 (exact match), 1 (SHA-256 hash), 2 (SHA-512 hash).

DANE requires DNSSEC — the DNS records must be signed to prevent tampering. This provides an alternative trust model: trust DNSSEC-signed DNS records instead of CA certificates.

### 16.2 DANE Adoption Challenges

- **DNSSEC deployment**: DANE requires DNSSEC, which has limited adoption (~5% of domains).
- **CA coexistence**: DANE and PKI can conflict — protocols must define which takes precedence.
- **Operational complexity**: managing TLSA records is more complex than CA certificates for most organizations.

## 17. Exercises

1. Parse an X.509 certificate and identify all fields: version, serial, signature algorithm, issuer, validity, subject, public key, extensions. Explain the purpose of each.
2. Design a certificate chain for a three-level hierarchy: root CA → intermediate CA → leaf certificate. Specify the key usage, basic constraints, and EKU for each level.
3. Compare CRL, OCSP, and OCSP stapling for revocation checking: which provides the best privacy? Which has the lowest latency? Which is most scalable?
4. Explain how Certificate Transparency detects mis-issued certificates. What is the role of gossip protocols in CT security?
5. Design an ACME-based certificate renewal system for a fleet of 10,000 servers: specify the challenge type, renewal schedule, and failure handling.
6. A CA's private key is compromised. What certificates must be revoked? How do clients learn about the revocation? What is the maximum window of vulnerability?
7. Compare Web PKI (CA-based) and DANE (DNSSEC-based) trust models: which is more secure? Which is more deployable? What are the operational trade-offs?

## 18. Further Reading

- RFC 5280 — PKIX certificate and CRL profile.
- RFC 6962 — Certificate Transparency.
- RFC 8555 — ACME protocol.
- RFC 6698 — DANE TLSA record format.
- CA/Browser Forum Baseline Requirements — Web PKI governance.
- Aumasson, *Serious Cryptography* — accessible PKI overview.

## 19. Additional Depth: Certificate Policies, Name Constraints, and PQC Transition

### 19.1 Certificate Policies and Policy Constraints

The **Certificate Policies** extension declares the policies under which a certificate was issued — e.g., a policy OID identifying the CA's certification practice statement (CPS). Policy constraints allow a CA to require specific policies in subordinate certificates:

- **requireExplicitPolicy**: the certificate must contain at least one policy.
- **inhibitPolicyMapping**: prevents policy mapping between domains.
- **policyConstraints**: requires specific policies in the certificate chain.

These are rarely used in Web PKI but important in government and regulated-industry PKIs where certificate policies carry legal significance.

### 19.2 Name Constraints

Name constraints restrict the namespace a CA can issue certificates for:

- **Permitted subtrees**: the CA can only issue certificates for names within these subtrees (e.g., example.com and *.example.com).
- **Excluded subtrees**: the CA cannot issue certificates for names within these subtrees (e.g., admin.example.com).

Name constraints are powerful but rarely deployed — they require careful configuration and can break certificate chains if misconfigured. They're used in some enterprise PKIs to prevent subordinate CAs from issuing certificates outside their authorized namespace.

### 19.3 Post-Quantum Certificate Transition

Quantum computers threaten RSA and ECDSA signatures used in certificates. The transition strategy:

- **Hybrid certificates**: contain both classical and post-quantum public keys/signatures — if either survives, the certificate is secure. Currently deployed in some TLS implementations.
- **Algorithm agility**: certificates specify signature algorithms — clients must support multiple algorithms during transition.
- **Larger keys/signatures**: post-quantum signatures are much larger (ML-DSA ~2-3 KB vs. ECDSA ~64 bytes) — certificate sizes increase, impacting TLS handshake performance.
- **Certificate format changes**: X.509 may need extensions for post-quantum keys — the IETF is working on standards (e.g., draft-ietf-lamps-pq-composite-sigs).

The transition will take years — classical certificates remain secure until quantum computers can break RSA/ECDSA at scale, which is estimated to be 10-20 years away for cryptographically relevant quantum computers.
