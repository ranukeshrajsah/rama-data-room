---
id: sp-05-cryptopanel
title: "Project 05 — cryptopanel: cryptographic demo suite"
domain: software_projects
subdomain: cryptography_and_security
abstract: "Educational suite covering SHA-256, HMAC, base64, Miller-Rabin primality, modular inverse, and an intentionally-insecure XOR cipher for contrast."
keywords: [crypto, sha256, hmac, miller-rabin, xor, python]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["project source code in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/54_SOFTWARE_PROJECTS/05_cryptopanel/README.md
document_type: index
last_reviewed: 2026-11-24
---

# cryptopanel


## Requirements
Python 3.9+ stdlib only.

## Architecture
- `crypto_demo.py` — thin, correct wrappers over `hashlib`, `hmac`,
  `base64`; `is_prime` (Miller-Rabin) and `mod_inverse` (extended Euclid)
  implemented from scratch; `xor_crypt` toy cipher clearly marked insecure.

## Design notes
- HMAC verification uses `hmac.compare_digest` (constant-time).
- SHA-256 test vector is the FIPS 180-4 "abc" example.
- `is_prime` uses deterministic Miller-Rabin with the first 12 prime bases;
  correct for the tested range but NOT proven for arbitrarily large n —
  see limitations.

## Limitations
- `xor_crypt` provides NO confidentiality; included only to demonstrate
  why stream-cipher misuse is fatal.
- `is_prime` base set does not give a proven deterministic bound for all
  n (safe well beyond practical demo sizes; probabilistic variants are
  used in real systems like RSA keygen).
- No AES/ChaCha (would need a vetted library, e.g. `cryptography`).

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: tests pass on 2026-11-24.

## Roadmap
- Optional AES-GCM via `cryptography` package; timing-attack notes.
- Benchmark Miller-Rabin vs `sympy.isprime`; add probable-prime API.

## Verification audit (2026-11-24)
10/10 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
