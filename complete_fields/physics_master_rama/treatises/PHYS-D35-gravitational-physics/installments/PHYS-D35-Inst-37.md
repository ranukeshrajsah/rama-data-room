---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-37.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series) — Supplement
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      843 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 37 of 40 (see continuity record)
ACADEMIC LEVEL:         Reference supplement — PN order dictionary
PREREQUISITE KNOWLEDGE: Parts 1–15 complete (Inst-01–36)
PRIMARY SUBJECTS:       PN order bookkeeping; waveform-order dictionary
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D48
MATHEMATICAL REQUIREMENTS: PN expansion conventions
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Blanchet review (B66); Damour review (B67);
                        Maggiore Vol. 1 (B56); Poisson & Will (B59)
SECONDARY SOURCES:      Will (B60); MTW (B58)
KNOWN LIMITATIONS:      Installments 38–40 pending; supplements incomplete
NEXT INSTALLMENT:       PHYS-D35-Inst-38.md (Supplement B per TOC: GW event
                        catalog table — per continuity record)
```

**Contents of this installment:** Supplement A — PN order bookkeeping & waveform-order dictionary.

**Installment:** 37 · **Parts covered:** Supplement A · **Evidence classification:** reference material.

---

# SUPPLEMENT A — PN ORDER BOOKKEEPING & WAVEFORM-ORDER DICTIONARY

This supplement provides a precise dictionary for the post-Newtonian expansion orders used throughout the treatise — the conventions, the conservative/dissipative split, and the mapping between PN order, waveform feature, and observable.

## A.1 PN order conventions

The PN expansion parameter is $\varepsilon = GM/c^2r \sim v^2/c^2$. The **PN order** is counted in powers of $\varepsilon$ relative to Newtonian ($\varepsilon^0$):

| PN label | $\varepsilon$ power | Sector | Content |
|----------|---------------------|--------|---------|
| Newtonian (0PN) | $\varepsilon^0$ | Conservative | Keplerian orbits; no radiation reaction |
| 1PN | $\varepsilon^1$ | Conservative | Periastron advance; first GR corrections |
| 1.5PN | $\varepsilon^{3/2}$ | Dissipative | Leading radiation reaction (Burke–Thorne) |
| 2PN | $\varepsilon^2$ | Conservative | Second conservative correction |
| 2.5PN | $\varepsilon^{5/2}$ | Dissipative | Tail-corrected radiation reaction |
| 3PN | $\varepsilon^3$ | Conservative | Nonlinear + tidal effects |
| 3.5PN | $\varepsilon^{7/2}$ | Dissipative | Complete nonspinning inspiral phasing |
| 4PN | $\varepsilon^4$ | Conservative | Known for nonspinning binaries |
| 4.5PN | $\varepsilon^{9/2}$ | Dissipative | Partial |
| 5PN | $\varepsilon^5$ | Conservative | Partial |

**Bookkeeping rules:** (i) conservative terms at integer PN orders; (ii) dissipative (radiation-reaction) terms at half-integer orders; (iii) the flux/waveform acquires corrections at different orders than the equations of motion (waveform leading term is already $O(G)$); (iv) spin effects enter at 1.5PN (spin-orbit), 2PN (spin-spin), and higher [Level B; B56, B66].

## A.2 Waveform-order dictionary

The mapping between PN order and waveform/observable features:

| PN order | Waveform feature | Observable effect |
|----------|------------------|-------------------|
| 0PN | Quadrupole waveform $h \propto \ddot Q$ | Leading strain amplitude |
| 1PN | Periastron advance in phase | Orbital precession |
| 1.5PN | Leading radiation reaction | Orbital decay onset |
| 2PN | Conservative corrections | Phase accuracy |
| 2.5PN | Tail in flux | Logarithmic phase terms |
| 3PN | Tidal effects (NS) | EOS sensitivity |
| 3.5PN | Complete nonspinning phasing | Template accuracy |
| 4PN+ | Higher conservative | Precision tests |

## A.3 Conservative vs dissipative sectors

The **conservative sector** (integer PN orders) describes the time-reversible dynamics — the binding energy, the orbital elements, the periastron advance. The **dissipative sector** (half-integer PN orders) describes the time-irreversible radiation reaction — the energy and angular momentum carried away by GWs. The two sectors are computed by different methods: conservative via Hamiltonian/Lagrangian mechanics; dissipative via flux-balance (energy/angular momentum lost to radiation) [Level B; B56, B66].

## A.4 Flux vs phasing orders

The **energy flux** (luminosity) is known through 3PN relative order (i.e., through $(v/c)^6$ corrections to the quadrupole luminosity, with hereditary tail terms at 1.5PN and 2.5PN). The **phasing** (GW phase) is known through 3.5PN for nonspinning binaries — higher than the flux because the phase accumulates the flux over many cycles [Level B; B66]. The amplitude is known through 2PN [Level B].

## A.5 Spin-orbit and spin-spin orders

Spin effects enter at: 1.5PN (spin-orbit coupling — interaction between spin and orbital angular momentum); 2PN (spin-spin coupling — interaction between the two spins); 3PN (spin-orbit squared, spin-induced quadrupole); and higher orders for precessing systems [Level B; B66]. The complete spinning phasing is known through 3.5PN for aligned spins and partially for precessing spins [Level B].

## SESSION CONTINUITY RECORD

**Completed in this installment:** Supplement A — PN order bookkeeping (conventions, conservative/dissipative split, flux vs phasing orders, spin orders, waveform-order dictionary). Reference material — no worked examples or new claims.

**Exact next scope:** Installment 38 = Supplement B per TOC (GW event catalog table — verified parameters).

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit.

**Cumulative word count (this installment):** 843 words per `wc -w` · **Cumulative treatise:** 100,593 words of 100,000 target (through Inst-36: 99,750 + this installment).

---
*End of PHYS-D35-Inst-37.md*
