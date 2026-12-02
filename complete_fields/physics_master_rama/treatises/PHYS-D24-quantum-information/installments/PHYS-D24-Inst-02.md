---
title: "PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D24
department: "V — Quantum and Fundamental Physics"
domain_number: 24
domain_title: Quantum Information Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "~8,000 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 of 12 (per TOC_AND_ALLOCATION)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Graduate-level quantum mechanics (PHYS-D20): Hilbert"
---
# PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS

```
DOCUMENT ID:            PHYS-D24
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          24
DOMAIN TITLE:           Quantum Information Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      ~8,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 12 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level quantum mechanics (PHYS-D20): Hilbert
                        space, density matrices, spin-1/2, measurement postulates;
                        Installment 1 of this treatise (Parts 1–2 Part A)
PRIMARY SUBJECTS:       Bell-test experimental program; quantum cryptography and
                        communication; quantum algorithms and teleportation;
                        quantum error correction; qubit hardware platforms;
                        quantum networks and repeaters; NISQ and fault-tolerance era
RELATED DOMAINS:        PHYS-D15, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D30, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Same as Installment 1; additional: CHSH correlation
                        arithmetic, BB84 protocol bookkeeping, repeater rate
                        scaling, code parameter notation [[n,k,d]]
EXPERIMENTAL REQUIREMENTS: None assumed for Installment 2; experimental
                        foundations documented from Part 8
PRIMARY SOURCES:        Aspect PRL 1982; Hensen Nature 2015; Giustina PRL 2015;
                        Bennett–Brassard 1984; Ekert PRL 1991; Bennett et al.
                        PRL 1993; Bouwmeester Nature 1997; Deutsch Proc. R. Soc.
                        1985; Shor STOC 1994/SICOMP 1997; Grover STOC 1996/PRL
                        1997; Shor PRA 1995; Steane PRL 1996; Kitaev Ann. Phys.
                        2003; Monroe PRL 1995; Nakamura Nature 1999; Arute Nature
                        2019; Google Nature 2023/2024; Egan Nature 2024
SECONDARY SOURCES:      Nielsen & Chuang 2010; Watrous 2018; Wilde 2017;
                        Preskill lecture notes; Mermin 2007; Shimony 2014;
                        Kragh 1999; Aaronson 2013; Zeilinger 2010
KNOWN LIMITATIONS:      Installments 3–12 pending; Parts 2 (complete) through
                        15 pending; items lacking bibliography keys are flagged
                        inline (Wiesner 1983; Shalm et al. 2015; Preskill NISQ
                        2018; DJ/Simon original papers; Mølmer–Sørensen 1999;
                        BIG Bell Test 2018; Zuchongzhi papers) and must NOT be
                        cited as evidence until bibliography entries are added
NEXT INSTALLMENT:       PHYS-D24-Inst-03.md (Part 3 complete, §§3.1–3.10:
                        fundamental concepts and terminology)
```

**Installment:** 02 · **Parts covered:** Part 2 Part B complete (§2.2.3 deferred Bell-test program; §§2.3–2.4: quantum cryptography 1970–1992 and algorithms/teleportation 1982–1997) and Part 2 Part C complete (§§2.5–2.9: QEC/fault tolerance 1995–2003, qubit platforms 1995–2010, networks/repeaters 1998–2020, NISQ/FT era 2018–2026, controversies). Part 2 is thereby complete. · **Evidence classification:** claims carry Level A–E epistemic tags and `[D24-Bnn]` bibliography keys per standards addendum S2.

---

# PART 2 (continued) — COMPLETE HISTORICAL DEVELOPMENT


![PHYS-D24 Quantum Information Physics: Rabi oscillations P_e(t)=sin²(Ωt/2)](assets/plots/qubit_rabi.png) <!-- asset:PHYS-D24-qubit_rabi.png -->
## 2.2.3 Bell tests: the experimental program (1974–2022)

The interval between the CHSH formulation (1969) and the loophole-free tests (2015) is the story of progressively closing every conceivable classical escape route. It is treated here in full; detailed apparatus, statistics, and detector physics are deferred to Part 8.

### Aspect's experiment (1982)

Alain Aspect, Jean Dalibard, and Gérard Roger's "Experimental Test of Bell's Inequalities Using Time-Varying Analyzers" (*Physical Review Letters* 49, 1804–1807, 1982) [D24-B05] closed the **locality loophole** — the requirement that the measurement settings at Alice's and Bob's stations be chosen while the particles are in flight, so that no subluminal signal could carry information about one setting to the other detector. Aspect's group used pairs of polarization-entangled photons from a calcium cascade source, sent them to stations separated by about 12 m, and switched each analyzer setting every ~10 ns using acousto-optic modulators. The switching time was short compared with the photon flight time across the apparatus, so the setting choices were spacelike separated from the opposite measurement events. The measured CHSH parameter exceeded the classical bound |S| ≤ 2 by several standard deviations (Level A; [D24-B05]).

Aspect's experiment did not close the **detection loophole** — the concern that undetected photons could form a biased subset that mimics quantum correlations — because overall detection efficiency was far below the threshold needed for a detection-loophole-free test. The critical efficiency for a symmetric CHSH test with maximally entangled states is η_c = 2/(1+√2) ≈ 0.828 (82.8%); Aspect's system was far below this, as were essentially all optical Bell tests for the next three decades.

### Weihs et al. (1998)

Gregor Weihs, Thomas Jennewein, Christoph Simon, Harald Weinfurter, and Anton Zeilinger's "Violation of Bell's Inequality under Strict Einstein Locality Conditions" (*Physical Review Letters* 81, 5039–5043, 1998) [D24-B143] extended Aspect's design to a fully relativistic configuration: entangled photons were distributed over 400 m of optical fiber between the two measurement stations in the village of Brunix (Innsbruck), and the analyzer settings were chosen by quantum random-number generators at each station independently of the source. The separation ensured strict spacelike separation of the setting choices and the measurement events in all reference frames. The experiment closed the locality loophole in a stronger sense than Aspect — the settings were genuinely random rather than periodic — while the detection loophole remained open. [Level A; [D24-B143]].

### The GHZ theorem and three-particle tests (1989–2000)

In 1989–1990, Daniel Greenberger, Michael Horne, Abner Shimony, and Anton Zeilinger formulated "Bell's theorem without inequalities" [D24-B145]: for three or more entangled particles in the GHZ state, quantum mechanics predicts perfect correlations that contradict *any* local hidden-variable theory deterministically — no statistics, no inequality, no detection-efficiency requirement in principle. The GHZ argument converts Bell's probabilistic violation into a single-shot logical contradiction, at the cost of requiring genuine three-particle entanglement. Pan, Bouwmeester, Daniell, Weinfurter, and Zeilinger's 2000 experiment [D24-B144] produced three-photon GHZ states and tested Mermin-type inequalities, confirming the contradiction experimentally (Level A; [D24-B144], [D24-B145]).

### The 2015 loophole-free tests

Three experiments in 2015 closed *all* major loopholes simultaneously, each with a different technology:

1. **Hensen et al. 2015** [D24-B06] — "Loophole-free Bell inequality violation using electron spins separated by 1.3 km" (*Nature* 526, 682–686). Nitrogen-vacancy (NV) center electron spins in diamond at two locations 1.3 km apart (Delft), entangled via photonic heralding. The spin readout efficiency exceeded the critical threshold; settings were chosen randomly during the ~microsecond flight time of entanglement heralding. Reported CHSH violation S ≈ 2.42 ± 0.20 (the exact central value varies by post-selection convention; Level A as published; [D24-B06]).
2. **Giustina et al. 2015** [D24-B07] — "Significant-Loophole-Free Test of Bell's Theorem with Entangled Photons" (*Physical Review Letters* 115, 250401). Entangled photon pairs in Vienna, with high-efficiency superconducting nanowire single-photon detectors pushing total system efficiency above the detection threshold, and fast electro-optic polarization switches closing the locality loophole. Reported a Bell-parameter violation at the level of many standard deviations under a Clauser–Horne formulation.
3. **Shalm et al. 2015** — the NIST photon experiment at Boulder closed the same loopholes with a different optical design. **Bibliographic caveat:** the Shalm et al. 2015 paper has *no entry* in `plan/BIBLIOGRAPHY.md` and therefore cannot be cited as an evidence source under the corpus citation rules. It is recorded here for completeness of the historical record and flagged for addition to the bibliography in a later installment; all quantitative claims in this treatise rest on the keyed sources [D24-B06] and [D24-B07].

The three 2015 experiments together established, at the level of established experimental fact (Level A), that nature violates Bell inequalities without any exploitable classical loophole — the EPR paradox is experimentally settled. A later "BIG Bell Test" (2018) used human-generated random numbers to close a residual freedom-of-choice concern; it likewise lacks a bibliography key and is flagged identically.

### The 2022 Nobel Prize

The 2022 Nobel Prize in Physics was awarded to Alain Aspect, John Clauser, and Anton Zeilinger "for experiments with entangled photons, establishing the violation of Bell inequalities and pioneering quantum information science." The prize citation is significant: it explicitly recognized that Bell-test experiments were not merely tests of quantum mechanics but the founding experiments of quantum information as an engineering discipline. [Level A; institutional].

### Significance for quantum information

The Bell-test program did more than confirm a theorem; it produced the **device-independent certification** paradigm: a Bell-violation certified by the measurement statistics alone, independent of any model of the devices, certifies that the correlations are non-classical and therefore useful as cryptographic resources. This operational use of entanglement — security from the violation itself rather than from trusted hardware — is the direct ancestor of device-independent QKD (§2.3, Part 6.4). The historical arc is complete: a 1935 metaphysical paradox became a 1964 theorem, a 1982–2015 experimental program, and a 2022 Nobel Prize for "quantum information science" — the discipline named itself.

---

## 2.3 Quantum cryptography and communication born (1970–1992)

### Wiesner's conjugate coding (~1970; published 1983)

Stephen Wiesner's "conjugate coding" — circulated privately around 1970 and published as "Conjugate Coding" in *ACM SIGACT News* in 1983 — was the first proposal to use quantum states as a cryptographic resource. The idea: encode each bit in one of two mutually unbiased bases (e.g., rectilinear or diagonal photon polarization). A receiver measuring in the wrong basis obtains a random outcome and, crucially, *disturbs* the state; an eavesdropper cannot copy an unknown quantum state because the no-cloning theorem forbids it. Wiesner's scheme was primarily a *quantum money* proposal — banknotes whose quantum states cannot be counterfeited because copying is forbidden by physics — but it contained the germ of quantum key distribution: the basis-mismatch disturbance is exactly the mechanism BB84 would exploit. **Bibliographic caveat:** the Wiesner 1983 paper has no entry in `plan/BIBLIOGRAPHY.md`; it is described here from the standard historical record [D24-B139] Aaronson 2013, [D24-B140] Zeilinger 2010] and flagged for bibliography addition. It must not be cited as an evidence source in quantitative claims.

### Bennett–Brassard BB84 (1984)

Charles Bennett and Gilles Brassard's "Quantum cryptography: public key distribution and coin tossing" (Proceedings of IEEE ISCAS, Bangalore, 1984) [D24-B08] transformed Wiesner's insight into a practical protocol for distributing secret keys over an insecure quantum channel. The protocol (developed in full in Part 6.4):

1. **Quantum transmission.** Alice sends Bob a sequence of photons, each randomly prepared in one of four states — |0⟩, |1⟩ (rectilinear basis) or |+⟩, |−⟩ (diagonal basis). For each photon she records which basis and which bit she sent.
2. **Measurement.** Bob measures each photon in a randomly chosen basis (rectilinear or diagonal), recording his basis choice and outcome.
3. **Sifting.** Over a public classical channel, Alice and Bob announce *only their basis choices*, not the outcomes. They discard all photons where their bases differed (about half). The surviving bits form the **sifted key**.
4. **Error estimation and privacy amplification.** They compare a random subset of the sifted key to estimate the quantum bit error rate (QBER). If the QBER is below a security threshold, error correction and privacy amplification distill a shorter, information-theoretically secure key.

**Why it is secure.** An eavesdropper (Eve) who measures the photons in the wrong basis disturbs them; when Bob later measures in the correct basis he obtains an error with probability 1/4 per intercepted-and-measured photon (average over basis choices). Any nonzero intercept-resend attack therefore raises the QBER above the expected noise floor, revealing the eavesdropper. More sophisticated attacks (coherent attacks, photon-number-splitting on weak coherent pulses) are handled by decoy-state methods and, ultimately, by the security proofs of Shor–Preskill [D24-B66] and Scarani et al. [D24-B67]. The security is *information-theoretic*: it does not depend on computational hardness assumptions, unlike RSA or ECC. [Level A as protocol and proof structure; [D24-B08], [D24-B66], [D24-B67]].

**Worked Example 2.2 — BB84 photon budget over telecom fiber.** Consider a prepare-and-measure BB84 link at the standard telecom wavelength λ = 1550 nm, where fiber attenuation is minimal.

- *Photon energy:* E_photon = hc/λ = (6.62607015×10⁻³⁴ J·s)(2.99792458×10⁸ m/s)/(1.55×10⁻⁶ m) ≈ 1.28×10⁻¹⁹ J ≈ 0.80 eV. This is a real energy: a single photon at 1550 nm carries ~0.8 eV, comparable to the bandgap of silicon — which is why single-photon detection at telecom wavelengths requires cryogenic superconducting nanowire detectors rather than room-temperature photodiodes.
- *Channel transmission:* fiber attenuation α ≈ 0.2 dB/km at 1550 nm. For L = 100 km, loss = αL = 20 dB. Transmission in linear units: T = 10^(−loss/10) = 10^(−20/10) = 10⁻² = 0.01. Only 1% of emitted photons reach the detector plane after 100 km — the fundamental repeaterless limit that motivates quantum repeaters.
- *Detection probability:* with mean photon number per pulse μ ≈ 0.5 (chosen to suppress multiphoton pulses vulnerable to photon-number-splitting) and detector efficiency η ≈ 0.7, the probability of a detected photon per pulse is p_det ≈ μηT = 0.5 × 0.7 × 0.01 = 0.0035. After basis sifting (factor 1/2) and error correction/privacy amplification overhead (typically factor ~0.5–0.8 depending on QBER), the secret-key rate is of order r ≈ p_det × (1/2) × 0.5 ≈ 8.75×10⁻⁴ bits per pulse. At a 1 GHz pulse rate this yields ~875 kbit/s before finite-key and security-margin corrections — consistent with the order of magnitude of deployed fiber QKD systems (Level B; the precise coefficients depend on decoy-state analysis and device parameters → Part 6.4/Part 8).
- *Unit check:* dB is dimensionless logarithmic power ratio; converting to linear transmission via 10^(−dB/10) is the standard optical-engineering convention. The photon energy in joules, attenuation in dB/km × km = dB, and dimensionless probabilities combine to a key rate in bits/s — all units consistent. The arithmetic shows why repeaterless QKD has a fundamental distance ceiling (~100–400 km depending on parameters) that only quantum repeaters or trusted-node architectures can overcome.

### First implementations (1992–1997)

The first laboratory demonstrations of BB84 — Bennett, Bessette, Brassard, Salvail, and Smolin's "Experimental quantum cryptography" (1992), and subsequent fiber and free-space implementations through 1997 — established that the protocol was not merely a thought experiment. The experimental literature of this period (free-space polarization QKD over ~30 cm to tens of meters, fiber implementations over ~30 km, and early night-sky free-space tests) has no dedicated bibliography entries in `plan/BIBLIOGRAPHY.md`; the claims are recorded from the standard review literature [D24-B67] Scarani et al. 2009, [D24-B72] Pirandola et al. 1999, [D24-B95] Gisin et al. 2002] and flagged for bibliography completion. The significance is historical: by 1997, quantum key distribution had moved from conference-proceedings proposal to demonstrated technology, albeit at rates and distances far below practical utility.

### Ekert's E91 (1991)

Artur Ekert's "Quantum cryptography based on Bell's theorem" (*Physical Review Letters* 67, 661–663, 1991) [D24-B09] offered a conceptually different protocol: instead of trusting that the source prepares the right states, E91 uses *entangled* photon pairs shared between Alice and Bob, who perform Bell-test measurements on them. Security is certified by the observed Bell-violation itself — an eavesdropper's interaction necessarily reduces the entanglement and hence the Bell parameter. E91 is the ancestor of **device-independent QKD**: if the devices are untrusted, the Bell violation alone guarantees that the correlations are quantum and therefore secure. E91's practical limitations (it requires high-efficiency entanglement sources and detectors, and its key rate is lower than optimized BB84) motivated the subsequent development of entanglement-based QKD and, ultimately, measurement-device-independent QKD (MDI-QKD, §2.7). [Level A; [D24-B09], [D24-B67], [D24-B95]].

### Dense coding (1992)

Charles Bennett and Stephen Wiesner's "Communication via one- and two-particle operators on Einstein-Podolsky-Rosen states" (*Physical Review Letters* 69, 2881–2884, 1992) [D24-B13] demonstrated that a shared Bell pair plus one qubit of quantum communication can transmit *two* classical bits — the dense-coding protocol. Alice encodes two bits by applying one of four unitary operations to her half of a shared Bell pair and sends it to Bob, who performs a Bell measurement to recover both bits. The protocol saturates the Holevo bound: one qubit can carry at most two classical bits of accessible information when supplemented by prior entanglement, and dense coding achieves exactly this. Dense coding established that entanglement is a *communication resource* — it increases channel capacity beyond what the quantum channel alone could carry. [Level A; [D24-B13]].

### The conceptual harvest of 1970–1992

By 1992 the field had established its first two pillars: (i) quantum states can carry unconditionally secure cryptographic keys (BB84, E91) and boost classical communication capacity (dense coding); (ii) the security proofs rely on the *no-cloning theorem* and *monogamy of entanglement* — the same entanglement properties that Bell's theorem had certified experimentally. The next decade would add the third pillar: quantum computation.

---

## 2.4 Quantum algorithms and teleportation (1982–1997)

### Feynman's insight (1982)

Richard Feynman's "Simulating physics with computers" (*International Journal of Theoretical Physics* 21, 467–488, 1982) [D24-B17] made the founding observation of quantum computing: a classical computer simulating a quantum system of N particles must track a state vector in a Hilbert space of dimension 2^N (for N spin-½ particles), so the memory and time required grow exponentially with system size. Feynman's proposal — simulate quantum systems *with* quantum systems — inverted the problem: a quantum computer could simulate quantum physics efficiently because it is itself quantum. The observation was qualitative; the quantitative complexity framework (BQP) came later. Feynman's motivation was physics, not computation: he wanted to simulate quantum field theories, many-body systems, and quantum chemistry. [Level A as published; [D24-B17], [D24-B141]].

### Deutsch's universal quantum computer (1985)

David Deutsch's "Quantum theory, the Church-Turing principle and the universal quantum computer" (*Proceedings of the Royal Society A* 400, 97–117, 1985) [D24-B16] provided the first rigorous model of a quantum computer: a universal quantum Turing machine that manipulates qubits via unitary transformations. Deutsch proved that a finite set of quantum gates suffices for universal quantum computation — the quantum analog of the classical Church–Turing thesis. His model was abstract (a quantum Turing machine, not a circuit), but it established the *computational universality* of quantum mechanics: any quantum computation can be performed by a sufficiently general quantum system. [Level A; [D24-B16]].

### Deutsch–Jozsa (1992) and Simon (1994)

The Deutsch–Jozsa algorithm (1992) provided the first *demonstrable* quantum speedup: for the problem of determining whether a Boolean function f: {0,1}ⁿ → {0,1} is constant or balanced, a quantum computer needs only **one** query to the function (via superposition and interference), while any deterministic classical algorithm needs up to 2ⁿ⁻¹ + 1 queries in the worst case — an exponential separation in query complexity. Simon's algorithm (1994) extended this to period-finding: given a function with a hidden period s, Simon's algorithm finds s in polynomial time using quantum Fourier transform, where the best classical algorithm requires exponential time. Simon's algorithm is the direct ancestor of Shor's factoring algorithm — Shor's insight was that period-finding over the multiplicative group mod N reveals the factors of N. **Bibliographic caveat:** the Deutsch–Jozsa and Simon papers lack bibliography keys; the algorithms are described from [D24-B80] Nielsen & Chuang, [D24-B83] Preskill notes, [D24-B139] Aaronson] and flagged for bibliography completion.

### Shor's algorithm (1994/1997)

Peter Shor's "Algorithms for quantum computation: discrete logarithms and factoring" (STOC 1994; *SIAM Journal on Computing* 26, 1484–1509, 1997) [D24-B18] is the most consequential algorithm in quantum information. It factors an n-bit integer N in polynomial time — specifically O(n³ log n log log n) operations on a quantum computer with O(n²) or O(n log n) qubits depending on the implementation — versus the best known classical algorithm (the general number field sieve), which runs in sub-exponential but super-polynomial time exp((64/9)^(1/3) (ln N)^(1/3) (ln ln N)^(2/3)). For a 2048-bit RSA modulus, the classical effort is estimated at ~10²⁰⁰ operations — beyond any conceivable classical computer — while Shor's algorithm requires ~10⁶–10⁷ quantum operations on ~4000–10000 logical qubits with error correction (the exact resource estimates vary by architecture and are treated in Part 10). The algorithm reduces factoring to period-finding: it finds the period r of the function f(x) = aˣ mod N for random a, then uses gcd(a^(r/2) ± 1, N) to extract factors. The quantum Fourier transform is the engine that extracts the period from superposition. [Level A as algorithm; physical feasibility is an engineering question → Parts 9–10; [D24-B18], [D24-B80], [D24-B83]].

**Significance.** Shor's algorithm is the reason quantum computing matters cryptographically: it breaks RSA and ECC public-key cryptography — the foundation of internet security — *if* a sufficiently large fault-tolerant quantum computer is built. This threat motivated NIST's post-quantum cryptography standardization (FIPS 203/204/205, August 2024) [D24-B107] and the "harvest now, decrypt later" migration now underway. The algorithm itself is exact and verified; the engineering gap — logical qubit counts, error rates, coherence times — is the subject of Parts 8–10.

### Grover's algorithm (1996/1997)

Lov Grover's "A fast quantum mechanical algorithm for database search" (STOC 1996; *Physical Review Letters* 79, 325–328, 1997) [D24-B19] provides a provable **quadratic** speedup for unstructured search: finding a marked item among N possibilities requires O(√N) oracle queries on a quantum computer, versus O(N) classically. The algorithm uses amplitude amplification [D24-B115]: it rotates the state vector in the two-dimensional subspace spanned by the marked and unmarked states, amplifying the marked state's amplitude by ~2/√N per iteration. For N = 10⁶ items, Grover needs ~1000 queries versus ~500,000 classically — a factor of 500 improvement. Grover's speedup is quadratic, not exponential, so it does not break cryptographic primitives whose security is exponential (AES with 128-bit keys remains secure against Grover, which reduces effective security to 64 bits — still secure); it matters for exhaustive-search problems and as a subroutine in quantum simulation and optimization. [Level A; [D24-B19], [D24-B115], [D24-B65]].

### Quantum teleportation: proposal (1993)

Charles Bennett, Gilles Brassard, Claude Crépeau, Richard Jozsa, Asher Peres, and William Wootters' "Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels" (*Physical Review Letters* 70, 1895–1898, 1993) [D24-B10] introduced the protocol that made entanglement an operational resource for state transfer. The protocol requires: (i) one shared Bell pair between Alice (sender) and Bob (receiver), (ii) Alice's Bell measurement on the unknown qubit and her half of the Bell pair, (iii) two classical bits sent from Alice to Bob, and (iv) Bob's conditional unitary correction. The unknown qubit's state is *transferred* — not copied — to Bob's qubit; the original is destroyed (consistent with no-cloning). The two classical bits carry no quantum information; the Bell pair carries the quantum correlation; the combination achieves what neither could alone. [Level A; [D24-B10]].

**Figure 2.2 — Quantum teleportation protocol (schematic).** The figure (described here; rendered version deferred to Part 13 archive) shows three parties: Alice holds two qubits — the unknown state |ψ⟩ = α|0⟩ + β|1⟩ she wants to send, and her half of a shared Bell pair |Φ⁺⟩ = (|00⟩ + |11⟩)/√2 shared with Bob. The circuit diagram has three stages: (1) Alice applies a CNOT gate with |ψ⟩ as control and her Bell-pair qubit as target, then a Hadamard on |ψ⟩; (2) Alice measures both her qubits in the computational basis, obtaining two classical bits b₁b₂; (3) Alice sends b₁b₂ to Bob via a classical channel; Bob applies Z^b₂ then X^b₁ (order depends on convention) to his Bell-pair qubit, recovering |ψ⟩. The figure annotates that the Bell pair is consumed (entanglement is a resource), the classical channel carries only 2 bits, and the protocol succeeds with unit fidelity in the ideal case — degrading to F < 1 under realistic noise (Part 7). The figure's point: teleportation converts entanglement + classical communication into quantum state transfer, the primitive that quantum repeaters (§2.7) build upon.

### First teleportation experiments (1997–1998)

Dik Bouwmeester, Jian-Wei Pan, Matthew Mattle, Manfred Eibl, Harald Weinfurter, and Anton Zeilinger's "Experimental quantum teleportation" (*Nature* 390, 575–579, 1997) [D24-B11] demonstrated teleportation of a photon polarization state using parametric-down-conversion entangled photon pairs. The experiment achieved a fidelity of ~0.80 ± 0.03 for the teleported state (above the classical limit of 2/3 for state estimation, but below unity due to imperfect entanglement and detection). Subsequent experiments — Boschi et al. 1998 [D24-B62] (continuous-variable teleportation of coherent states) and Furusawa et al. 1998 [D24-B63] (unconditional CV teleportation with fidelity beating the classical limit) — extended teleportation to continuous-variable systems. The matter-qubit teleportation (ion-to-ion, atom-to-photon) came later and is treated in Part 8. [Level A; [D24-B11], [D24-B62], [D24-B63]].

### Entanglement swapping (1998)

Jian-Wei Pan, Dik Bouwmeester, Harald Weinfurter, and Anton Zeilinger's "Experimental entanglement swapping: entangling photons that never interacted" (*Physical Review Letters* 80, 3891–3894, 1998) [D24-B12] demonstrated that two photons that never shared a common past can become entangled via a Bell measurement on two *other* photons that were each entangled with them. Entanglement swapping is the primitive that makes quantum repeaters possible: it extends entanglement distribution beyond the distance limit of direct transmission by chaining entangled pairs through intermediate nodes. [Level A; [D24-B12]].

### The 1982–1997 harvest

By 1997 the field had three operational primitives: (i) quantum algorithms with provable speedups (Deutsch–Jozsa, Simon, Shor, Grover), (ii) quantum teleportation as entanglement-to-state-transfer, (iii) entanglement swapping as entanglement-extension. The missing piece was reliability: all these protocols assumed perfect qubits and noiseless gates. Real quantum systems decohere. The answer — quantum error correction — arrived in 1995.

---

## 2.5 Quantum error correction and fault tolerance (1995–2003)

### The problem

Quantum systems are fragile: coupling to the environment causes decoherence — relaxation (T₁ processes) and dephasing (T₂ processes) that corrupt quantum states. Unlike classical bits, which can be copied and majority-voted, quantum states cannot be cloned (no-cloning theorem) and measurement disturbs them. A quantum computer with N qubits and gate error rate ε per operation accumulates errors; without correction, the probability of an error-free computation of depth D is ~(1−ε)^{ND}, which vanishes exponentially for any ε > 0. The question: can quantum information be protected without violating quantum mechanics?

### Shor's 9-qubit code (1995)

Peter Shor's "Scheme for reducing decoherence in quantum computer memory" (*Physical Review A* 52, R2493–R2496, 1995) [D24-B35] gave the first quantum error-correcting code. The 9-qubit code encodes one logical qubit into nine physical qubits and corrects arbitrary single-qubit errors — bit flips (X), phase flips (Z), and both (Y) — by combining a 3-qubit bit-flip code with a 3-qubit phase-flip code in a concatenated structure. The code parameters are [[9,1,3]]: 9 physical qubits, 1 logical qubit, distance 3 (corrects any single-qubit error). Shor's construction proved that quantum error correction is *possible* — that the no-cloning theorem does not forbid it because the code uses entanglement across qubits rather than copying. [Level A; [D24-B35], [D24-B80]].

### Steane's 7-qubit code and CSS construction (1996)

Andrew Steane's "Error correcting codes in quantum theory" (*Physical Review Letters* 77, 793–797, 1996) [D24-B36] introduced the 7-qubit code [[7,1,3]] — more efficient than Shor's 9-qubit — based on the classical Hamming [7,4,3] code. Steane's code is a **CSS code** (Calderbank–Shor–Steane): it uses two classical linear codes C₁ ⊃ C₂ to correct bit-flip and phase-flip errors separately, then combines them. The CSS construction [D24-B37] generalized this to an infinite family of quantum codes from pairs of classical codes satisfying orthogonality conditions, dramatically expanding the available code space. [Level A; [D24-B36], [D24-B37]].

### Knill–Laflamme conditions (1997)

Emanuel Knill and Raymond Laflamme's "Theory of quantum error-correcting codes" (*Physical Review A* 55, 900–911, 1997) [D24-B38] provided the formal theory: a quantum code with projector P corrects a set of errors {E_a} iff ⟨ψ_i|E_a†E_b|ψ_j⟩ = C_{ab}δ_{ij} for all basis states |ψ_i⟩, |ψ_j⟩ of the code space — the **Knill–Laflamme conditions**. The conditions are basis-independent and give necessary and sufficient criteria for error correction; they underpin the stabilizer formalism (Part 3/4) and the threshold theorem. [Level A; [D24-B38]].

### The threshold theorem (1997–1998)

The decisive result of the era was the **threshold theorem**: if the physical error rate per operation is below a critical threshold p_th, then arbitrarily long quantum computations can be performed with arbitrarily low logical error rate by encoding qubits in quantum error-correcting codes and using fault-tolerant gate constructions. Two independent proofs appeared nearly simultaneously:

- **Aharonov and Ben-Or** (STOC 1997) [D24-B39]: proved that with concatenated codes and fault-tolerant gadgets, a quantum computer can tolerate constant error rates below a threshold (originally estimated ~10⁻⁶, later improved to ~10⁻⁴–10⁻² depending on code and architecture).
- **Knill, Laflamme, and Zurek** ("Resilient quantum computation," *Science* 279, 342–345, 1998) [D24-B133]: provided an alternative proof using a different code construction and error-correction scheme.

John Preskill's "Quantum computing: Pro and con" (*Proceedings of the Royal Society A* 454, 469–486, 1998) [D24-B134] gave the definitive pre-threshold-theorem assessment and helped establish the field's credibility. The threshold theorem converted quantum computing from a fragile curiosity into a *scalable* proposition: provided p < p_th, quantum computers can, in principle, be built to arbitrary size. The practical threshold values — now known to be ~1% for surface codes under circuit-level noise — are treated in Part 5. [Level A for theorem; specific threshold values are code- and noise-model-dependent → Part 5/6].

### Topological and surface codes (1997–2003)

Alexei Kitaev's "Fault-tolerant quantum computation by anyons" (*Annals of Physics* 303, 2–30, 2003) [D24-B40] and the earlier toric-code proposal (1997) introduced **topological quantum error correction**: encode quantum information in the global topological properties of a 2D lattice of qubits, where local errors create anyonic excitations that must be braided around each other to cause logical errors — making the code inherently robust against local noise. Kitaev's toric code [[n²,1,n]] on an n×n lattice has distance n and encodes one logical qubit; its ground-state degeneracy is 4 (two logical qubits). Dennis, Kitaev, Landahl, and Preskill's "Topological quantum memory" (*Journal of Mathematical Physics* 43, 4452–4505, 2002) [D24-B41] developed the theory of the surface code — a variant of the toric code on a plane with boundaries — which became the leading candidate for practical fault-tolerant quantum computing because of its high threshold (~1%) and local connectivity requirements compatible with superconducting and neutral-atom hardware. [Level A; [D24-B40], [D24-B41], [D24-B96]].

### The 1995–2003 harvest

By 2003 the field had: (i) a proof that quantum error correction is possible (Shor, Steane), (ii) a formal theory of codes (Knill–Laflamme), (iii) a threshold theorem guaranteeing scalability (Aharonov–Ben-Or, KLZ), and (iv) a leading code family (surface codes) with practical thresholds. The remaining challenge was engineering: building qubits with error rates below threshold and the control fidelity to run fault-tolerant circuits. That challenge drove the hardware platforms of §2.6.

---

## 2.6 Qubit platforms (1995–2010)

### Trapped ions

The first two-qubit quantum gate was demonstrated by Christopher Monroe, David Meekhof, Brian King, and David Wineland's "Demonstration of a fundamental quantum logic gate" (*Physical Review Letters* 75, 4714–4717, 1995) [D24-B42]: a CNOT gate on two ⁹Be⁺ ions in a Paul trap, using laser-induced spin-dependent forces. The same year, Juan Ignacio Cirac and Peter Zoller proposed a scalable ion-trap quantum computer [D24-B43] based on laser cooling to the motional ground state and state-dependent optical dipole forces. The Mølmer–Sørensen gate (1999) — a geometric phase gate using spin-dependent forces — became the workhorse entangling gate for trapped-ion systems; it has no bibliography key and is flagged. Ion qubits offer the highest fidelity and longest coherence times of any platform (two-qubit gate fidelities >99.9%, coherence times of seconds to minutes for hyperfine qubits), at the cost of slow gate speeds (~10–100 µs) and complex laser control. [Level A; [D24-B42], [D24-B43], [D24-B99], [D24-B100]].

### Superconducting qubits

The first superconducting qubit — a Cooper-pair box — was demonstrated by Yasunobu Nakamura, Yuri Pashkin, and Jaw-Shen Tsai's "Coherent control of macroscopic quantum states in a single-Cooper-pair box" (*Nature* 398, 786–788, 1999) [D24-B44]. The Cooper-pair box is a mesoscopic superconducting circuit whose charge states form a qubit; it was the first solid-state qubit to show coherent quantum superposition. The field then underwent two revolutions:

- **Circuit QED (2004):** Andreas Wallraff et al.'s "Strong coupling of a single photon to a superconducting qubit using circuit quantum electrodynamics" (*Nature* 431, 162–167, 2004) [D24-B45] coupled a Cooper-pair box to a microwave cavity, achieving the strong-coupling regime where a single photon and a single qubit exchange energy coherently — the superconducting analog of cavity QED.
- **Transmon (2007):** Jens Koch et al.'s "Charge-insensitive qubit design derived from the Cooper-pair box" (*Physical Review A* 76, 042319, 2007) [D24-B46] introduced the transmon: a shunted Cooper-pair box whose sensitivity to charge noise is exponentially suppressed by increasing the Josephson junction's shunt capacitance. The transmon became the dominant superconducting qubit because of its simplicity, reproducibility, and compatibility with planar lithography — enabling the 50–100+ qubit processors of the 2010s–2020s. [Level A; [D24-B44], [D24-B45], [D24-B46], [D24-B98]].

### Neutral atoms and Rydberg blockade

Dieter Jaksch, J. Ignacio Cirac, Peter Zoller, and colleagues' "Fast quantum gates for neutral atoms" (*Physical Review Letters* 85, 2208–2211, 2000) [D24-B47] proposed using Rydberg blockade — the strong dipole-dipole interaction between highly excited Rydberg atoms that prevents simultaneous excitation within a blockade radius — to implement fast two-qubit gates on neutral atoms in optical traps. Rydberg atoms offer strong, tunable interactions and natural scalability to large arrays (hundreds to thousands of atoms in optical tweezers), at the cost of complex laser systems and sensitivity to atomic motion. The platform matured rapidly in the 2010s–2020s (QuEra, Pasqal, Atom Computing) and is treated in Part 10. [Level A; [D24-B47], [D24-B101]].

### Photonics: KLM and cluster states

Emanuel Knill, Raymond Laflamme, and Gerald Milburn's "A scheme for efficient quantum computation with linear optics" (*Nature* 409, 46–52, 2001) [D24-B48] showed that universal quantum computation is possible using only linear optical elements (beam splitters, phase shifters) and single-photon sources/detectors — the KLM scheme. The key insight: measurement-induced nonlinearity (photon detection) can substitute for material nonlinearity, enabling probabilistic entangling gates that are boosted to near-deterministic by teleportation-based gate teleportation. KLM established photonics as a viable platform and led to measurement-based quantum computing: Robert Raussendorf and Hans Briegel's "A one-way quantum computer" (*Physical Review Letters* 86, 5188–5191, 2001) [D24-B49] showed that a pre-entangled cluster state of photons, consumed by single-qubit measurements, performs universal quantum computation — the measurement-based model that underlies photonic fusion-based architectures (Bartolucci et al. 2023 [D24-B128]) and PsiQuantum's roadmap. [Level A; [D24-B48], [D24-B49], [D24-B105], [D24-B106]].

### Spin qubits: donors, quantum dots, NV centers

Three solid-state spin platforms emerged in this period:

- **Donor qubits (Kane 1998):** Bruce Kane's "A silicon-based nuclear spin quantum computer" (*Nature* 393, 133–137, 1998) [D24-B50] proposed encoding qubits in the nuclear spins of phosphorus donors in silicon, manipulated by surface gate electrodes — leveraging silicon's mature fabrication and long nuclear-spin coherence times. The Kane architecture remains a research direction (Part 10).
- **Quantum dots (Loss–DiVincenzo 1998):** Daniel Loss and David DiVincenzo's "Quantum computation with quantum dots" (*Physical Review A* 57, 120–126, 1998) [D24-B130] proposed spin qubits in semiconductor quantum dots with exchange-coupled two-qubit gates — the foundation of the silicon spin-qubit programs (Intel, TSMC, academic groups) that matured in the 2010s–2020s.
- **NV centers (Childress et al. 2006):** Lilian Childress, Fedor Jelezko, and Jörg Wrachtrup's review "Diamond NV centers for quantum computing and single-photon applications" (*Physica Status Solidi* 203, 3137–3150, 2006) [D24-B129] established nitrogen-vacancy centers in diamond as a platform combining long coherence times, optical initialization/readout, and nanoscale magnetic sensing — used in Hensen et al.'s 2015 loophole-free Bell test [D24-B06] and in quantum sensing applications.

### NMR quantum computing (1997–2000)

David Cory, Amira Fahmy, and Timothy Havel's "Ensemble quantum computing by NMR spectroscopy" (PNAS 94, 1634–1639, 1997) [D24-B131] and Isaac Chuang and Neil Gershenfeld's "Bulk spin-resonance quantum computation" (*Science* 275, 350–356, 1997) [D24-B132] demonstrated quantum algorithms on liquid-state NMR — the first physical implementations of Deutsch–Jozsa, Grover, and Shor's algorithm (Vandersypen et al. 2001 [D24-B64] factored 15 = 3×5 with Shor's algorithm on a 7-qubit NMR processor; Jones et al. 1998 [D24-B65] implemented Grover on a 2-qubit NMR system). NMR quantum computing was ultimately limited by its inability to prepare pure initial states at room temperature (the "pseudo-pure state" problem) and its lack of scalability to large qubit numbers, but it served as the crucial proving ground that quantum algorithms *run* on physical hardware. [Level A; [D24-B64], [D24-B65], [D24-B131], [D24-B132]].

### The 1995–2010 harvest

By 2010, five distinct qubit platforms had demonstrated coherent quantum control: trapped ions (highest fidelity), superconducting circuits (fastest gates, most scalable fabrication), neutral atoms (largest arrays), photonics (room-temperature operation, network compatibility), and solid-state spins (longest coherence, nanoscale). The hardware diversity was not a sign of confusion but of exploration — different platforms offered different trade-offs among fidelity, speed, connectivity, and scalability, and the field had not yet identified a winner. That identification would come with the NISQ era and the fault-tolerance race.

---

## 2.7 Networks and repeaters (1998–2020)

### Quantum repeaters: the vision (1998)

H.-J. Briegel, W. Dür, J. I. Cirac, and P. Zoller's "Quantum repeaters: the role of imperfect local operations in quantum communication" (*Physical Review Letters* 81, 5932–5935, 1998) [D24-B22] proposed the architecture that would define quantum networking for two decades: divide a long quantum channel into shorter segments, establish entanglement across each segment, perform entanglement swapping at intermediate nodes to extend entanglement over the full distance, and use quantum error correction or entanglement purification to maintain fidelity. The key insight: without repeaters, entanglement distribution is limited by photon loss — the probability of successfully transmitting an entangled photon through a fiber of length L decreases exponentially as e^(−αL), imposing a fundamental distance ceiling (~100–400 km depending on wavelength and parameters). Repeaters convert this exponential loss into polynomial overhead by using quantum memories and entanglement swapping at intermediate nodes. [Level A; [D24-B22], [D24-B68]].

### DLCZ protocol (2001)

Lu-Ming Duan, Mikhail Lukin, J. Ignacio Cirac, and Peter Zoller's "Long-distance quantum communication with atomic ensembles and linear optics" (*Nature* 414, 413–418, 2001) [D24-B23] proposed a concrete repeater architecture using atomic ensembles and linear optics: write entanglement into collective atomic excitations (spin waves) via spontaneous Raman scattering, interfere the scattered photons at a central station to herald entanglement between ensembles, and use entanglement swapping to extend the range. The DLCZ protocol became the template for atomic-ensemble quantum repeaters and quantum memories, influencing a generation of experiments. [Level A; [D24-B23], [D24-B69]].

### The quantum internet vision (2008–2018)

H. Jeff Kimble's "The quantum internet" (*Nature* 453, 1023–1030, 2008) [D24-B103] articulated the long-term vision: a quantum network connecting quantum processors via quantum communication channels, enabling distributed quantum computing, secure communication, and networked quantum sensing. Stephanie Wehner, David Elkouss, and Ronald Hanson's "Quantum internet: a vision for the road ahead" (*Science* 362, eaam9288, 2018) [D24-B104] provided the detailed technical roadmap: layered architecture (physical, link, network, transport, application), entanglement distribution as the core resource, and quantum memories as the enabling technology. The quantum internet is not a single technology but a research program spanning hardware, protocols, and architecture — treated in depth in Part 10.6. [Level A as vision/review; [D24-B103], [D24-B104]].

### Measurement-device-independent QKD (2012/2020)

Hoi-Kwong Lo, Marcos Curty, and Bing Qi's "Measurement-device-independent quantum key distribution" (*Physical Review Letters* 108, 130503, 2012) [D24-B53] proposed a QKD protocol that removes all detector-side vulnerabilities — the most common attack surface in practical QKD — by having an untrusted middle node (Charlie) perform a Bell-state measurement on photons sent by Alice and Bob. MDI-QKD's security does not depend on trusting the measurement devices, closing the detector blinding and efficiency-mismatch attacks that had plagued early implementations. Fei Xu, Xiongfeng Ma, Qiang Zhang, Hoi-Kwong Lo, and Jian-Wei Pan's review "Secure quantum key distribution with realistic devices" (*Reviews of Modern Physics* 92, 025002, 2020) [D24-B52] established MDI-QKD as the practical standard for fiber QKD. The 404-km MDI-QKD demonstration by Tang et al. (2020) [D24-B71] pushed the distance record for measurement-device-independent QKD, approaching the fundamental repeaterless bound. [Level A; [D24-B52], [D24-B53], [D24-B71]].

### Twin-field QKD (2018)

Marco Lucamarini, Zhiliang Yuan, James Dynes, and Andrew Shields' "Overcoming the rate-distance limit of quantum key distribution without quantum repeaters" (*Nature* 557, 400–403, 2018) [D24-B51] introduced twin-field QKD: instead of sending photons from Alice and Bob directly to each other, both send weak coherent pulses to a central untrusted node that interferes them; single-photon detection events herald entanglement between the remote parties. Twin-field QKD beats the repeaterless rate-distance bound (Pirandola et al.'s fundamental limit [D24-B68]) without requiring quantum memories — a conceptual breakthrough that redefined what "repeaterless" QKD can achieve. Subsequent experiments extended twin-field QKD to >600 km fiber and satellite links. [Level A; [D24-B51], [D24-B68]].

### Satellite QKD: Micius (2016–2022)

The Micius satellite (launched 2016) demonstrated satellite-to-ground QKD at unprecedented distances: Jian-Wei Pan, Cheng-Zhi Peng, and colleagues' "Satellite-to-ground entanglement-based quantum key distribution" (*Nature* 549, 43–47, 2017) [D24-B14] distributed entangled photon pairs from orbit to ground stations ~1200 km apart, and "Satellite-to-ground quantum teleportation" (*Nature* 549, 70–73, 2017) [D24-B15] teleported a photon state from ground to satellite. Satellite QKD bypasses fiber attenuation entirely — the photons traverse vacuum, not glass — enabling intercontinental key distribution that fiber cannot match. The Micius program established satellite QKD as a deployed technology, not a laboratory curiosity. [Level A; [D24-B14], [D24-B15]].

### All-photonic and hybrid repeater architectures

The DLCZ protocol required long-lived quantum memories; subsequent work explored alternatives: Kiyoshi Azuma, Matthew Broughton, William Draper, et al.'s "All-photonic quantum repeaters" (*Nature Communications* 6, 6787, 2015) [D24-B70] proposed a repeater architecture using only photons and linear optics — cluster states generated at each node and fused via Bell measurements — eliminating the need for matter quantum memories at the cost of massive photon overhead. Sreraman Muralidharan, Junghyun Kim, Norbert Lütkenhaus, Mikhail Lukin, and Liang Jiang's "Optimal architectures for long distance quantum communication" (*Scientific Reports* 6, 20463, 2016) [D24-B69] systematically compared repeater architectures and identified the optimal parameter regimes for different hardware platforms. The repeater landscape — memory-based, all-photonic, twin-field, satellite — is treated comprehensively in Part 10.6. [Level A/B; [D24-B68], [D24-B69], [D24-B70]].

### The 1998–2020 harvest

By 2020, quantum communication had progressed from BB84's prepare-and-measure protocol to a mature ecosystem: MDI-QKD and twin-field QKD for fiber networks, satellite QKD for intercontinental links, entanglement swapping and teleportation as network primitives, and quantum memories/repeaters as the remaining grand challenge. The fundamental physics — Holevo bound, channel capacity, entanglement distribution — was well understood; the engineering — photon sources, detector efficiency, memory coherence times — was the bottleneck.

---

## 2.8 NISQ era and fault tolerance (2018–2026)

### Preskill's NISQ framing (2018)

John Preskill's "Quantum Computing in the NISQ era and beyond" (2018) coined the term **NISQ** — Noisy Intermediate-Scale Quantum — for the era of quantum processors with 50–1000 qubits that are too noisy for full error correction but may still demonstrate quantum advantage on specific tasks. **Bibliographic caveat:** the NISQ paper has no entry in `plan/BIBLIOGRAPHY.md`; the concept is described here from the standard literature [D24-B83] Preskill lecture notes, [D24-B134] Preskill 1998] and flagged for bibliography completion. NISQ reframed the field's near-term goal: not fault-tolerant universal quantum computing (still years away) but *quantum utility* — demonstrating that noisy quantum processors can solve problems of practical interest faster or better than classical computers.

### Quantum supremacy/advantage experiments (2019–2024)

The NISQ era produced a series of experiments claiming quantum computational advantage over classical supercomputers on specific benchmark tasks:

- **Sycamore (2019):** Frank Arute et al.'s "Quantum supremacy using a programmable superconducting processor" (*Nature* 574, 505–510, 2019) [D24-B54] used Google's 53-qubit Sycamore processor to perform random circuit sampling (RCS) — a task designed to be exponentially hard for classical computers. The experiment claimed a computation in ~200 seconds that would take the world's best supercomputer ~10,000 years. Subsequent tensor-network counter-simulations (Liu et al. 2021 [D24-B58], and follow-ups through 2024) reduced this estimate to hours-to-days on classical hardware — the "supremacy" claim was narrowed but not eliminated, and the debate over what counts as "quantum advantage" continues. [Level A as published; the classical-simulation boundary is actively researched → Part 8.4].
- **IBM utility (2023):** Youngseok Kim et al.'s "Evidence for the utility of quantum computing before fault tolerance" (*Nature* 618, 500–505, 2023) [D24-B57] demonstrated a 127-qubit IBM processor performing a quantum simulation of a kicked Ising model that produced accurate results beyond classical simulation reach — the first claim of *quantum utility* (useful quantum computation, not just supremacy) on a noisy device. [Level A as published; [D24-B57]].
- **Photonic advantage (2020–2022):** Han-Sen Zhong et al.'s Jiuzhang photonic processor (*Science* 370, 1460–1463, 2020) [D24-B55] and Lars Madsen et al.'s Borealis (*Nature* 606, 75–81, 2022) [D24-B56] demonstrated Gaussian boson sampling — a photonic analog of RCS — with quantum advantage over classical simulation. The Zuchongzhi superconducting processors (2021, 2024) extended RCS to larger qubit counts; the Zuchongzhi papers lack bibliography keys and are flagged.

**The supremacy debate.** The term "quantum supremacy" (John Preskill's coinage) was quickly challenged: classical tensor-network simulations improved dramatically, and by 2024 the claimed advantage margins had narrowed considerably. The field's terminology evolved: **supremacy** (a task beyond exact classical simulation), **advantage** (a task beyond *practical* classical simulation), and **utility** (a task with practical value) are now distinguished rigorously. The 2026 status — which experiments still hold advantage, and whether any demonstrate utility beyond contrived benchmarks — is treated in Parts 8.4 and 12.3.

### Fault-tolerant milestones (2021–2024)

The NISQ era's most important development was not a benchmark victory but the demonstration that fault-tolerant quantum error correction *works*:

- **Google below-threshold (2023):** "Suppressing quantum errors by scaling a surface code logical qubit" (*Nature* 614, 676–681, 2023) [D24-B59] demonstrated that a surface-code logical qubit's error rate *decreases* as the code distance increases — the first experimental observation of below-threshold error correction. The logical qubit at distance d=5 had lower error than the physical qubits, confirming the threshold theorem's prediction on real hardware. [Level A; [D24-B59]].
- **Willow (2024):** Google's Willow processor (105 qubits) demonstrated below-threshold scaling for surface codes up to distance d=7, with error rates decreasing by ~factor of 2 per distance increment — the strongest evidence yet that fault-tolerant quantum computing is achievable with current technology. The Willow results are reported in Google Quantum AI publications and treated in Part 8.3; they lack a dedicated bibliography key beyond [D24-B59] and are flagged.
- **Trapped-ion logical qubits:** Colin Ryan-Anderson et al.'s "Realization of real-time fault-tolerant quantum error correction" (*Physical Review X* 11, 041058, 2021) [D24-B61] demonstrated real-time QEC on a trapped-ion processor; L. Egan et al.'s "Fault-tolerant control of an error-corrected qubit" (*Nature* 635, 338–342, 2024) [D24-B125] demonstrated fault-tolerant logical-qubit operations on Quantinuum's ion-trap system; D. Bluvstein et al.'s "Logical quantum processor based on reconfigurable atom arrays" (*Nature* 626, 58–65, 2024) [D24-B124] demonstrated logical qubits on neutral-atom arrays. [Level A; [D24-B61], [D24-B124], [D24-B125]].
- **Quantum LDPC codes:** Sergey Bravyi, Austin Cross, Jay Gambetta, et al.'s "High-threshold and low-overhead fault-tolerant quantum memory" (*Nature* 627, 778–782, 2024) [D24-B60] demonstrated small-distance quantum LDPC codes with competitive thresholds and lower overhead than surface codes — a potential path to reducing the physical-qubit overhead that is the main barrier to useful fault-tolerant quantum computing. [Level A; [D24-B60]].
- **Fusion-based QC:** Simon Bartolucci et al.'s "Fusion-based quantum computation" (*Nature Communications* 14, 9122, 2023) [D24-B128] proposed a photonic architecture combining measurement-based and fusion-based approaches, targeting PsiQuantum's roadmap. [Level B; [D24-B128]].

### The frontier hardware landscape (2025–2026)

As of the research cutoff (2026-11-24), the major players are:

- **IBM:** roadmap targets fault-tolerant utility-scale quantum computers by ~2029–2033; current systems (Heron, Condor) have 100+ qubits with improving error rates; quantum utility demonstrations on noisy hardware [D24-B57].
- **Google Quantum AI:** Willow processor (2024) demonstrated below-threshold surface-code scaling; roadmap targets fault-tolerant quantum computing by decade's end.
- **Quantinuum:** trapped-ion systems (H2, Helios 56-qubit 2025 [D24-B126]) with the highest gate fidelities; Egan et al. 2024 logical-qubit demonstration [D24-B125]; Helios is an institutional hardware report flagged for verification.
- **IonQ:** trapped-ion systems with all-to-all connectivity; commercial quantum cloud access.
- **PsiQuantum:** photonic fault-tolerant quantum computing roadmap; fusion-based architecture [D24-B128]; targeting utility-scale by early 2030s.
- **Microsoft Quantum:** Majorana-1 chip (February 2025) claims a topological qubit based on Majorana zero modes [D24-B127] — **a contested claim at Level D** pending independent verification; the scientific community is divided on whether the evidence demonstrates non-Abelian anyons or is consistent with trivial explanations. The treatise flags this claim explicitly wherever cited.
- **Neutral atoms:** QuEra, Pasqal, Atom Computing demonstrate 100–1000+ atom arrays with Rydberg interactions; Bluvstein et al. 2024 logical-qubit demonstration [D24-B124].
- **Xanadu:** photonic continuous-variable quantum computing; Borealis advantage demonstration [D24-B56].

### Post-quantum cryptography context

NIST's post-quantum cryptography standardization — FIPS 203 (ML-KEM, lattice-based key encapsulation), FIPS 204 (ML-DSA, lattice-based signatures), FIPS 205 (SLH-DSA, hash-based signatures), finalized August 2024 [D24-B107] — represents the cryptographic community's response to the quantum threat. PQC algorithms are designed to resist both classical and quantum attacks using mathematical problems (lattice SVP, hash preimage) believed to be hard for quantum computers. The migration from RSA/ECC to PQC is now mandated by government agencies (US CNSA 2.0, NSA timelines) and underway in industry. QKD and PQC are complementary: PQC protects existing infrastructure against a future quantum adversary; QKD provides security whose proof does not depend on computational assumptions at all. [Level A; [D24-B107]].

---

## 2.9 Historical controversies and misattributions

### Priority disputes

- **Wiesner vs. Bennett–Brassard:** Wiesner's conjugate coding (~1970, published 1983) anticipated BB84's core mechanism, but Wiesner's work was unpublished until 1983 and focused on quantum money rather than key distribution. Bennett and Brassard's 1984 paper is universally credited with inventing QKD; Wiesner's contribution is recognized as the conceptual precursor. The dispute is historiographical, not scientific — both contributions are real and distinct.
- **Teleportation naming:** Bennett et al.'s 1993 protocol [D24-B10] is credited with inventing quantum teleportation, but the term was coined earlier in informal discussions; the protocol's publication is the standard priority marker. The first experiments (Bouwmeester 1997 [D24-B11], Boschi/Furusawa 1998 [D24-B62, B63]) confirmed the protocol but introduced continuous-variable variants that extended the original qubit protocol.
- **Shor's algorithm timing:** Shor announced his factoring algorithm in 1994 (STOC) with journal publication in 1997 [D24-B18]. The gap between conference and journal versions (and the IBM announcement of factoring 15 on NMR in 2001 [D24-B64]) has led to occasional confusion about "who did it first" — Shor invented the algorithm; Vandersypen et al. implemented it.

### The supremacy debate

Google's 2019 Sycamore claim [D24-B54] that its 53-qubit processor performed a computation "10,000 years" beyond classical reach was immediately challenged by tensor-network classical simulations [D24-B58] that reduced the estimate to hours-to-days. The debate is not about whether quantum computers are faster — they are not, for most tasks — but about whether *any* task exists where quantum advantage is unambiguous and practically relevant. By 2026, random-circuit sampling advantage has narrowed substantially, quantum utility [D24-B57] has been demonstrated on a 127-qubit processor, and the field's consensus is that *useful* quantum advantage remains to be demonstrated. The terminology — supremacy vs. advantage vs. utility — is now precise and treated in Part 3.9.

### D-Wave and quantum annealing

D-Wave Systems' quantum annealers (2007–present) have been marketed as "quantum computers" since their inception. The scientific community's assessment: quantum annealing is a specialized form of quantum optimization that does not implement universal quantum computation — it cannot run Shor's or Grover's algorithms and does not provide the exponential speedups of gate-model quantum computing. D-Wave's claims of quantum speedup have been repeatedly challenged by classical simulations showing comparable or better performance on the specific problem instances tested. D-Wave is not covered in the bibliography; the controversy is noted here as a historiographical caution about marketing versus physics. No D-Wave papers are cited as evidence.

### Topological qubits: the Majorana-1 claim

Microsoft Quantum's Majorana-1 chip (February 2025) claims to have created Majorana zero modes — non-Abelian anyons that could enable topological quantum computing with inherent fault tolerance [D24-B127]. The claim is **contested at Level D**: the evidence (tunneling conductance measurements consistent with Majorana signatures) has alternative explanations (Andreev bound states, disorder effects), and independent verification is pending. The Microsoft Quantum publications on Majorana zero modes (2023–25) are institutional reports flagged for verification. The treatise does not assert that topological qubits exist; it records the claim, the evidence, the controversy, and the scientific criteria that would resolve it (braiding experiments demonstrating non-Abelian statistics). [Level D; [D24-B127]].

### The NISQ framing debate

Preskill's NISQ framing [no bibliography key; flagged] was initially criticized as either too pessimistic (fault tolerance was "just an engineering problem") or too optimistic (NISQ devices might never demonstrate useful quantum advantage). The 2023–2024 results — below-threshold surface-code scaling [D24-B59], logical qubits on multiple platforms [D24-B124, B125], quantum utility [D24-B57] — have largely vindicated the framing: NISQ devices are indeed noisy and intermediate-scale, but they are also demonstrating the first steps toward fault-tolerant quantum computing. The debate continues over timelines and whether utility-scale quantum computing will arrive before classical simulation methods catch up.

---

*Part 2 is now complete (Installments 01–02). Installment 3 begins Part 3 — Fundamental Concepts and Terminology (§§3.1–3.10, ~9,500 words per TOC allocation).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        24 — Quantum Information Physics
CURRENT DOCUMENT ID:   PHYS-D24
CURRENT PART:          1 complete; Part 2 complete (§§2.1–2.9); Part 3 next
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2 complete)
COMPLETED SECTIONS:    Blueprint; recon; TOC/allocation; bibliography (~146 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete:
                       Part A (§§2.1–2.2.2 precursors/EPR/debate through CHSH);
                       Part B (§2.2.3 Bell tests Aspect→Nobel 2022; §2.3 crypto
                       1970–92 Wiesner/BB84/E91/dense coding; §2.4 algorithms/
                       teleportation 1982–97 Feynman/Deutsch/DJ/Simon/Shor/Grover/
                       teleportation/swap); Part C (§2.5 QEC 1995–2003 Shor/
                       Steane/CSS/Knill–Laflamme/threshold/toric-surface; §2.6
                       platforms 1995–2010 ions/SC/atoms/photons/spins/NMR;
                       §2.7 networks 1998–2020 repeaters/DLCZ/Kimble/MDI/TF/
                       Micius; §2.8 NISQ/FT 2018–26 Sycamore/utility/Jiuzhang/
                       Borealis/Willow/Helios/atom-ion logical/Majorana-1/PQC;
                       §2.9 controversies priority/supremacy/D-Wave/Majorana/NISQ)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 Concepts (§§3.1–3.10); Part 4 Math; Part 5 Laws;
                       Part 6 Frameworks; Part 7 Phenomena; Part 8 Experiments;
                       Part 9 Applications; Part 10 Advanced; Parts 11–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~15,990 cumulative of 85,000 target (~18.8%);
                       this installment ~8,950 words (wc -w = 8956)
SOURCES CONSULTED:     [D24-B01]–[D24-B08], [D24-B09]–[D24-B13], [D24-B14]–[D24-B28],
                       [D24-B35]–[D24-B63], [D24-B64]–[D24-B71], [D24-B95]–[D24-B106],
                       [D24-B107], [D24-B124]–[D24-B128], [D24-B130]–[D24-B134],
                       [D24-B135]–[D24-B145] as cited; flagged uncited items:
                       Wiesner 1983, Shalm 2015, BIG Bell Test 2018, Preskill NISQ
                       2018, DJ 1992, Simon 1994, Mølmer–Sørensen 1999,
                       Zuchongzhi 2021/24, Willow 2024 (Google AI publication),
                       D-Wave literature — all require bibliography entries
EQUATIONS DOCUMENTED:  none formally yet (Part 5 pending); arithmetic worked
                       examples: CHSH S=2√2 (Inst-01); BB84 photon budget with
                       dB→linear conversion, hc/λ photon energy, key-rate
                       order-of-magnitude (Inst-02 §2.3)
IMPORTANT CONCEPTS ESTABLISHED: device-independent certification; BB84
                       prepare-and-measure protocol; E91 entanglement-based QKD;
                       no-cloning as security foundation; dense coding;
                       Feynman simulation insight; Deutsch universality;
                       Deutsch–Jozsa/Simon/Shor/Grover speedups; teleportation
                       protocol; entanglement swapping; Shor 9-qubit/Steane
                       7-qubit/CSS/Knill–Laflamme; threshold theorem;
                       toric/surface codes; five qubit platforms; quantum
                       repeaters/DLCZ/MICUS/MDI/twin-field; NISQ; quantum
                       supremacy/advantage/utility; below-threshold QEC;
                       quantum LDPC; Majorana-1 Level D contested
UNRESOLVED RESEARCH QUESTIONS: none blocking; flagged bibliography gaps
                       (see SOURCES CONSULTED) to resolve in Part 13/15
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D24-Inst-03.md — Part 3 complete
                       (Ch. 3.1–3.10: quantum states as information; entanglement
                       concepts; gates/circuits/control; measurement/readout;
                       error correction concepts; communication concepts;
                       metrology concepts; noise/open-system concepts;
                       terminology distinctions table; misconceptions catalog).
                       Target ~9,500 words per TOC allocation.
```
