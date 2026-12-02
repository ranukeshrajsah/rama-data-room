---
title: "PHYS-D24-ERRATA-01 — Quantum Information Physics"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
type: "Errata installment (per `standards/STANDARDS_ADDENDUM.md` S4 — dated corrections; no silent edits to audited installment prose)"
date: 2026-11-24
trigger: "`audit/PHYS-D24_AUDIT.md` ERRATA list items 1–7 (audit date 2026-11-24)"
status_of_underlying_work: "all 12 audited installments unchanged; this file records the corrections to be applied at next revision or re-audit."
---
# PHYS-D24-ERRATA-01 — Quantum Information Physics

**Type:** Errata installment (per `standards/STANDARDS_ADDENDUM.md` S4 — dated corrections; no silent edits to audited installment prose)
**Date:** 2026-11-24
**Trigger:** `audit/PHYS-D24_AUDIT.md` ERRATA list items 1–7 (audit date 2026-11-24)
**Status of underlying work:** all 12 audited installments unchanged; this file records the corrections to be applied at next revision or re-audit.

---


![PHYS-D24 Quantum Information Physics: Rabi oscillations P_e(t)=sin²(Ωt/2)](assets/plots/qubit_rabi.png) <!-- asset:PHYS-D24-qubit_rabi.png -->
## E-1 (MODERATE). Bibliography gap-fill: keys [D24-B160]–[D24-B171] added; four §15.3 flags waived

All twelve §15.3 residual flags enumerated in the audit's §D.3 have been
dispositioned. Twelve new keys were added to `plan/BIBLIOGRAPHY.md`
("Errata-pass gap additions", entries 160–171) after publisher-record
verification; verification details, including seven audit-proposed citation
corrections, are recorded in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`
(errata-round section).

**Key mapping (key → resolves flag → papers):**

- **[D24-B160]** quantum illumination primaries (theory): Lloyd, *Science*
  321 (2008) 1463, DOI 10.1126/science.1160627; Tan et al., *PRL* 101 (2008)
  253601.
- **[D24-B161]** quantum illumination primaries (microwave theory +
  experiment): Barzanjeh et al., *PRL* 114 (2015) 080503 and *Science
  Advances* 6 (2020) eabb0451.
- **[D24-B162]** SERF/OPM magnetometer primaries: Allred et al., *PRL* 89
  (2002) 130801; Kominis et al., *Nature* 422 (2003) 596–599.
- **[D24-B163]** Gidney-type Shor resource analyses: Gidney & Ekerå,
  *Quantum* 5 (2021) 433, DOI 10.22331/q-2021-04-15-433.
- **[D24-B164]** quantum signature protocol primaries: Clarke et al.,
  *Nat. Commun.* 3 (2012) 1174; Dunjko, Wallden & Andersson, *PRL* 112
  (2014) 040502.
- **[D24-B165]** private-capacity superadditivity: Smith & Yard, *Science*
  321 (2008) 1812–1815 (theoretical existence proof — not experimental).
- **[D24-B166]** quantum-PCP primary anchor: Aharonov, Arad, Landau &
  Vazirani, STOC 2009, 417–426, DOI 10.1145/1536414.1536472.
- **[D24-B167]** Fluxonium / 0-π primaries: Manucharyan et al., *Science*
  326 (2009) 113–116; Brooks, Kitaev & Preskill, *PR A* 87 (2013) 052306;
  Gyenis et al., *PRX Quantum* 2 (2021) 010339.
- **[D24-B168]** benchmark primary — quantum volume: Cross et al., *PR A*
  100 (2019) 032328, DOI 10.1103/PhysRevA.100.032328 (arXiv:1811.12926).
- **[D24-B169]** benchmark primaries — application-oriented + CLOPS: Proctor
  et al., *Nat. Phys.* 18 (2022) 75–79; Wack et al., arXiv:2110.14108
  (2021).
- **[D24-B170]** Ma et al. 2012 teleportation: Ma et al., *Nature* 489
  (2012) 269–273, DOI 10.1038/nature11472.
- **[D24-B171]** Sycamore counter-simulation + XEB critique: Pan, Chen &
  Zhang, *PRL* 129 (2022) 090502; Gao et al., *PRX Quantum* 5 (2024)
  010334.

**Flag dispositions at next revision of Inst-08/09/10/11/12 and §15.3:**

- Inst-08 §8.1 fiber-teleportation record → cite [D24-B170]; the generic
  "Level A as a class of results" framing remains accurate but the canonical
  primary is now keyed.
- Inst-09 §9.1.1 twin-field "pending keys" phrasing → resolved where
  specific records are cited; no new keys needed beyond B51/B53/B68/B71
  already present.
- Inst-09 §9.1.2 quantum signatures → [D24-B164]; Inst-09 §9.2.3 quantum
  illumination/radar → [D24-B160], [D24-B161]; claims remain Level D/E.
- Inst-09 §9.3 Shor threat / Inst-10 §10.1.1 Shor row / Inst-11 §12.x →
  [D24-B163] resolves "Gidney pending" flags; resource estimates remain
  Level C/D.
- Inst-10 §10.4.1 Fluxonium/0-π → [D24-B167] supplements [B46]/[B98].
- Inst-08 §8.6 CLOPS/quantum-volume/mirror-circuit "pre-standardization"
  statement → quantum volume [D24-B168], application benchmarks [D24-B169];
  mirror circuits remain unkeyed (no canonical primary identified).
- Inst-08 §8.4.2 counter-simulation → [D24-B58] plus [D24-B171] (2022 PRL +
  XEB critique).
- Inst-11 §12.7 superadditivity → [D24-B165] keys the canonical primary;
  Level D characterization for physically relevant channels retained.
- Inst-10/12 quantum-PCP → [D24-B166] anchors the Level-E conjecture to its
  strongest published partial result.
- Inst-09 §9.2.3 / Part 9 SERF-OPM context → [D24-B162].

**Waivers (no key added):** PsiQuantum roadmap (no peer-reviewed roadmap —
institutional Level C/D is the honest state); Microsoft Majorana-1 (B127 is
the correct institutional citation; Level-D contested tag retained);
IBM utility (B57 *is* the primary; contested "utility vs advantage"
interpretation is a finding, not a missing source); holographic
QEC/ER=EPR pointers (deliberate cross-domain pointers to D46/D47).

---

## E-2 (MODERATE). Bosonic quantum error correction — coverage supplement

Audit finding E-1: bosonic QEC codes (GKP, cat, binomial) are entirely
absent. Per S4 this is a dated supplement to Part 6 §6.3 and Part 10 §10.4.1
prose, not a silent edit. Proposed insertion (to be merged at next revision):

> **Bosonic quantum error correction (supplement, ERRATA-01, 2026-11-24).**
> A distinct QEC family encodes the logical qubit in a single bosonic mode —
> a microwave cavity, optical mode, or mechanical oscillator — rather than in
> an array of two-level systems. **GKP codes** (Gottesman–Kitaev–Preskill,
> 2001) encode quantum information in periodic combs of position/momentum
> eigenstates, converting small continuous displacement errors into correctable
> discrete errors; GKP states have been prepared and error-corrected in
> superconducting microwave cavities (Campagne-Ibarcq et al., *Nature* 2020;
> Ofek et al., *Nature* 2016 for the cat-code precursor). **Cat codes**
> encode a qubit in even/odd Schrödinger-cat superpositions of a cavity
> coherent state, exponentially suppressing bit-flip errors while leaving
> phase-flip errors dominant — the basis of the first hardware demonstration
> of autonomous QEC extending a logical qubit lifetime beyond its physical
> constituents (Ofek et al., *Nature* 536, 441–445, 2016). **Binomial codes**
> (Michael et al., *PRX* 6, 062306, 2016) use finite Fock-state superpositions
> to correct both loss and dephasing with small photon-number support, and
> **Kerr-cat qubits** (Guillaud & Mirrahimi, *PRX* 9, 041060, 2019) stabilize
> cat states autonomously via engineered two-photon dissipation. The common
> physical picture: bosonic modes offer hardware-efficient redundancy —
> one cavity mode replaces dozens of physical qubits — at the price of
> continuous-variable control, measurement back-action, and non-Gaussian
> gate synthesis (Level B for demonstrations; Level C for scaling). These
> codes complement rather than replace stabilizer/CSS/topological/LDPC codes
> (§6.3): they are the leading QEC architecture on bosonic hardware platforms
> (circuit QED, optomechanics) and motivate the "hardware-efficient" branch of
> the QEC resource-estimate literature. Dedicated bibliography keys for the
> foundational GKP/cat/binomial papers are deferred to the next
> bibliography revision; the names and venues above are flagged for keying
> rather than silently cited.

---

## E-3 (MODERATE). QPE notation correction — Inst-10 §10.1.2 / Worked Example 10.1

The audited passage conflates the phase-estimation register size with the
number of controlled-U applications under one symbol "t". Corrected
statement (applies to Inst-10 §10.1.2 and the summary line in §10.x/§13.x
equation index where it reads "QPE precision t ≈ 2π/ε"):

> Estimating a phase φ to precision ε requires **t ≈ log₂(2π/ε)
> phase-estimation (register) qubits** — for ε = 10⁻³, t ≈ 13 — plus one
> inverse QFT on those register qubits. The register drives controlled-U^{2^k}
> powers for k = 0…t−1; when each controlled-U^{2^k} is expanded into
> elementary controlled-U gates, the total count is ≈ 2π/ε ≈ 6,283
> elementary applications at ε = 10⁻³. These are two different quantities:
> ~13 qubits of register versus ~6,283 elementary controlled-U applications.

The order-of-magnitude physical-cost conclusion of Worked Example 10.1 is
unchanged (the composition argument stands); only the notation is corrected.

---

## E-4 (MINOR). Distillation/concentration sentence — Inst-03 §3.2.3

The audited sentence is garbled ("respectively" has nothing to distinguish).
Corrected text:

> **Entanglement distillation** and **concentration** are the asymptotic LOCC
> protocols governing these conversions: concentration transforms n copies of
> a weakly entangled *pure* state into ≈ nS maximally entangled pairs
> (fewer, purer outputs, at rate set by the entropy of entanglement S);
> distillation transforms n copies of a *mixed* partially entangled state
> into ≈ n·E_D maximally entangled pairs (again fewer, purer), while the
> reverse direction — diluting n Bell pairs into ≈ n/S copies of the weaker
> state — is entanglement dilution. The optimal rates are governed by
> entanglement measures [D24-B25], [D24-B30].

---

## E-5 (MINOR). Grover ceiling — Inst-10 §10.1.2 / Table 10.1 / Worked Example 10.1

For N = 2²⁰, ⌈(π/4)√N⌉ = ⌈804.25⌉ = **805**, not ≈804. At next revision,
either apply the ceiling (805) or write "≈804–805" consistently wherever the
≈804 figure appears (Table 10.1 note, Worked Example 10.1, equation-index
summary line). The order-of-magnitude comparison (vs ~524,288 classical
queries) is unaffected.

---

## E-6 (MINOR). Keyed citations for previously generic claims

- **Ma et al. 2012** → [D24-B170]: resolves the Inst-08 §8.1 "specific record
  experiments require dedicated bibliography keys" flag and the Inst-09
  §9.1.1 Ma et al. mention.
- **Pan/Gao 2022** → [D24-B171]: resolves the Inst-08 §8.4.2 generic
  counter-simulation class citation alongside [D24-B58].
- **PLOB approximation note (M-5):** state once, at first use (Inst-09 §9.1.3
  and/or Inst-11 §12.1 Worked Example 12.1), that the repeaterless bound is
  quoted in its small-η approximation r ≈ η/ln 2; the exact bound
  r ≤ −log₂(1−η) gives 0.01450 bits/use at η = 0.01 vs the quoted ≈0.0144.
  Both roundings are labeled "≈" and mutually consistent — this is a
  clarity note, not an error.

---

## E-7 (MINOR, optional). Deferred coverage items — disposition

Per audit ERRATA item 7, these may be deferred to a revision installment;
recorded here so the deferral is explicit rather than silent:

- **E-3 quantum shadow tomography / classical shadows / quantum learning
  theory** (Huang–Kueng–Preskill 2020) — one-paragraph addition suggested
  under §9.4 or §10.5; not yet keyed.
- **E-4 six-state QKD / SARG04 / round-robin** — summary-level only in
  Table 13.5; acceptable at treatise scope.
- **E-5 quantum chaos / scrambling (OTOC)** — pointer sentence suggested for
  §10.5/§12; arguably deferrable to D42/D46.
- **E-6 error mitigation** — one-sentence overhead note suggested for
  §7.8/§9.3; NISQ-era mitigation treated as acceptable scope.
- **Bosonic-QEC bibliography keys** — foundational GKP/cat/binomial papers
  named descriptively in supplement E-2 above; to be keyed as B172+ at next
  bibliography revision.

---

## Errata application summary

| Audit item | Severity | Disposition |
|---|---|---|
| E-1 bosonic QEC gap | MODERATE | Supplement paragraph drafted (E-2 above); pending merge |
| E-2 §15.3 flags | MODERATE | B160–B171 added + verified; 4 waivers documented (E-1) |
| M-1 QPE notation | MODERATE | Corrected statement drafted (E-3) |
| M-2 distillation sentence | MINOR | Corrected text drafted (E-4) |
| M-3 Grover ceiling | MINOR | Ceiling 805 / "≈804–805" noted (E-5) |
| M-4 keyed primaries | MINOR | B170, B171 keyed; generic flags resolvable (E-6) |
| M-5 PLOB approximation | MINOR | One-time clarity note drafted (E-6) |
| E-3–E-6 coverage minors | MINOR | Deferred with explicit disposition (E-7) |

**No audited installment prose was modified.** All corrections above are
dated errata per S4; merging them into installments requires a revision pass
that re-verifies the corrected passages.
