---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-26.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 3.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~1,700 (this installment; cumulative updated in continuity record)"
completion_status: "SUPPLEMENTS IN PROGRESS — Installment 26"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–15 complete; Supplements A–D done"
primary_subjects: "Supplement E — scattering worked examples;"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series — SUPPLEMENT)
VERSION:                3.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~1,700 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      SUPPLEMENTS IN PROGRESS — Installment 26
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–15 complete; Supplements A–D done
PRIMARY SUBJECTS:       Supplement E — scattering worked examples;
                        Supplement F — modern precision experiments review
RELATED DOMAINS:        PHYS-D18, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25,
                        PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Phase shifts, cross sections, precision spectroscopy
EXPERIMENTAL REQUIREMENTS: None assumed; experiments reviewed here
PRIMARY SOURCES        Born 1926; Davisson–Germer 1927; Colella et al. 1975;
                        Lamb & Retherford 1947; Aspect 1982
SECONDARY SOURCES      Sakurai; Shankar; French–Taylor; Peres
KNOWN LIMITATIONS:      Supplements continue in Inst-27; audit pending
NEXT INSTALLMENT:       PHYS-D20-Inst-27.md
```

**Installment:** 26 · **Parts covered:** Supplement E (Part 7 supplement: scattering worked examples — Rutherford QM derivation, square barrier/well, hard sphere) and Supplement F (Part 8 supplement: modern precision QM experiments review) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** This installment covers two supplements. Supplement E gives detailed scattering calculations: the quantum-mechanical derivation of Rutherford scattering, the square barrier/well transmission and reflection coefficients, and the hard-sphere phase shifts. Supplement F reviews the modern precision experiments that test quantum mechanics: the electron g−2, the Lamb shift, Bell tests, and atom interferometry — the experiments that confirm QM to extraordinary precision and probe its foundations.

---

# SUPPLEMENT E — SCATTERING WORKED EXAMPLES

## E.1 Rutherford scattering: the quantum derivation

Rutherford's 1911 experiment scattered alpha particles from gold foil and found the \(1/\sin^4(\theta/2)\) angular distribution — evidence for the nuclear atom. The quantum-mechanical derivation uses the Born approximation (§7.10.3): for the Coulomb potential \(V(r)=-Ze^2/(4\pi\epsilon_0 r)\), the scattering amplitude is
\[
f_B(\theta)=-\frac{2m}{4\pi\hbar^2}\int e^{-i\mathbf q\cdot\mathbf r}V(\mathbf r)d^3r
=-\frac{2mZe^2}{4\pi\epsilon_0\hbar^2}\cdot\frac{4\pi}{q^2}
=-\frac{2mZe^2}{\epsilon_0\hbar^2q^2},
\]
where \(q=2k\sin(\theta/2)\) is the momentum transfer. The differential cross section is
\[
\frac{d\sigma}{d\Omega}=|f_B|^2=\left(\frac{2mZe^2}{4\pi\epsilon_0\hbar^2}\right)^2\frac{1}{16k^4\sin^4(\theta/2)}
=\left(\frac{Ze^2}{16\pi\epsilon_0E}\right)^2\frac{1}{\sin^4(\theta/2)},
\]
which is exactly the Rutherford formula — the quantum derivation reproduces the classical result because the Coulomb potential is long-range and the Born approximation happens to be exact for it (Level A [D20-B27]; Rutherford history → Part 2/8).

**Worked Example E.1 — Rutherford cross section at 90°.** For 5 MeV alpha particles on gold (\(Z=79\)): \(E=5\) MeV \(=8.0\times10^{-13}\) J, \(q=2k\sin(45°)=\sqrt{2}k\), \(k=\sqrt{2mE}/\hbar=\sqrt{2(6.64\times10^{-27})(8.0\times10^{-13})}/(1.055\times10^{-34})=\sqrt{1.06\times10^{-38}}/1.055\times10^{-34}=1.03\times10^{-19}/1.055\times10^{-34}=9.76\times10^{14}\) m⁻¹. The cross section at 90°:
\[
\frac{d\sigma}{d\Omega}=\left(\frac{79(1.602\times10^{-19})^2}{16\pi(8.854\times10^{-12})(8.0\times10^{-13})}\right)^2\frac{1}{\sin^4(45°)}
=\left(\frac{79\times2.566\times10^{-38}}{16\pi\times8.854\times10^{-12}\times8.0\times10^{-13}}\right)^2\times4
=\left(\frac{2.03\times10^{-36}}{3.55\times10^{-22}}\right)^2\times4
=(5.71\times10^{-15})^2\times4=1.30\times10^{-28}\text{ m}^2/\text{sr}.
\]
This is the quantum-mechanical prediction matching Rutherford's classical formula — the agreement confirms that the Born approximation is exact for the Coulomb potential (Level A [D20-B27]).

## E.2 Square barrier and well

For a square barrier \(V=V_0\) on \(0<x<a\), the transmission coefficient for \(E<V_0\) is
\[
T=\left[1+\frac{V_0^2\sinh^2(\kappa a)}{4E(V_0-E)}\right]^{-1},\qquad \kappa=\frac{\sqrt{2m(V_0-E)}}{\hbar},
\]
which reduces to \(T\sim e^{-2\kappa a}\) for thick barriers — the tunneling formula of §7.2.2. For \(E>V_0\), the transmission shows resonances when \(ka=n\pi\) (constructive interference in the barrier) — the Ramsauer–Townsend effect observed in electron scattering from noble gases (Level A [D20-B27]).

For a square well \(V=-V_0\) on \(|x|<a\), the bound-state energies satisfy transcendental equations; the number of bound states is finite and determined by \(V_0a^2\) (Level A [D20-B27]).

## E.3 Hard-sphere phase shifts

For a hard sphere of radius \(a\), the phase shifts are \(\delta_\ell=-ka\,j_\ell'(ka)/n_\ell'(ka)\) where \(j_\ell,n_\ell\) are spherical Bessel functions. In the low-energy limit \(ka\ll1\), only \(\ell=0\) contributes, giving \(\sigma=4\pi a^2\) — four times the geometric cross section (Worked Example 7.10). At high energies, many partial waves contribute and \(\sigma\to\pi a^2\) — the classical limit (Level A [D20-B27]).

---

# SUPPLEMENT F — MODERN PRECISION EXPERIMENTS (review of Part 8 §8.6.3)

## F.1 The electron g−2

The electron magnetic moment anomaly \(a_e=(g-2)/2\) is measured to 12 decimal places and agrees with QED predictions to similar precision — the most precise test of any physical theory. The measurement uses a single electron trapped in a Penning trap, with the spin precession frequency measured to parts per trillion. The agreement confirms QED (quantum electrodynamics) to extraordinary precision and constrains any physics beyond the Standard Model (Level A [D20-B13, B21]; QED → PHYS-D21).

## F.2 The Lamb shift

The Lamb shift (1947, Lamb & Retherford) is the small energy difference between the \(2S_{1/2}\) and \(2P_{1/2}\) states of hydrogen — degenerate in the Dirac theory but split by QED vacuum fluctuations. The measured shift \(\sim4.38\times10^{-6}\) eV confirmed the reality of the quantum vacuum and was the first experimental evidence for QED (Level A [D20-B13, B21]).

## F.3 Bell tests

Bell tests (Aspect 1982 and subsequent experiments) confirm that quantum mechanics' nonlocal correlations violate Bell inequalities — ruling out local hidden-variable theories. The experiments are now routine and the violations are large; the remaining interpretational questions (which interpretation is correct) are deferred to PHYS-D25 (Level A experimental [D20-B24]; interpretation → D25).

## F.4 Atom interferometry

Modern atom interferometers use laser-cooled atoms to measure gravitational acceleration, test the equivalence principle, and probe fundamental physics with unprecedented precision. The COW experiment (1975) was the first; modern versions achieve parts-per-billion precision and are proposed for gravitational-wave detection and inertial navigation (→ PHYS-D44) (Level A [D20-B26]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          Supplements IN PROGRESS
CURRENT CHAPTER:       Supplement E (scattering examples) + Supplement F
                       (modern experiments)
COMPLETED SECTIONS:    Supplement E §E.1–E.3 (Rutherford QM derivation:
                       f_B=−2mZe²/ε₀ħ²q², dσ/dΩ=(Ze²/16πε₀E)²/sin⁴(θ/2);
                       square barrier T=[1+V₀²sinh²(κa)/4E(V₀−E)]⁻¹,
                       resonances; hard-sphere δ_l phase shifts);
                       Supplement F §F.1–F.4 (electron g−2 12 decimals;
                       Lamb shift 4.38×10⁻⁶ eV; Bell tests Aspect 1982;
                       atom interferometry COW 1975 → modern parts-per-
                       billion)
IN PROGRESS SECTIONS:  Supplements G/H/I (Inst-27)
WORD COUNT:            This installment ~1,700; cumulative ~79,621
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: 2,992;
                       Inst-13: 1,904; Inst-14: 2,278; Inst-15: 1,952;
                       Inst-16: 1,621; Inst-17: 1,512; Inst-18: 1,700;
                       Inst-19: 1,511; Inst-20: ~2,100; Inst-21: ~1,800;
                       Inst-22: ~1,500; Inst-23: ~2,400; Inst-24: ~2,000;
                       Inst-25: ~1,800; Inst-26: ~1,700)
WORKED EXAMPLES:       Worked Example E.1: Rutherford 90° cross section
                       for 5 MeV α on Au — dσ/dΩ=1.30×10⁻²⁸ m²/sr
FIGURES:               none
IMPORTANT CONCEPTS ESTABLISHED: Rutherford from QM; barrier transmission
                       and resonances; hard-sphere phase shifts; precision
                       tests g−2/Lamb/Bell/interferometry
CROSS-REFERENCES CREATED: PHYS-D18, PHYS-D21 (QED), PHYS-D22, PHYS-D24
                       (Bell/entanglement), PHYS-D25 (interpretation),
                       PHYS-D44 (metrology), PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-27.md — final
                       supplements: G (Part 10 supplement: path-integral
                       derivation sketch → D21 bridge), H (Part 10
                       supplement: density matrix & open-systems formalism
                       intro → D24/D25), I (Part 12 supplement: frontier
                       problems detail + cross-domain handoff notes) —
                       completes ALL supplements; then set status
                       installments_complete_audit_pending and run audit.
```
