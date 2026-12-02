---
id: net-012
title: "HTTPS and TLS: Securing the Web — Handshakes, Certificates, and TLS 1.3"
domain: computer_networks
subdomain: security
abstract: "Transport Layer Security: the record protocol, handshake protocol, certificate chains and PKI, cipher suites, TLS 1.3's redesign (RFC 8446), Perfect Forward Secrecy, certificate validation, and HTTPS deployment realities including HSTS and certificate transparency."
keywords: [TLS, SSL, HTTPS, RFC 8446, certificate, PKI, handshake, cipher suite, HSTS, certificate transparency, forward secrecy]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["RFC 8446, The Transport Layer Security (TLS) Protocol Version 1.3", "RFC 5280, Internet X.509 Public Key Infrastructure — Certificate and CRL Profile", "RFC 6797, HTTP Strict Transport Security (HSTS)", "RFC 6962, Certificate Transparency", "Rescorla, 'The Transport Layer Security (TLS) Protocol Version 1.3', RFC 8446"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/19_COMPUTER_NETWORKS/12_https_tls.md
document_type: document
last_reviewed: 2026-11-25
---

# HTTPS and TLS


## 1. What TLS provides

TLS (Transport Layer Security, formerly SSL) is a cryptographic protocol that runs between TCP (or QUIC's userspace transport) and the application. It provides:

- **Authentication**: the server proves its identity via a certificate chain to a trusted CA.
- **Confidentiality**: symmetric encryption of all application data.
- **Integrity**: AEAD ciphers detect tampering.
- **(Optional) client authentication**: mutual TLS for API/IoT.

TLS does not secure the connection *endpoints* — only the channel between them. A compromised server or endpoint sees plaintext.

## 2. Architecture: records and handshake

TLS has two protocols:

- **Record Protocol**: fragments application data into records, encrypts/authenticates them, and transmits. Records are independent — each carries its own nonce-derived IV and sequence number.
- **Handshake Protocol**: negotiates version, cipher suite, and keys; authenticates the server; optionally authenticates the client.

TLS 1.3 (RFC 8446, 2018) simplified this dramatically: fewer cipher suites (only AEAD — AES-GCM, ChaCha20-Poly1305, AES-CCM), removed RSA key transport and static DH (all key exchange is ephemeral → Perfect Forward Secrecy mandatory), 1-RTT handshake (0-RTT resumption possible), encrypted handshake after ServerHello (hiding certificate details from observers), and removal of compression and renegotiation (both attack vectors).

### 2.1 The TLS 1.3 handshake (simplified)

1. Client → `ClientHello`: supported versions, cipher suites, key shares (ephemeral public keys), ALPN, SNI.
2. Server → `ServerHello`: chosen version/cipher, its key share, then encrypted extensions, certificate, certificate verify, finished — all encrypted under handshake keys.
3. Client verifies certificate chain, derives application keys, sends Finished + early data (if 0-RTT).
4. Application data flows encrypted.

One RTT; resumption via PSK gives 0-RTT. Compare TLS 1.2's 2-RTT full handshake and complex renegotiation.

## 3. Certificates and PKI

A TLS certificate binds a public key to an identity (domain name via SAN — Subject Alternative Names) signed by a Certificate Authority. Browsers/OSes trust a root store of ~100–150 CAs; validation checks: chain signatures to a trusted root, validity period, hostname match (SAN), and revocation (CRL/OCSP — increasingly "soft-fail" for privacy; OCSP stapling preferred).

Key facts:

- **Domain validation (DV)**: CA verifies domain control — automated, free (Let's Encrypt).
- **Organization validation (OV)** and **Extended validation (EV)**: vetting of the organization — EV's UI indicators were deprecated by browsers (the green bar is gone).
- **Wildcard certs** cover `*.example.com` (one level).
- **Certificate Transparency (RFC 6962)**: public append-only logs of issued certificates — detects misissuance; browsers require CT for publicly trusted certs.
- **CAA records**: DNS records specifying which CAs may issue for a domain — prevents unauthorized issuance.

## 4. Cipher suites and forward secrecy

A cipher suite specifies key exchange + authentication + bulk encryption + MAC. TLS 1.3 suites: `TLS_AES_128_GCM_SHA256`, `TLS_AES_256_GCM_SHA384`, `TLS_CHACHA20_POLY1305_SHA256`, `TLS_AES_128_CCM_SHA256`. All provide AEAD — encryption and integrity in one. Ephemeral Diffie-Hellman key exchange means session keys can't be recovered even if the server's long-term private key is later compromised — Perfect Forward Secrecy is the default, not optional.

## 5. HTTPS deployment

HTTPS = HTTP over TLS, indicated by `https://` URLs and port 443 (HTTP remains port 80 for redirect/HSTS-preload). Deployment concerns:

- **HSTS (RFC 6797)**: `Strict-Transport-Security` header instructs browsers to only use HTTPS for the domain for a period — prevents SSL-stripping downgrade. `includeSubDomains` and `preload` extend protection; browsers maintain a preload list of hardcoded HSTS domains.
- **Mixed content**: HTTPS pages loading HTTP resources are blocked/downgraded — the main reason "HTTPS everywhere" matters beyond the page itself.
- **TLS termination**: common at load balancers/reverse proxies (nginx, HAProxy, CDN edges) — end-to-end encryption requires re-encryption to backends (or trusted internal networks).
- **Performance**: TLS 1.3 + session resumption + HTTP/2 or /3 make handshake cost small; OCSP stapling avoids client-side revocation lookups.

## 6. Attacks and defenses

- **Downgrade attacks**: forcing TLS 1.0/1.1 or SSL — mitigated by TLS 1.3's downgrade protection (server rejects older versions in the `supported_versions` mechanism) and HSTS.
- **Certificate attacks**: misissuance (mitigated by CT), compromised CA (root program removals — e.g., distrust events), phishing sites with valid certs (DV doesn't prove legitimacy).
- **On-path attacks**: TLS prevents passive eavesdropping and active modification *of the encrypted channel*; endpoints and metadata (SNI historically, now ECH — Encrypted Client Hello, RFC 9180/9458) remain observable.
- **Protocol attacks**: BEAST, CRIME, POODLE, Heartbleed (implementation bug, not protocol), ROBOT — all addressed in modern TLS; legacy protocol versions are disabled everywhere.
- **0-RTT replay**: early data can be replayed by attackers — restricted to idempotent operations.

## 7. Certificate ecosystem and Web PKI

The Web PKI is the trust infrastructure underlying HTTPS:

- **Root programs**: browser/OS vendors maintain lists of trusted root CAs (Mozilla, Apple, Microsoft, Google root programs). A CA must be included in these programs to issue publicly trusted certificates.
- **Intermediate CAs**: roots delegate to intermediates to limit blast radius — compromise of an intermediate affects only its subtree.
- **Domain validation levels**: DV (domain control — automated), OV (organization vetting), EV (extended validation — historically showed green bar, now deprecated by browsers).
- **Certificate Transparency (RFC 6962)**: public append-only logs of all issued certificates — detects misissuance; browsers require CT for publicly trusted certs.
- **CAA records**: DNS records specifying which CAs may issue for a domain — prevents unauthorized issuance.
- **Revocation**: CRLs (certificate revocation lists) and OCSP (online certificate status protocol) — increasingly "soft-fail" for privacy; OCSP stapling lets servers provide revocation status during handshake.

Let's Encrypt (2015) revolutionized HTTPS adoption by providing free, automated certificates — driving HTTPS from ~30% to ~95%+ of web traffic.

## 8. Beyond the web

TLS secures far more than HTTPS: SMTPS, IMAPS, LDAPS, VPNs (OpenVPN, TLS-based), API calls, database connections, IoT (though resource constraints led to DTLS — datagram TLS — for UDP-based protocols). mTLS authenticates both parties — standard for service meshes and zero-trust architectures.

## 9. TLS deployment checklist

For production TLS deployment:

- **TLS 1.3 only**: disable TLS 1.0/1.1/1.2 if possible — modern clients support 1.3.
- **Strong cipher suites**: prefer AES-GCM/ChaCha20-Poly1305 — avoid CBC/RC4/3DES.
- **HSTS**: enable with `includeSubDomains` and `preload` for maximum protection.
- **Certificate management**: automate renewal (certbot, ACME), monitor expiry.
- **OCSP stapling**: reduce client-side revocation lookups.
- **Session resumption**: enable session tickets/PSK for performance.
- **mTLS**: for service-to-service or high-security applications.

## 10. Summary

TLS is the web's security substrate: certificates prove identity, ephemeral key exchange gives forward secrecy, AEAD ciphers give confidentiality and integrity, and TLS 1.3's redesign eliminated decades of accumulated weaknesses. HTTPS is no longer optional — it is the default transport for the web, APIs, and increasingly all networked communication.

## 11. The TLS handshake step by step (TLS 1.3)

The TLS 1.3 handshake (RFC 8446) achieves 1-RTT authentication+key exchange:

1. **ClientHello**: supported_versions, cipher_suites, key_share (client's ephemeral DH public key for the chosen group — X25519 default), signature_algorithms, SNI (server name — critical for virtual hosting), ALPN (protocol negotiation: h2, http/1.1), pre_shared_key offer if resuming.
2. **ServerHello**: selected version/cipher, server's key_share, then immediately **EncryptedExtensions**, **Certificate** (server's cert chain), **CertificateVerify** (signature over transcript proving private-key possession), **Finished** (HMAC over handshake transcript — authenticates everything and binds keys).
3. **Client Finished**: client's HMAC — handshake complete. Application data can flow from the server's first flight onward (0.5-RTT data, which must be idempotent-safe).

Session resumption uses **PSK**: a pre-shared key from a prior session (or external source) skips certificates entirely — 0-RTT possible. **Key schedule**: HKDF derives handshake secrets → application secrets; key_update rotates keys mid-connection. **0-RTT** early data trades replay risk for latency — servers must tolerate duplicates.

## 12. Certificates, PKI, and the trust chain

TLS server authentication relies on X.509 certificates chaining to a trusted root:

- **Chain**: leaf (server cert) → intermediate(s) → root CA. Clients verify signatures up the chain; roots live in trust stores (OS/browser bundles — Mozilla's CA program governs the web's root list).
- **Validation checks**: signature chain, validity period, hostname match (SAN — subjectAltName, not CN since ~2000), key usage, revocation (CRL/OCSP — OCSP stapling lets servers provide revocation status proactively).
- **Certificate Transparency (RFC 6962)**: public append-only logs of all issued certs — detects misissued certs; modern browsers require CT for publicly trusted certs.
- **Let's Encrypt/ACME**: automated DV certificate issuance — made HTTPS universal by removing cost and friction.
- **EV certificates**: extended validation showed organization identity in the UI — deprecated by browsers (~2019) as it didn't measurably improve security UX.

The WebPKI is a sociotechnical system: CAs are trusted because browsers chose to trust them; misissuance incidents (DigiNotar 2011 — forged Google certs) show the blast radius. DANE/TLSA (RFC 6698) offers DNS-based trust as an alternative; certificate pinning (HPKP) was abandoned for its footguns.

## 13. TLS beyond the web: mTLS, DTLS, and everywhere TLS went

- **mTLS (mutual TLS)**: client also presents a certificate — service-to-service auth in microservices, zero-trust architectures, high-assurance client access (RFC 8705 binds OAuth tokens to client certs). Operational cost: certificate lifecycle at scale (SPIFFE/SPIRE automate short-lived identity certs).
- **DTLS (RFC 9147)**: TLS over datagram (UDP) — adds sequence numbers, retransmission timers, and epoch/sequence replay protection to tolerate loss/reordering; used by WebRTC (DTLS-SRTP), VPNs, and QUIC-in-spirit designs. DTLS 1.3 aligns with TLS 1.3's handshake.
- **TLS everywhere**: SMTP (STARTTLS/SMTPS), IMAP/POP3, FTP→FTPS, XMPP, LDAP→LDAPS, database connections, Kubernetes API, service meshes (Istio/Linkerd use mTLS pervasively) — TLS became the default "encrypt and authenticate the channel" answer for nearly every protocol.

TLS 1.3 removed RSA key transport (no forward secrecy) and static DH — every handshake is ephemeral (ECDHE) by default. The legacy renegotiation, compression (CRIME), and protocol-downgrade attacks that plagued TLS 1.2 are structurally eliminated — not patched, redesigned out.

## 14. The TLS 1.3 key schedule

TLS 1.3 derives its keys with HKDF (HMAC-based Key Derivation Function) in a strict tree — worth understanding because it explains both its security properties and its failure modes:

```
Early Secret = HKDF-Extract(0, PSK or zeros)
Handshake Secret = HKDF-Extract(Derive-Secret(Early Secret, "derived"), ECDHE)
Master Secret = HKDF-Extract(Derive-Secret(Handshake Secret, "derived"), zeros)
```

- **Early Secret** incorporates the PSK (pre-shared key) if resuming; zeros otherwise.
- **Handshake Secret** mixes in the ephemeral Diffie-Hellman shared secret — this is where forward secrecy enters: the DH private keys are discarded after the handshake, so later compromise of the certificate's private key cannot recover past session keys.
- **Master Secret** feeds application-traffic secrets via `Derive-Secret` with labels like `"c ap traffic"` / `"s ap traffic"` (client/server application traffic) and `"exp master"` for exporter secrets.

Each traffic secret then derives per-record keys: `key = HKDF-Expand-Label(secret, "key", "", key_length)` and `iv = HKDF-Expand-Label(secret, "iv", "", iv_length)` — the nonce base that record sequence numbers are added to. **Key update** (RFC 8446 §4.6.3) lets endpoints rotate traffic keys mid-connection by deriving the next secret generation — bounds the damage of nonce reuse or key compromise without re-handshaking.

The security argument reduces to: secrecy of (a) the ECDHE shared secret for this session and (b) the PSK if used. An attacker who records all ciphertext and later steals the server's certificate private key gets nothing — the ephemeral DH keys are gone.

## 15. Certificate chain validation step by step

When a browser receives a server certificate, validation is a precise algorithm:

1. **Parse** the leaf certificate; extract SANs (subjectAltName — where the DNS names live; CN is deprecated for hostname checking).
2. **Hostname check**: the requested hostname must match a SAN entry (wildcard `*.example.com` matches one label only — `a.b.example.com` does not match).
3. **Chain building**: find the issuer name; fetch the issuer certificate (usually sent by the server in the handshake); repeat until reaching a self-signed root.
4. **Signature verification**: verify each certificate's signature with its issuer's public key — any break fails validation.
5. **Validity**: `notBefore`/`notAfter` must bracket the current time (with small clock-skew tolerance).
6. **Name constraints & policies**: roots can constrain which names/subtrees intermediates may certify.
7. **Revocation** (soft): check CRL or OCSP — browsers largely soft-fail this for privacy, relying on short-lived certs (Let's Encrypt's 90-day certs bound the exposure window instead).
8. **Trust anchor**: the chain must terminate at a root in the browser/OS trust store; name constraints on that root apply.

Modern additions: **Certificate Transparency** requires the cert's SCT (signed certificate timestamp) to appear in public logs — the browser or a CT monitor verifies inclusion, catching misissued certs that otherwise look perfectly valid. **CAA DNS records** let domain owners declare which CAs may issue — a preventive control at issuance time.

## 16. TLS 1.2 versus TLS 1.3: what changed and why

| Aspect | TLS 1.2 (RFC 5246) | TLS 1.3 (RFC 8446) |
|---|---|---|
| Handshake RTTs | 2 (full), 1 (resumption) | 1 (full), 0 (PSK resumption) |
| Key exchange | RSA, DHE, ECDHE (RSA allowed) | Ephemeral DH only — PFS mandatory |
| Cipher suites | ~37 incl. CBC, RC4, 3DES, static RSA | 5, all AEAD (AES-GCM/ChaCha20/AES-CCM) |
| Authentication | RSA or ECDSA signatures | Same, but encrypted after ServerHello |
| Certificate visibility | Plaintext in handshake | Encrypted — observers can't see the cert |
| Renegotiation | Supported (attack surface) | Removed; KeyUpdate instead |
| Compression | Optional (CRIME attack) | Removed entirely |
| Downgrade | Possible via version intolerance | `supported_versions` + downgrade sentinel bytes |
| 0-RTT | Not defined | PSK early data (replay risk) |

TLS 1.3's redesign principle: *remove every feature that had ever been an attack vector* rather than patch it. The result is a smaller, faster, harder-to-misconfigure protocol — at the cost that middleboxes inspecting handshakes broke (the reason TLS 1.3 deployment required a careful compatibility analysis of "middlebox intolerance" to encrypted extensions).

## 17. Attack taxonomy and mitigations

| Attack | Mechanism | Status today |
|---|---|---|
| BEAST | CBC IV prediction (TLS 1.0) | Dead — TLS 1.0/1.1 disabled, TLS 1.3 has no CBC |
| CRIME | Compression side-channel | Dead — TLS compression removed |
| POODLE | SSL 3.0 padding oracle | Dead — SSL disabled everywhere |
| Heartbleed | OpenSSL heartbeat buffer over-read (2014) | Patched — implementation bug, not protocol |
| ROBOT | RSA PKCS#1 v1.5 oracle (Bleichenbacher-style) | Mitigated — RSA key transport removed |
| DROWN | SSLv2 cross-protocol | Dead — SSLv2 removed |
| FREAK/Logjam | Export-grade DH/RSA downgrade | Dead — export suites removed, ≥2048-bit DH required |
| Sweet32 | 64-bit block cipher birthday bound | Mitigated — 3DES suites removed/deprecated |
| Raccoon | DH timing side-channel | Mitigated — constant-time DH in modern stacks |
| Protocol downgrade | Forcing weaker version/ciphers | Mitigated — TLS 1.3 downgrade sentinels + HSTS |
| Certificate misissuance | CA issues for wrong domain | Mitigated — CT logs, CAA, CA/B Forum audits |
| Replay (0-RTT) | Resent early data | Accepted risk — idempotent-only early data |

The meta-lesson: TLS's security comes less from any single algorithm than from *removing attack surface systematically*. Every deprecated feature in the table above was once "needed for compatibility."

## 18. Exercises

1. **Forward secrecy proof sketch.** An attacker records a full TLS 1.3 session and later obtains the server's RSA private key. What can they decrypt? What additional compromise would be needed?

2. **Handshake timing.** On a 60 ms RTT path, compute handshake completion time for TLS 1.2 full handshake vs TLS 1.3 full handshake vs TLS 1.3 PSK resumption, assuming the client request adds one RTT.

3. **Chain building.** A server sends leaf + intermediate but not root. Why is that sufficient? What happens if the server sends only the leaf?

4. **Wildcard limits.** Does `*.example.com` match `example.com` itself? Does it match `a.b.example.com`? What DNS/PKI alternative covers multi-level wildcards?

5. **0-RTT design.** A payment API wants to use 0-RTT. Which requests are safe? Design a mechanism (e.g., single-use tokens, idempotency keys) that makes non-idempotent operations safe under replay.

## 19. Further reading

- RFC 8446 — the TLS 1.3 specification (normative).
- RFC 5246 — TLS 1.2 (still widely deployed).
- RFC 5280 — X.509 certificate profile; RFC 6962 — Certificate Transparency; RFC 8659 — OCSP Must-Staple.
- RFC 6797 — HSTS; RFC 9180/9458 — ECH (Encrypted Client Hello).
- Rescorla, "The Transport Layer Security (TLS) Protocol Version 1.3" — the design paper accompanying RFC 8446.

## 20. ECH: hiding even the destination

Historically TLS leaks the target hostname: the **SNI** (Server Name Indication) extension in ClientHello is plaintext — necessary because a server hosting thousands of certificates needs to know which cert to present before encryption begins. On-path observers (ISPs, censored-network operators) use SNI for filtering and surveillance.

**ECH (Encrypted Client Hello, RFC 9180/9458)** solves this by encrypting the ClientHello's sensitive extensions (including SNI) under a key published in the server's DNS HTTPS/SVCB record. The outer ClientHello carries only a public name (e.g., the CDN's); the inner, encrypted ClientHello carries the real SNI. The server decrypts with its ECH private key and proceeds normally.

ECH's significance extends beyond privacy: it is the last major plaintext leak in TLS. With ECH + HTTP/3 + DNS-over-HTTPS, a network observer sees only: destination IP (shared CDN anycast address), timing, and traffic volume — the application-layer destination is cryptographically hidden. Deployment requires DNS HTTPS records to distribute ECH keys and server support — adoption is growing but not universal.

## 21. Operational TLS: certificates at scale

Managing certificates in production is an operational discipline:

- **Automation**: ACME protocol (RFC 8555) automates issuance/renewal — certbot, acme.sh, and built-in clients in Caddy/nginx handle the entire lifecycle. Let's Encrypt's 90-day certs force automation — manual renewal doesn't scale.
- **Monitoring**: cert expiry is the #1 cause of TLS outages — monitor `notAfter` with alerting at 30/14/7 days; use OCSP stapling to reduce client-side revocation latency.
- **Key management**: private keys should live in HSMs/KMS for high-value services; rotate keys on suspected compromise; use separate keys per service to limit blast radius.
- **mTLS at scale**: SPIFFE/SPIRE automate workload identity — short-lived certs (hours) issued to services based on attestation, replacing static certs that rot and leak.
- **Hybrid deployments**: during migration, support both TLS 1.2 and 1.3; disable 1.2 only after confirming client compatibility (legacy devices, old APIs).

## 22. TLS in the QUIC era

TLS 1.3's design anticipated QUIC: the handshake produces secrets that QUIC's own key schedule consumes directly — QUIC replaces TLS's record layer with its own packet protection. This means:

- QUIC inherits all TLS 1.3 security properties (PFS, AEAD, downgrade protection) without TLS's record-layer overhead.
- The TLS handshake runs inside QUIC CRYPTO frames — the cryptographic negotiation is transport-independent.
- TLS 1.3's 0-RTT and QUIC's 0-RTT are the same mechanism viewed from different layers.

The convergence means TLS expertise transfers directly to QUIC — the handshake is identical; only the carrier changed. For protocol designers this is the lesson: separate cryptographic negotiation from transport mechanics, and transports can be swapped without redesigning security.
