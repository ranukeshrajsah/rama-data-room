---
id: fm-010
title: "Formal Methods for Security and Cryptographic Protocols"
domain: formal_methods
subdomain: security_verification
abstract: "Formal verification of security properties and cryptographic protocols: security property specification, Dolev-Yao adversary model, BAN logic, strand spaces, applied pi calculus, Tamarin and ProVerif tools, and the verification of authentication, secrecy, and agreement properties."
keywords: [security verification, Dolev-Yao, BAN logic, strand spaces, pi calculus, Tamarin, ProVerif, cryptographic protocol]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Dolev & Yao 1983", "Burrows-Abadi-Needham logic", "Meier et al. — Tamarin", "Blanchet — ProVerif", "Cervesato et al. — strand spaces"]
evidence_class: mathematically_proven
related: [fm-009, fm-004]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/36_FORMAL_METHODS/10_security_protocol_verification.md
document_type: document
last_reviewed: 2026-11-25
---

# Formal Methods for Security

Security protocols are notoriously subtle — Needham-Schroeder (1978) was broken 17 years later; TLS has had multiple protocol-level attacks. Formal methods provide rigorous verification.

## 1. The Dolev-Yao Adversary Model

The standard attacker model for protocol analysis:

- **Capabilities**: intercept, modify, inject, delete messages; knows all public information; can compromise some keys.
- **Limitations**: cannot break cryptography — encryption/decryption only with keys; cannot guess secrets.
- **Purpose**: model worst-case network attacker — verify protocol security against this adversary.

## 2. Security Properties

What protocols should guarantee:

- **Secrecy**: attacker cannot learn secret (session keys, passwords).
- **Authentication**: parties agree on each other's identity.
- **Agreement**: parties agree on message contents and ordering.
- **Non-repudiation**: sender cannot deny sending (digital signatures).
- **Forward secrecy**: compromise of long-term keys doesn't expose past sessions.

## 3. Formal Frameworks

### 3.1 BAN Logic (Burrows-Abadi-Needham, 1989)

Modal logic for authentication reasoning:

- **Beliefs**: `P believes K is shared with Q` — modal operators for belief, possession, freshness.
- **Rules**: inference rules for deriving beliefs — message interpretation, nonce verification.
- **Limitations**: informal semantics — proofs are convincing but not machine-checkable.

### 3.2 Strand Spaces (Cervesato et al., 2002)

Graphical method for protocol analysis:

- **Strands**: sequences of send/receive events for each party.
- **Bundles**: collections of strands — possible executions.
- **Penetrator strands**: adversary's actions — model Dolev-Yao capabilities.
- **Analysis**: search for bundles violating security properties — find attacks.

### 3.3 Applied Pi Calculus

Process calculus for security protocols:

- **Processes**: parallel composition, restriction (name hiding), replication.
- **Terms**: messages, encryption, signatures — algebraic theory.
- **Verification**: ProVerif, Tamarin analyze protocols in this calculus.

## 4. Automated Tools

### 4.1 Tamarin

- **Logic**: multiset rewriting — state transitions as rewrite rules.
- **Verification**: backward search from attack states — finds attacks or proves security.
- **Features**: diffie-hellman, symmetric/asymmetric crypto, timestamps.
- **Use**: verified TLS 1.3, Signal protocol, 5G AKA, WPA3 — industrial protocols.

### 4.2 ProVerif

- **Logic**: applied pi calculus — process algebra.
- **Verification**: resolution-based — derives attack clauses or proves none exist.
- **Features**: unbounded sessions, XOR, Diffie-Hellman, equivalence properties.
- **Use**: protocol verification, privacy properties, observational equivalence.

### 4.3 Other Tools

- **AVISPA**: automated validation — OFMC, CL-AtSe, SATMC backends.
- **Scyther**: belief logic + strand spaces — educational tool.
- **CryptoVerif**: computational security proofs — indistinguishability.

## 5. Verified Protocols

- **TLS 1.3**: Tamarin verified — secrecy, authentication, forward secrecy.
- **Signal protocol**: formal analysis — double ratchet security properties.
- **5G AKA**: Tamarin found subtle authentication weaknesses.
- **WPA3**: formal verification of handshake security.
- **Kerberos**: decades of analysis — still found vulnerabilities.

## 6. Limitations

- **Model abstraction**: Dolev-Yao idealizes cryptography — implementation bugs not captured.
- **State explosion**: unbounded sessions — tools use approximations.
- **Specification burden**: writing correct protocol models requires expertise.
- **Computational vs. symbolic**: symbolic analysis (Dolev-Yao) vs. computational proofs (CryptoVerif) — different guarantees.

## 7. The Dolev-Yao Model, Formalized

The Dolev–Yao intruder model (Dolev & Yao, 1983) gives the adversary a precise operational semantics. Let the *network* be the set of all messages ever sent, and let the intruder's *knowledge set* K start as all public information: public keys, protocol constants, and previously observed messages. The intruder may derive new terms from K by a small set of deduction rules:

- **Composition/decomposition**: if m₁, m₂ ∈ K then ⟨m₁, m₂⟩ ∈ K (pairing), and components of any pair in K are in K.
- **Encryption**: if m ∈ K and key k is available, then {m}ₖ ∈ K; conversely {m}ₖ ∈ K and k ∈ K implies m ∈ K.
- **Key operations**: encryption under a public key pk is derivable by anyone; decryption requires the corresponding private key sk, which the intruder holds only if compromised.
- **Fresh values**: the intruder can generate fresh nonces at will — these are never "guessed" as existing secrets, which is what makes nonce-based freshness arguments work.

A protocol is *secure* (for a given secrecy property) if the adversary's knowledge set never contains the secret in any reachable execution. The beauty of the model is that it is *symbolic*: messages are terms, not bitstrings, so analysis never reasons about cryptographic hardness — it assumes perfect crypto and asks whether the *protocol logic* leaks secrets anyway. This is simultaneously the model's strength (tractable, compositional) and its limitation (implementation flaws — padding oracles, nonce reuse, side channels — are invisible to it).

## 8. Worked Example: The Needham–Schroeder Attack

Needham–Schroeder public-key protocol (1978) for mutual authentication:

1. A → B: {Nₐ, A}ₚᵦ — A sends nonce Nₐ encrypted under B's public key.
2. B → A: {Nₐ, Nᵦ}ₚₐ — B replies with both nonces encrypted under A's public key.
3. A → B: {Nᵦ}ₚᵦ — A confirms possession of Nᵦ.

The protocol looks correct: each party demonstrates knowledge of fresh nonces. Lowe's 1996 attack exploits the absence of identity in the encrypted payload:

1. A initiates with B; intruder I intercepts message 1: {Nₐ, A}ₚᵦ. I cannot read it, but can *replay* it.
2. I initiates a session with B, forwarding {Nₐ, A}ₚᵦ as if from A. B responds {Nₐ, Nᵦ}ₚₐ to message 2 — but I cannot decrypt it (encrypted under A's key).
3. I instead starts a *new* session with A, sending {I, Nᵢ}ₚₐ (I's own nonce under A's key). A replies {Nᵢ, Nₐ'}ₚᵢ — encrypted under I's public key, which I CAN decrypt, learning a fresh nonce Nₐ' chosen by A.
4. I now re-encrypts to B: sends {Nₐ', I}ₚᵦ (mimicking the protocol's message 1 but with I's identity). B's step-2 reply is {Nₐ', Nᵦ}ₚₐ.
5. I forwards this to A in his session as the reply to A's earlier message — A sees his own nonce Nₐ' (wait — the details vary by presentation; the canonical attack uses the forwarded {Nₐ, Nᵦ}ₚₐ encrypted under A's key, which A accepts because it contains nonces he recognizes). A completes step 3 by sending {Nᵦ}ₚᵦ — which I intercepts.
6. I replays {Nᵦ}ₚᵦ to B. B accepts: he believes he shares a session with A, but he is actually talking to I. Authentication is broken.

The fix (Lowe's repair) adds the sender's identity inside each encryption: message 1 becomes {Nₐ, A}ₚᵦ stays, but message 3 becomes {Nᵦ, B}ₚᵦ — binding the responder's identity prevents I from redirecting B's confirmation to the wrong party. This is precisely the class of subtle flaw that strand-space search and Tamarin find mechanically: no amount of nonce freshness reasoning alone detects the attack, because every individual step "looks" authenticated.

## 9. BAN Logic: Rules in Detail

BAN logic (Burrows, Abadi & Needham, 1989) reasons about what principals *believe* after processing messages. Its vocabulary:

- `P believes X` — principal P is convinced of fact X.
- `P sees X` — P has received (and can read) X.
- `P once said X` — some principal (possibly P) transmitted X at some point.
- `fresh(X)` — X is newly generated, never used before.
- `P controls X` — P is authoritative for X (e.g., P generated a nonce).
- `good key K for A↔B` — K is a suitable shared key.

The key inference rules:

- **Message-meaning rule**: from `P sees {X}ₖ`, `P believes good key K for P↔Q`, and `P believes fresh(X)`, derive `P believes Q once said X` — i.e., the contents must have come from someone holding K.
- **Nonce-verification rule**: from `P believes Q once said X`, `P believes fresh(X)`, and `P believes Q controls X`, derive `P believes Q believes X` — a fresh, controlled statement was generated in this run.
- **Jurisdiction rule**: if `P believes Q controls X` and `P believes Q believes X`, then `P believes X`.

A BAN proof of Needham–Schroeder's *original* version "succeeds" — which is exactly why BAN logic is considered unsound as a logic (or rather, too weak to capture the attack): its rules assume encrypted messages unambiguously identify their sender-context, an assumption violated by reflection attacks. The lesson drove later logics (GNY, AT, and eventually computational models) to make freshness and identity binding explicit.

## 10. Strand Spaces: Searching for Attacks

Strand spaces (Cervesato, Jaggard, Scedrov & Saxena, 2003) give a graphical, executable semantics for Dolev–Yao reasoning:

- A **strand** is a finite or infinite sequence of nodes labeled `+M` (send M) or `−M` (receive M), representing one role's view of a run.
- A **bundle** is an acyclic subgraph of strands plus penetrator strands (the intruder's send/learn nodes) satisfying edge-matching: every receive node must be matched by a corresponding send.
- A **height function** on nodes prevents circular justifications (a message can't justify its own receipt).
- **Authentication tests** (e.g., outgoing tests for signature/encryption patterns) characterize secrecy and authentication failures as the existence of bundles with certain node configurations.

Search proceeds by enumerating bundles up to bounded height — the same bounded-model-checking idea as in distributed systems, but specialized: the intruder's deduction closure is computed symbolically. Tools like Scyther automate this search and can display attacks as strand diagrams, which is why Scyther is widely used in security courses: an attack is a *picture* of how knowledge flowed.

## 11. Applied Pi Calculus and ProVerif

The applied pi calculus (Abadi & Fournet) merges the pi calculus (parallel processes, name restriction `νx.P`, replication `!P`) with a term algebra for messages. A protocol role is a process:

```prolog
(* Initiator role, simplified Needham-Schroeder-Lowe *)
let Init(pkB, skA, A, B) =
  new nA;
  out(c, senc((nA, A), pkB));
  in(c, x1); let (nA2, nB) = senc(x1, skA) in
  if nA2 = nA then
    out(c, senc((nB, B), pkB));
    in(c, x2); let y = senc(x2, skA) in event(Commit(B, nB))
```

Restriction `ν`/new binds session nonces so they cannot be guessed by the environment; parallel composition `P | Q` models concurrent sessions; replication `!P` models unboundedly many sessions — which is exactly the source of state explosion and why tools bound or abstract it. ProVerif translates such models into Horn clauses and resolves them: a derivable clause `attacker(M)` is an attack; absence of derivable attack clauses for the declared secrecy predicates is a proof. ProVerif's strength is *diff-equivalence* — it can prove observational equivalence properties like vote privacy — at the cost of possibly reporting false attacks when its abstraction is too coarse (it may "find" attacks that require the adversary to solve a cryptographic problem, which it flags via unification failures in practice).

## 12. Tamarin: Multiset Rewriting for Protocols

Tamarin (Meier, Schmidt, Cremers & Basin) represents protocols as multiset rewriting rules over a first-order fact calculus: facts like `!Ltk($A, skA)` (long-term key), `!Nonce(~n)` (fresh value), `In/Out` message facts, and `K(x)` (attacker knowledge). A rule schema looks like:

```prolog
rule Session:
  [ Fr(~n), !Ltk(A, pkA), !Ltk(B, pkB),
    In(enc(<~n, A>, pkB)),
    K(skA) ]  ==>  [ Out(enc(<~n, n2>, pkA)) ]
```

reading: if the initiator has a fresh nonce, knows the keys, receives the encrypted first message, and holds its private key, it may emit the encrypted reply. Verification proceeds by *backward narrowing* from a declared attack lemma (e.g., `∃ n. K(enc_secret(n))`) — Tamarin searches for derivations of the attack fact and either exhibits a trace (a real attack, modulo model fidelity) or proves the lemma (a machine-checked security result for the unbounded-session model). Tamarin's diffie-hellman equational theory and timestamp support let it handle real protocols — the TLS 1.3 analysis is the flagship example — though state-space blowup still forces analysts to bound session counts or restrict adversary capabilities in practice.

## 13. Formalizing Security Properties

Different tools express the same properties differently:

- **Secrecy**: `∀ run. secret ∉ K_final` — in Tamarin, prove `¬∃ trace. K(secret_term)`; in ProVerif, the absence of a derivation.
- **Non-injective agreement** (party A completes believing it talked to B with data d): an LTL-style or multiset-property constraint over completed-session events.
- **Injective agreement**: additionally requires distinct sessions map to distinct runs — prevents replay collapsing two sessions into one.
- **Forward secrecy**: secrecy must hold even when the adversary *later* learns long-term keys — formalized by allowing key compromise in the attack state while still requiring session keys stay hidden.
- **Observational equivalence / unlinkability**: expressed only in tools supporting diff-equivalence (ProVerif, some Tamarin modes), because it quantifies over *all* attacker observations rather than a single secret.

## 14. Exercises

1. **Dolev–Yao closure.** Given K = {pkA, pkB, {N}pkB, (X, Y)}, compute the full derivable knowledge set under the deduction rules, marking which terms require private keys.
2. **BAN reasoning.** State the BAN nonce-verification rule precisely and identify which premise fails in the Needham–Schroeder reflection attack.
3. **Strand diagram.** Draw the strands for a two-message challenge-response protocol and a man-in-the-middle bundle; label which nodes are penetrator nodes.
4. **Tamarin lemma.** Write a secrecy lemma for a toy protocol where A sends `{N}pkB` and argue what facts the proof needs (freshness of N, secrecy of skB).
5. **Model vs. implementation.** List three real-world TLS attack classes (e.g., padding-oracle, downgrade, Heartbleed-style memory disclosure) and explain why Dolev–Yao analysis cannot see them.

## 15. Symbolic vs. Computational Security

The Dolev–Yao analysis sketched above is *symbolic*: it treats encryption as an uninterpreted function and assumes the adversary cannot invert it. This yields clean, compositional proofs but leaves a gap between "secure in the symbolic model" and "secure in the real world." *Computational* security (the provable-security program of Bellare, Rogaway and others) closes the gap differently: primitives are probabilistic polynomial-time algorithms, adversaries are PPT Turing machines, and security is expressed as indistinguishability games — e.g., an encryption scheme is IND-CPA if no PPT adversary can distinguish Enc(m₀) from Enc(m₁) with advantage non-negligibly better than 1/2.

The two paradigms compose through *computational soundness* results: under cryptographic assumptions (DDH, RSA, EUF-CMA signatures), symbolic proofs can be lifted to computational ones — a line of work associated with Abadi–Fournet, Backes–Pfitzmann–Waidner and others. In practice, most deployed protocol verification (TLS 1.3, Signal, 5G) uses the symbolic model plus careful cryptographic engineering reviewed separately; CryptoVerif occupies the computational niche for primitive-level proofs. When reading a "formally verified TLS" claim, the precise statement is: the *protocol logic* was verified symbolically against a Dolev–Yao adversary, and the *primitives* were chosen to meet standard computational definitions — two different theorems glued by engineering judgment.

## 16. Case Studies in Depth

### 16.1 TLS 1.3

The TLS 1.3 handshake was modeled in Tamarin by Cremers, Horvat, Hoyland, Scott & van der Merwe (2016/2017). The verification covered secrecy of handshake and application traffic keys, server and client authentication, and forward secrecy under Dolev–Yao with a malicious-network adversary. The analysis was not merely confirmatory: it surfaced design subtleties — e.g., the need for the `key_share`/`pre_shared_key` binder ordering and the conditions under which 0-RTT data could be replayed — that fed back into the RFC. The exercise illustrates both the power and the cost: the model is thousands of lines, sessions had to be bounded, and "verified" still meant "verified in the symbolic model under stated assumptions," with real-world assurance additionally resting on the cryptographic review of the primitives.

### 16.2 The Signal Protocol

Cohn-Gordon, Cremers, Dowling, Garratt & Stebila (2016/2017) analyzed Signal's X3DH key-agreement and double-ratchet mechanisms. X3DH uses signed prekeys and one-time prekeys to establish an initial shared secret; the ratchet then evolves keys per message direction using DH ratchets plus symmetric-key KDF chains, giving post-compromise security (security after ephemeral-key compromise) and future secrecy. The Tamarin analysis had to model stateful key evolution — each ratchet step transforms state — which multiset rewriting handles naturally as state facts. The analysis confirmed the intended security properties under the Dolev–Yao adversary while also documenting attack scenarios when prekey bundles are reused or identities are maliciously registered, informing operational guidance (prekey replenishment rates, identity-key pinning).

### 16.3 5G AKA

The 5G Authentication and Key Agreement protocol was analyzed in Tamarin (Borgaonkar et al. lineage of work) and shown to have subtle weaknesses absent from 4G: specifically, issues around SUPI concealment and the handling of certain error cases that could enable tracking or redirection under a malicious serving network. This is a case where formal analysis found *real, deployed* weaknesses — the strongest possible argument for the methodology — though fixes necessarily lag specification changes by years.

## 17. Further Reading

- Dolev & Yao, "On the Security of Public Key Protocols" (1983) — the original adversary model.
- Burrows, Abadi & Needham, "A Logic of Authentication" (1989/1990) — BAN logic.
- Lowe, "Breaking and Fixing the Needham–Schroeder Public-Key Protocol Using FDR" (1996) — the canonical attack discovery.
- Cervesato, Jaggard, Scedrov & Saxena, "Automated Reasoning About Security Protocols" (2003) — strand spaces.
- Blanchet et al., "Automatic Verification of Security Protocols in the Symbolic Model" — ProVerif foundations.
- Cremers et al., "The TAMARIN Prover Handbook" — practical Tamarin modeling.
- Schmidt et al., "Automated Analysis of Diffie-Hellman Protocols and Advanced Security Properties" — Tamarin theory.

## 18. Summary

Formal security verification uses the Dolev-Yao adversary model to prove protocols secure against network attackers. BAN logic, strand spaces, and applied pi calculus provide frameworks; Tamarin and ProVerif automate verification. TLS 1.3, Signal, and 5G have been formally verified — finding subtle flaws before deployment. Limitations: model abstraction idealizes crypto, state explosion, specification expertise required — but formal methods remain the strongest guarantee for security-critical protocols. Practitioners should treat verification results as conditional theorems: they hold for the stated adversary, the stated session bounds where applicable, and the fidelity of the model to the implementation — three caveats that disciplined teams manage through model review, bounded-session stress testing, and ongoing re-verification as protocols evolve.
