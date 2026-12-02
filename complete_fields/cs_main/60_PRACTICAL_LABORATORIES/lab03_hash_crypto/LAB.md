---
id: lab03
title: "Lab 03 — Hash Functions & Applied Cryptography"
domain: practical_laboratories
subdomain: cryptography_and_security
abstract: "Exercise SHA-256, HMAC, Miller-Rabin primality, and an intentionally-insecure XOR cipher to contrast real vs toy constructions."
keywords: [sha256, hmac, miller-rabin, xor, cryptography, lab]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["hash_crypto_lab.py in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/60_PRACTICAL_LABORATORIES/lab03_hash_crypto/LAB.md
document_type: document
last_reviewed: 2026-11-24
---

# Lab 03 — Hash Functions & Applied Cryptography






## 1. Title
Hash & Crypto Lab.

## 2. Objective
Use stdlib `hashlib`/`hmac` correctly; implement Miller-Rabin; demonstrate
why naive XOR encryption fails.

## 3. Theory
- SHA-256: NIST FIPS 180-4 iterated Merkle-Damgård hash; 256-bit output.
- HMAC: `H((K⊕opad)||H((K⊕ipad)||m))` — MAC from hash (RFC 2104).
- Miller-Rabin: probabilistic primality via modular exponentiation.
- XOR cipher: symmetric stream cipher with repeating key — trivially broken.

## 4. Prerequisites
Python basics; modular arithmetic; read 35_CRYPTOGRAPHY section.

## 5. Environment
Python 3.9+ stdlib only. Verified `/opt/anaconda3/bin/python3`.

## 6. Tools
`hash_crypto_lab.py`; `hashlib`, `hmac`, `os`.

## 7. Source code
`lab03_hash_crypto/hash_crypto_lab.py`.

## 8. Instructions
1. `cd lab03_hash_crypto`
2. `/opt/anaconda3/bin/python3 hash_crypto_lab.py`
3. Extend: file hashing in chunks; timing comparison of hash sizes.

## 9. Expected behavior
Prints digest, HMAC tag, XOR ciphertext+decryption, primality results.

## 10. Test cases
- `sha256_hex(b"abc")` == known FIPS vector (in project tests).
- `is_prime(104729)` True (largest 6-digit prime), `104728` False.
- `xor_cipher(xor_cipher(m,k),k) == m`.

## 11. Expected output
Digests printed; `is_prime(104729): True | is_prime(104728): False`.

## 12. Performance analysis
- SHA-256 ~ hundreds of MB/s on modern CPU (SHA-NI faster).
- `sha256_file` chunked reads bound memory regardless of file size.
- Miller-Rabin is O(log³ n) per witness; 12 bases fast for demo sizes.

## 13. Common errors
- Using XOR "cipher" for real data (catastrophic).
- Comparing HMAC with `==` instead of `hmac.compare_digest` (timing leak).
- Assuming `is_prime` is proven deterministic for all n (it's
  probable-prime below a large finite bound).
- Reusing nonces/keys in stream constructions.

## 14. Debugging
- Verify hash with `sha256sum` CLI on same bytes.
- HMAC mismatch → check key/message encoding (bytes vs str).
- Primality surprises → test known primes (2, 3, small primes edge cases).

## 15. Security
- NEVER use `xor_cipher` for confidentiality — known-plaintext reveals key.
- HMAC keys must be secret & random (`secrets.token_bytes`).
- `hashlib` algorithms are fine; for passwords use `hashlib.scrypt`/`pbkdf2`,
  not plain SHA-256.
- This lab is educational; production crypto needs vetted libraries.

## 16. Extensions
- Implement length-extension demo on naive `SHA256(secret||msg)`.
- Add `bcrypt`/`scrypt` password hashing comparison.
- Certificate-free TLS demo with `ssl` stdlib module.

## 17. Exercises
1. Break the XOR cipher given known plaintext; recover key length via
   Hamming distance.
2. Show HMAC vs plain `sha256(key||msg)` difference under length extension.
3. Find a Carmichael number that fools Fermat test but not Miller-Rabin.

## 18. References
- FIPS 180-4 (SHA), RFC 2104 (HMAC), FIPS 197 (AES context).
- 35_CRYPTOGRAPHY corpus section; cryptopanel project (54_SOFTWARE_PROJECTS/05).
- Rivest/Shamir/Diffie-Hellman dossiers in 58_SCIENTISTS_AND_INSTITUTIONS.

## Verification audit (2026-11-24)
4/4 tests pass (tests/test_hash_crypto_lab.py). Verified 2026-11-24.
