---
title: "PHYS-D24 QUANTUM INFORMATION PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D24-RECON
version: "1.1 — 2026-11-24 (supersedes v1.0 hardware-only framing; scope expanded to full QIP physics)"
target_treatise_length: "85,000 words (documented deviation above blueprint-standard 75k; see TOC allocation justification)"
department: "V — Quantum and Fundamental Physics | **Domain number:** 24 | **Blueprint order:** #24"
---
# PHYS-D24 QUANTUM INFORMATION PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D24-RECON
**VERSION:** 1.1 — 2026-11-24 (supersedes v1.0 hardware-only framing; scope expanded to full QIP physics)
**Target treatise length:** 85,000 words (documented deviation above blueprint-standard 75k; see TOC allocation justification)
**Department:** V — Quantum and Fundamental Physics | **Domain number:** 24 | **Blueprint order:** #24

---

## 1. Discipline identity

Quantum Information Physics is the physical discipline that treats quantum systems — qubits, qudits, photonic modes, spin ensembles, superconducting circuits — as information carriers and asks what their genuinely quantum properties (superposition, entanglement, measurement back-action, channel capacity) can do physically: compute, communicate, sense, and correct. It is the physical layer of the quantum information program: not the algorithmic/complexity-theoretic superstructure (which is largely computer science), but the *physical machinery* — Hamiltonians, couplings, noise, error correction thresholds, channel capacities, and metrological limits — together with the information-theoretic formalism (states as vectors, channels as CPTP maps, resources as entanglement) that makes those questions precise.

The discipline exists because of a historically anomalous convergence: questions that began as metaphysical disputes about the completeness of quantum mechanics (EPR 1935; Bell 1964) turned out, forty years later, to be engineering specifications. Entanglement went from "spooky action" (Einstein's phrase) to a measurable resource with a rigorous quantitative theory — the same unitary structure that makes quantum mechanics hard to interpret makes it uniquely powerful for information processing, communication, and sensing.

Name encoding: **"quantum information"** denotes the mathematical program of information carried by quantum states; **"quantum information physics"** is this treatise's object — the physical systems, laws, devices, and phenomena implementing it.

## 2. Scope

**In scope:**
- **History** (Planck 1900 → Bohr 1913 → Heisenberg/Schrödinger 1925–26 → von Neumann 1932 → Shannon 1948 → EPR/Bell/CHSH/Aspect/Hensen → Wiesner/BB84/E91 → teleportation → Deutsch/Feynman → Shor/Grover → QEC → repeaters/networks → NISQ and the fault-tolerance era → 2025–26 hardware landscape). Full treatment in Part 2.
- **Qubits and quantum states:** two-level systems, Bloch sphere, superposition, mixed states, density matrices, entanglement (pure: Bell states, GHZ, W, graph states; mixed: concurrence, negativity, tangle, geometric measures, multipartite classes, entanglement of formation/distillation), qudit generalizations.
- **Quantum gates and circuits:** universal gate sets, single-/two-qubit gates (Pauli, Clifford, phase, rotation, controlled gates CNOT/Toffoli, SWAP), decomposition theorems, Solovay–Kitaev, Clifford+T, Hamiltonian implementation of gates, pulse-level control at survey level.
- **Quantum algorithms at the physical-resource level:** Deutsch–Jozsa, Bernstein–Vazirani, Simon, Shor (factoring/order-finding), Grover, HHL, quantum phase estimation, amplitude amplification, variational algorithms (VQE/QAOA/QNN), quantum walks, quantum simulation, QFT, hidden subgroup problem. Algorithmic correctness/complexity is CS; D24 owns the physical resource demands (gate count, depth, connectivity, coherence budget).
- **Quantum error correction:** bit-flip/phase-flip codes, Shor 9-qubit code, Steane 7-qubit, CSS formalism, stabilizer formalism, Knill–Laflamme conditions, threshold theorem, fault-tolerant architectures, surface/toric codes, color codes, quantum LDPC codes, magic state distillation, transversal gates, code capacity.
- **Quantum communication:** BB84, B92, E91, measurement-device-independent QKD, twin-field QKD, continuous-variable QKD, decoy-state methods, quantum repeaters, entanglement swapping, quantum teleportation (matter & photon), quantum dense coding, quantum signatures, quantum money, quantum network architectures.
- **Quantum metrology and sensing:** Heisenberg vs standard quantum limits, quantum Fisher information, Cramér–Rao bounds, spin squeezing, NOON states, quantum-enhanced interferometry, atomic clocks (boundary with D44), magnetometry/gravity sensing applications.
- **Hardware platforms at survey level:** superconducting qubits (transmon/circuit QED), trapped ions, neutral atoms (Rydberg arrays), photonics (KLM, cluster states, fusion-based), silicon spin qubits, topological qubits (Majorana programs — flagged Level D/contested).
- **Quantum machine learning at interface level:** variational quantum classifiers, quantum kernels, QNNs, quantum advantage claims for ML — treated as applications of quantum states to data tasks, with rigor caveats.
- **Quantum complexity theory at physics-facing level:** BQP, QMA/QMA-complete local Hamiltonians, quantum query complexity, quantum PCP conjecture — as constraints on what quantum physics can compute.
- **Quantum Shannon theory:** Holevo bound, quantum channel capacity (coherent info), entanglement-assisted capacity, private capacity, quantum relative entropy, quantum data processing, quantum hypothesis testing, quantum coding theorems — introductory-to-intermediate depth.

**Out of scope (deferred / boundary rulings):**
- QM theory itself (Hilbert space, spectra, dynamics, scattering) → **D20**; D24 supplies only the multi-party/information-theoretic extension.
- Interpretations of QM, measurement problem, decoherence-as-classicality, quantum Darwinism, deep Bell-theorem analysis → **D25**; D24 uses Bell inequalities as *device-independent certification tools*.
- Full open-quantum-systems theory (Lindblad derivations, decoherence models of classicality) → **D25/D26**; D24 treats noise channels operationally (Kraus form, channel parameters).
- Condensed-matter physics of qubit materials (superconductivity → D29, band structure → D27, mesoscopic transport → D30) — D24 treats qubit Hamiltonians and effective parameters, citing material physics.
- AMO experimental techniques (laser cooling internals, trap physics, optical clocks) → **D44**; cited where they are the qubit platform.
- Classical-quantum boundary / quantum-classical computation → **D42** (numerical simulation of quantum systems); quantum simulation *by quantum systems* is in D24.
- Algorithm design/complexity proofs, cryptographic protocol proofs, reversible computing theory → computer science; cited as inputs, not re-derived.
- String-theory holographic QEC / tensor networks → **D47**; AdS/CFT as QEC → pointer only.
- Black hole information problem, holographic entropy → **D34/D46**.
- Accelerator physics → **D45**; dark-sector quantum sensing → **D48** owns the dark-matter physics, D24 owns the quantum-enhancement technique.

## 3. Branch/subdiscipline map

1. History of quantum information (1935–2026).
2. Quantum states and entanglement theory.
3. Quantum gates, circuits, and control.
4. Quantum algorithms (physical layer).
5. Quantum error correction and fault tolerance.
6. Quantum communication and networks.
7. Quantum metrology and sensing.
8. Quantum machine learning (interface).
9. Quantum complexity theory (physics-facing).
10. Quantum Shannon theory.
11. Hardware platforms (survey).
12. Open quantum systems and noise as QIP constraint.
13. Quantum simulation (digital & analog).
14. Experimental foundations and landmark experiments.
15. Current status and frontiers (fault tolerance, advantage debates, networks).

## 4. Historical development (verified chronology — full detail in Part 2)

**Precursors (1900–1934):** Planck's quantum hypothesis (1900/1901); Einstein light quanta (1905); Bohr correspondence principle; de Broglie matter waves (1924); Heisenberg matrix mechanics (1925) and uncertainty; Schrödinger wave mechanics (1926); Born statistical interpretation; Dirac transformation theory (1930).

**EPR and the completeness debate (1935–1969):** EPR 1935 (*Phys. Rev.* 47, 777) — definition of "elements of reality"; Schrödinger 1935 coins *entanglement* (*Verschränkung*); Bohr reply 1935; von Neumann impossibility proof 1932 (later shown flawed by Bell 1966); Bohm's spin-½ reformulation 1951; Bell's theorem 1964 (*Physics* 1, 195); CHSH inequality (Clauser, Horne, Shimony, Holt 1969, *PRL* 23, 880); Clauser–Horne 1974 variant; Aspect, Dalibard, Roger 1982 (*PRL* 49, 1804) — locality-loophole-closed Bell test; Greenberger–Horne–Zeilinger 1989; loophole-free tests Hensen et al. 2015 (*Nature* 526, 682), Giustina et al. 2015, Shalm et al. 2015; 2022 Nobel (Aspect, Clauser, Zeilinger).

**Quantum cryptography and communication (1970s–1990s):** Wiesner conjugate coding (~1970, pub. 1983); Bennett & Brassard **BB84** (1984, IEEE Bangalore); Ekert **E91** (1991, *PRL* 67, 661) — entanglement-based QKD; Bennett quantum teleportation proposal (1992); Bennett et al. teleportation protocol **B92-teleport** (1993, *PRL* 70, 1895); Bennett & Brassard dense coding (1992, *PRL* 69, 2881); Bouwmeester et al. first experimental teleportation (1997, *Nature* 390, 575); Pan et al. entanglement swapping (1998, *PRL* 80, 3891); Micius satellite QKD (2016–2022).

**Quantum algorithms and complexity (1982–1997):** Feynman 1982 "Simulating physics with computers" (*Int. J. Theor. Phys.* 21, 467); Deutsch universal quantum computer (1985, *Proc. R. Soc. A* 400, 97); Deutsch–Jozsa (1992); Shor factoring (1994, *FOCS*; *SIAM J. Comput.* 1997) — exponential speedup via period-finding + QFT; Grover search (1996/1997) — quadratic speedup; hidden subgroup problem unification (Simon 1994/97); amplitude amplification (Brassard–Høyer–Mosca–Tapp 2002); HHL (2009); variational algorithms (VQE Peruzzo 2014; QAOA Farhi–Goldstone–Gutmann 2014).

**Quantum error correction and fault tolerance (1995–2003):** Shor 9-qubit code (1995, *PRL* 74, 4091); Steane 7-qubit CSS code (1996); Calderbank–Shor–Steane formalism (1996); Knill–Laflamme conditions (1997); Kitaev toric code (1997/2003); surface codes (Dennis–Kitaev–Landahl–Preskill 2002; Kitaev 2003); Aharonov–Ben-Or threshold (1997); Knill–Laflamme–Zurek (1998); threshold theorem era; Bravyi–Kitaev quantum LDPC beginning (2002).

**Qubits and platforms (1990s–2010s):** Trapped ions — Monroe et al. 1995 first CNOT (*PRL* 75, 4714); Cirac–Zoller 1995 proposal; Mølmer–Sørensen gate 1999; ion Shor-15=3×5 (2015–16). Superconducting — Nakamura, Pashkin, Tsai 1999 (*Nature* 398, 786); circuit QED strong coupling (Wallraff et al. 2004); transmon (Koch et al. 2007); D-Wave annealer (2007+). Neutral atoms — Rydberg blockade (Jaksch et al. 2000; Urban et al. 2009; Gaëtan et al. 2009). Photonics — KLM (Knill, Laflamme, Milburn 2001); cluster states (Raussendorf–Briegel 2001). Spins — Kane 1998 donor proposal; Loss–DiVincenzo 1998; NV centers (Childress, Jelezko, Wrachtrup ~2006–08).

**Quantum communication networks (1998–present):** Briegel–Dür–Cirac–Zoller quantum repeaters (1998); Duan–Lukin–Cirac–Zoller DLCZ (2001); Kimble "quantum internet" (2008); MDI-QKD (Lo–Curty–Qi 2012; Xu et al. 2020); twin-field QKD (Lucamarini et al. 2018); continuous-variable QKD (GG02 Cerf–Levy–Leuchs 2001); long-distance QKD records and networks (China Miciu 2016–22; Japan, EU, US testbeds 2020s).

**Quantum metrology/sensing:** ion-clock metrology (Wineland group; 2022 Nobel Haroche & Wineland); spin squeezing theory (Wineland et al. 1992–94); LIGO squeezing (2011+); NOON-state interferometry; quantum radar/illumination debates (Lloyd 2008; Shapiro 2008–09; contested).

**Quantum Shannon theory:** Holevo bound (1973); Schumacher noiseless coding (1995); quantum capacity via coherent information (Lloyd 1996–98; Shor 2002; Devetak 2005); entanglement-assisted capacity (Bennett–Shor–Smolin–Thapliyal 1999); private capacity (Devetak 2005).

**Quantum supremacy/advantage and fault tolerance (2019–2026):** Google Sycamore (Arute et al. *Nature* 574, 2019) — RCS, supremacy claim and subsequent classical counter-simulation debates; IBM quantum volume (Cross et al. 2019); USTC Jiuzhang photonic (Zhong et al. *Science* 370, 2020); USTC Zuchongzhi (2021); Quantinuum trapped-ion RCS (2024); QuEra/Harvard neutral-atom (2024–25); IBM utility experiments (Kim et al. *Nature* 2020 — "quantum utility"); Preskill NISQ concept (2018); **Willow below-threshold surface code** (Google 2024); IBM roadmaps to fault-tolerant utility-scale QC; Quantinuum Helios (2025); Microsoft Majorana-1 topological qubit claim (2025 — **Level D/contested**); NIST PQC standards FIPS 203/204/205 (Aug 2024) making QKD/QIT urgent context.

## 5. Mathematical prerequisites

Linear algebra (Hilbert spaces, tensor products, density matrices, operators); probability and Shannon information theory; basic QM (D20: state vectors, observables, measurement, spin-½); basic quantum optics states (D15: Fock/coherent/squeezed); group theory at introductory level (Clifford/Pauli groups, SU(2), SU(4)); elementary coding theory; statistics (Fisher information, hypothesis testing); stochastic processes (noise); Fourier analysis (QFT, pulse control). From D03: operator theory, Lie groups, tensor formalism, stochastic processes, special functions.

## 6. Notation conventions (fixed for this treatise)

- Computational basis |0⟩, |1⟩; Bloch sphere |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩; |±⟩ = (|0⟩±|1⟩)/√2.
- Pauli matrices σ_x, σ_y, σ_z (also X, Y, Z); identity I.
- Density matrix ρ; purity Tr(ρ²); von Neumann entropy S(ρ) = −Tr(ρ log₂ρ).
- Entanglement measures: concurrence C, negativity N, logarithmic negativity E_N, entanglement entropy S(ρ_A), tangle τ.
- Quantum channels: Kraus operators {E_k}; CPTP maps; depolarizing channel parameter p.
- QEC: Pauli errors X, Y, Z; stabilizer group 𝒮; logical operators L̄; code parameters [[n,k,d]].
- Metrology: quantum Fisher info ℱ_Q; Cramér–Rao Δθ ≥ 1/√(νℱ_Q); SQL = 1/√N, HL = 1/N.
- Communication: BB84 bases {Z,X}; QBER; key rate (bits/s); fidelity F.
- Hardware: T₁ relaxation, T₂ dephasing, T₂* inhomogeneous, gate error ε, gate time t_g, coherence budget T₂/t_g.
- Units: SI; ℏ = 1.054571817×10⁻³⁴ J·s (exact, SI 2019); e, k_B, c exact post-2019 SI.

## 7. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D20 Quantum Mechanics | D20 ends at single-particle QM + basic scattering. D24 owns: composite systems as information carriers, entanglement as resource, measurement as engineered process, quantum channels. |
| D25 Foundations of Quantum Theory | D25 owns measurement problem, interpretations, Bell-theorem philosophy, decoherence-as-classicality, quantum Darwinism. D24 owns Bell inequalities as device-independent certification, decoherence as noise engineering. |
| D26 Condensed Matter | Many-body theory, magnetism, band structure, topological phases → D26; qubit effective Hamiltonians → D24. |
| D27 Solid State | Crystal/band/defect physics of qubit hosts → D27; qubit operation and coherence → D24. |
| D29 Superconductivity | BCS/condensate physics → D29; Josephson junction qubit Hamiltonian, transmon, circuit QED → D24. |
| D30 Nanophysics & Mesoscopic | Quantum dots formalism → D30; dot-as-qubit operation → D24. |
| D44 AMO Experimental | Laser cooling, traps, optical clocks → D44; AMO systems as qubit platforms and quantum sensors as metrology → D24. |
| D42 Computational Physics | Classical simulation of quantum systems → D42; quantum simulation by quantum systems → D24. |
| D47 String Theory | Holographic QEC/tensor-network gravity → D47; QEC codes as physics → D24. |
| D34/D46 | Black-hole information, holographic entropy → D34/D46; QEC-as-gravity pointer only. |
| D48 Dark Matter | Dark-sector detection physics → D48; quantum-enhanced sensing technique → D24, cross-referenced. |
| D45 Accelerator | No overlap. |
| Computer science | Algorithms, complexity classes, cryptographic proofs → cited inputs, not re-derived. |

## 8. Key figures and canonical contributions (verified)

- **Foundations:** Planck, Einstein, Bohr, Heisenberg, Schrödinger, Dirac, Born, von Neumann, Weyl.
- **EPR/Bell line:** Einstein–Podolsky–Rosen 1935; Schrödinger 1935; Bohm 1951; Bell 1964/66; Clauser–Horne–Shimony–Holt 1969; Aspect–Dalibard–Roger 1982; GHZ 1989; Aspect/Clauser/Zeilinger Nobel 2022.
- **QIP founders:** Wiesner ~1970/1983; Bennett & Brassard 1984 (BB84); Ekert 1991 (E91); Bennett 1992/93 (teleportation); Bennett–Brassard 1992 (dense coding); Bennett–Wiesner 1992 (quantum money); Bennett–Shor–Smolin–Thapliyal 1999; Peres 1996; Horodecki et al.
- **Algorithms:** Deutsch 1985/1992; Shor 1994/97; Grover 1996/97; Simon 1994/97; Brassard–Høyer–Mosca–Tapp 2002; Harrow–Hassidim–Lloyd 2009; Peruzzo 2014 (VQE).
- **QEC:** Shor 1995; Steane 1996; Calderbank–Shor 1996; Knill–Laflamme 1997; Kitaev 1997/2003; Dennis–Kitaev–Landahl–Preskill 2002; Aharonov–Ben-Or 1997; Knill–Laflamme–Zurek 1998; Fowler et al. 2012.
- **Repeaters/networks:** Briegel–Dür–Cirac–Zoller 1998; Duan–Lukin–Cirac–Zoller 2001; Pan et al. 1998; Kimble 2008; Wehner–Elkouss–Hanson 2018.
- **Hardware:** Monroe et al. 1995; Cirac–Zoller 1995; Nakamura–Pashkin–Tsai 1999; Wallraff et al. 2004; Koch et al. 2007 transmon; Kane 1998; Loss–DiVincenzo 1998; Jaksch et al. 2000; Raussendorf–Briegel 2001; KLM 2001; Wineland group; Rev. Mod. Phys. platform reviews.
- **Information theory:** Holevo 1973; Schumacher–Nielsen 1996; Lloyd–Shor–Devetak (capacity proofs 1996–2005); Devetak 2005; Renner–Wolf 2006.

## 9. Landmark experiments/evidence (verified)

- Aspect et al. 1982 CHSH violation (2.7σ→later stronger); Weihs et al. 1998 under relativistic separation; Hensen/Giustina/Shalm 2015 loophole-free Bell tests; BIG Bell Test 2018.
- Bennett et al. 1993 teleportation proposal → Bouwmeester et al. 1997 photon teleportation; Boschi et al. 1998; Kimble-group matter teleportation (Ritter et al. 2012).
- BB84 first implementations (Bennett et al. 1992 free-space; Geneva group 1995/97 fiber); Ekert et al. 1992 entanglement-based QKD; Micius satellite QKD (Pan et al. 2017; Liao et al. 2017/2018); Beijing–Vienna Micius teleported photons (2020).
- Deutsch–Jozsa 1998 NMR; Shor factor-15=3×5 ion trap (Monroe/Blatt 2015/16); Grover two-qubit NMR (Jones et al. 1998); HHL small-scale photonic (Barz et al. 2016).
- Surface-code logical-qubit milestones: first logical qubits (Google 2023 surface code, Nature); Willow below-threshold (2024); Quantinuum/ion logical qubits; color-code demonstrations; smallest possible QEC codes.
- Quantum advantage: Google Sycamore (2019); Jiuzhang-1/2/3 (2020/21/25); Borealis (Madsen 2022); Zuchongzhi-3 (2024); IBM utility experiments.
- Entanglement measures validation: concurrence in photon pairs (Wootters 2000), negativity in ion chains (Roos 2004).

## 10. Research literature (primary anchors — see BIBLIOGRAPHY.md)

Tier-1 primary: Planck 1900; EPR 1935; Bell 1964; CHSH 1969; Clauser–Horne 1974; Aspect 1982; Hensen 2015; Wiesner 1983; BB84 1984; E91 1991; Bennett 1993; Shor 1994/97; Grover 1996/97; Deutsch 1985; Feynman 1982; Shor 1995; Steane 1996; CSS 1996; Kitaev 2003; Arute 2019; Zhong 2020; Madsen 2022; Holevo 1973; Schumacher–Nielsen 1996; Devetak 2005.

Tier-2 texts: Nielsen & Chuang 2000/2010; Preskill notes 1998 + 2018 NISQ; Watrous 2018; Wilde 2013; Benenti et al. 2005/08; Mermin 2007; Bernhardt 2019; Biamonte et al. 2017; Schuld & Petruccione 2018; Bengtsson & Życzkowski 2006/2017; Brandão & Horodecki 2013 (entanglement area laws); Gühne & Tóth 2009 (entanglement detection); Eisert et al. 2020 multipartite.

Tier-3 reviews: Ekert et al. Rev Mod Phys 2000; Amico et al. RMP 2008; Horodecki et al. RMP 2009; Plenio & Virmani 2007; Fowler/Bravyi/Terhal surface-code reviews; Bharti et al. RMP 2022 (NISQ algorithms); Biamonte et al. Nature 2017 (QML); Pirandola et al. 2019/2020 QKD review; Wehner et al. Science 2018 (quantum internet); Monroe et al. RMP 2021 (ions); Devoret & Schoelkopf Science 2013; Wineland RMP 2013; Saffman et al. RMP 2010; Reiserer & Rempe RMP 2015; Kimble Nature 2008.

Tier-4 historical: Pais; Kragh; Feynman *Surely You're Joking* (1985, contains simulating-physics origin); Shimony *Bell's Theorem*; Bell *Speakable and Unspeakable*; Aspect et al. review; Cambridge QIP history compilations.

## 11. Known pitfalls to avoid

- **Do not conflate QIP with CS:** algorithm proofs and complexity classes are cited, not derived; quantum advantage claims are physical-claim statements with their 2026 status flagged (Level C/D).
- **Bell inequalities:** used here as certification physics, not interpretational arguments → D25.
- **Supremacy vs utility vs advantage:** keep terminology exact; IBM's counterarguments to Sycamore and subsequent tensor-network improvements must be presented fairly.
- **QEC depth:** [[n,k,d]] parameters, threshold theorem assumptions (local stochastic noise model), and the difference between "below-threshold demonstration" and "useful fault-tolerant computer" must be precise — Level A theorems vs Level C 2024–26 claims.
- **QKD security:** device-independent vs trusted-device; measurement-device independence is a hardware assumption reduction, not full DI.
- **Entanglement measures:** pure vs mixed state measures differ fundamentally; monogamy constraints; no single measure for multipartite (Dür et al. 2000 classification is partial).
- **Platform claims:** Microsoft Majorana-1 (2025) is contested — flag Level D; NISQ-era algorithmic advantage claims require honest null-result treatment.
- **Metrology:** SQL vs HL definitions vary (spin vs photon counting); distinguish standard quantum limit for *unentangled* states from shot noise of coherent states.
- **Quantum Shannon theory:** capacity theorems are asymptotic; finite-size codes differ; keep Holevo bound as upper bound for classical capacity usage.
- **Superseded claims:** Jones (early quantum supremacy rhetoric), D-Wave annealer is not gate-model QC.
- **Dates:** Shor paper 1994 (FOCS) / 1997 (SIAM); Grover 1996 (STOC) / 1997 (PRL); teleportation proposal Bennett 1992 / protocol+experiment 1993/97 — be precise.

## 12. Completion criteria

All 15 parts developed; ≥85,000 words; audit file `audit/PHYS-D24_AUDIT.md` signed off before COMPLETE status. Research cutoff recorded at each stage; bibliography entries verified against real sources only; all current-technology claims tagged Level C/D with 2026 cutoff date.
