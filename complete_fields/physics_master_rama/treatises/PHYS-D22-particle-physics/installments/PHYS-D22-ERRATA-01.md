---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D22
department: "V — Quantum and Fundamental Physics"
domain_number: 22
domain_title: Particle Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (treatise target; this errata is unbudgeted correction material)"
actual_word_count: "3,471 (this installment only, wc -w; treatise prose total remains 71,476 words across Inst-01–11)"
completion_status: "AUDIT CORRECTIONS — RE-AUDIT PENDING"
academic_level: Graduate/research monograph
prerequisite_knowledge: "All prior installments of this treatise; audit/PHYS-D22_AUDIT.md Sections A–G"
primary_subjects: "Corrections to Installments 01–11 per independent audit PHYS-D22_AUDIT.md findings F-1–F-15"
related_domains: "PHYS-D16, PHYS-D21, PHYS-D23, PHYS-D31–D34, PHYS-D41, PHYS-D45, PHYS-D46–D48"
mathematical_requirements: "Unit conversion, PMNS parameter conventions, Higgs-potential expansion, neutrino mean free path, statistics bookkeeping"
experimental_requirements: "None new; values checked against PDG/NuFIT-era sources cited in plan/BIBLIOGRAPHY.md"
primary_sources: "audit/PHYS-D22_AUDIT.md (2026-11-24); plan/BIBLIOGRAPHY.md entries B37, B47, B59, B60"
secondary_sources: "PDG Review of Particle Physics 2024; NuFIT-6.0 (B59); Erler–Freitas electroweak review (B60)"
known_limitations: "Installment prose is NOT rewritten; this errata is authoritative wherever it conflicts with Inst-01–11. Re-audit of this errata is required before status promotion."
next_installment: "Re-audit per standards/AUDIT_PROMPT.md (errata scope only); optional Part-13 density errata for F-9/F-15 if commissioned"
---
# PHYSICS DOMAIN 22 — PARTICLE PHYSICS

```
DOCUMENT ID:            PHYS-D22
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          22
DOMAIN TITLE:           Particle Physics
DOCUMENT TYPE:          Errata and Corrections
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (treatise target; this errata is unbudgeted correction material)
ACTUAL WORD COUNT:      3,471 (this installment only, wc -w; treatise prose total remains 71,476 words across Inst-01–11)
COMPLETION STATUS:      AUDIT CORRECTIONS — RE-AUDIT PENDING
ACADEMIC LEVEL:         Graduate/research monograph
PREREQUISITE KNOWLEDGE: All prior installments of this treatise; audit/PHYS-D22_AUDIT.md Sections A–G
PRIMARY SUBJECTS:       Corrections to Installments 01–11 per independent audit PHYS-D22_AUDIT.md findings F-1–F-15
RELATED DOMAINS:        PHYS-D16, PHYS-D21, PHYS-D23, PHYS-D31–D34, PHYS-D41, PHYS-D45, PHYS-D46–D48
MATHEMATICAL REQUIREMENTS: Unit conversion, PMNS parameter conventions, Higgs-potential expansion, neutrino mean free path, statistics bookkeeping
EXPERIMENTAL REQUIREMENTS: None new; values checked against PDG/NuFIT-era sources cited in plan/BIBLIOGRAPHY.md
PRIMARY SOURCES:        audit/PHYS-D22_AUDIT.md (2026-11-24); plan/BIBLIOGRAPHY.md entries B37, B47, B59, B60
SECONDARY SOURCES:      PDG Review of Particle Physics 2024; NuFIT-6.0 (B59); Erler–Freitas electroweak review (B60)
KNOWN LIMITATIONS:      Installment prose is NOT rewritten; this errata is authoritative wherever it conflicts with Inst-01–11. Re-audit of this errata is required before status promotion.
NEXT INSTALLMENT:       Re-audit per standards/AUDIT_PROMPT.md (errata scope only); optional Part-13 density errata for F-9/F-15 if commissioned
```

**Errata ID:** PHYS-D22-ERRATA-01 · **Scope:** audit findings **F-1 through F-15** in `audit/PHYS-D22_AUDIT.md` (dated 2026-11-24) · **Date of corrections:** 2026-11-24.

---


![PHYS-D22 Particle Physics: Bateman decay chain A→B→C (t½=1, 3 units)](assets/plots/decay_chain.png) <!-- asset:PHYS-D22-decay_chain.png -->
## 1. Purpose and convention

This installment records every correction required by the independent audit of PHYS-D22. The audited installments `PHYS-D22-Inst-01.md` through `PHYS-D22-Inst-11.md` are **not modified in their scientific prose**: they remain as the historical record of what was written. Where an installment and this errata conflict, **this errata is authoritative** (STANDARDS_ADDENDUM S4: corrections are dated notes, never silent edits). Each entry below gives the audit finding, the affected file/section, the original claim, the corrected statement with derivation or verification where applicable, the evidence level/source class, and the severity resolved or disposition.

Severity classes follow the audit: MAJOR / MODERATE / MINOR. No CRITICAL issues were found. F-9 and F-15 are coverage/disposition errata rather than single-number corrections; they are recorded explicitly and are not silently waived.

---

## 2. Correction entries

### ERR-01 (audit F-1 — MAJOR): fb → GeV⁻² conversion and event-yield arithmetic in Inst-10 §13.2

**Affected:** `installments/PHYS-D22-Inst-10.md`, §13.2 worked example (~line 89) and SESSION CONTINUITY RECORD (~lines 239–242); also `00_metadata.json` equations entry for the same conversion.

**Original claim.** "$10\ \mathrm{fb}=10^{-8}\ \mathrm{mb}$, so $\sigma=10^{-8}/0.38938\ \mathrm{GeV}^{-2}=2.57\times10^{-8}\ \mathrm{GeV}^{-2}$. ... $N=\sigma\mathcal L$ gives $N=10^{-2}$ events per fb⁻¹."

**What was wrong.** The barn/femtobarn conversion is wrong by $10^3$: $1\ \mathrm{b}=10^3\ \mathrm{mb}$ and $1\ \mathrm{fb}=10^{-15}\ \mathrm{b}=10^{-12}\ \mathrm{mb}$, so $10\ \mathrm{fb}=10^{-11}\ \mathrm{mb}$, not $10^{-8}\ \mathrm{mb}$.

**Corrected statement.**

$$10\ \mathrm{fb}=10^{-11}\ \mathrm{mb},\qquad
\sigma=\frac{10^{-11}\ \mathrm{mb}}{0.38938\ \mathrm{mb\,GeV}^{-2}}
=2.568\times10^{-11}\ \mathrm{GeV}^{-2}.$$

For a cross section quoted as $\sigma=10\ \mathrm{fb}$ and $\mathcal L=1\ \mathrm{fb}^{-1}$,

$$N=\sigma\mathcal L=(10\ \mathrm{fb})(1\ \mathrm{fb}^{-1})=10\ \text{events},$$

not $10^{-2}$ events. Equivalently, $2.568\times10^{-11}\ \mathrm{GeV}^{-2}$ times the natural-unit luminosity conversion gives the same count; the direct $\mathrm{fb}\times\mathrm{fb}^{-1}$ bookkeeping is the cleanest check.

**Verification.** $1\ \mathrm{GeV}^{-2}=(\hbar c)^2=0.38938\ \mathrm{mb}$; $1\ \mathrm{mb}=10^3\ \mathrm{b}$; $1\ \mathrm{fb}=10^{-15}\ \mathrm{b}$. The corrected result is still a small cross section, but it is $10^3$ larger than the installment stated.

**Evidence.** Level A for unit conversion; source class: standard conversion constant already tabulated in Inst-10 §13.2 and B37/B47. **Severity resolved: MAJOR.**

---

### ERR-02 (audit F-2 — MAJOR): PMNS parameter snapshot inconsistency across installments

**Affected:** `PHYS-D22-Inst-03.md` §4.8.2 (~line 284); `PHYS-D22-Inst-04.md` §5.6.3 (~line 308); `PHYS-D22-Inst-05.md` §6.5.3 (~line 252); `PHYS-D22-Inst-06.md` §7.5.3 (~line 194); `PHYS-D22-Inst-10.md` §13.4 (~line 117); related continuity records in Inst-03/04/05/06/07/10.

**Original claims.**

- Inst-03 §4.8.2: $\theta_{12}\approx33.4^\circ$, $\theta_{23}\approx45^\circ$–$49^\circ$, $\theta_{13}\approx8.5^\circ$, $\delta_{CP}\approx-90^\circ$.
- Inst-04 §5.6.3: $\delta_{CP}\approx-90^\circ$ "NuFIT 2024-era central value."
- Inst-05 §6.5.3: $\theta_{12}\approx33^\circ$, $\theta_{23}\approx45^\circ$–$49^\circ$, $\theta_{13}\approx8.5^\circ$, $\delta_{CP}$ weakly constrained near $-90^\circ$.
- Inst-06 §7.5.3: NuFIT-6.0 values $\theta_{12}\approx33.7^\circ$, $\theta_{23}\approx42^\circ$ (NO), $\theta_{13}\approx8.56^\circ$, $\delta_{CP}\approx212^\circ$ NO / $274^\circ$ IO.
- Inst-10 §13.4: $\theta_{12}\approx33.7^\circ$, $\theta_{13}\approx8.56^\circ$ NO, $\delta_{CP}\approx212^\circ$ NO / $274^\circ$ IO, but $\sin^2\theta_{23}\approx0.55$ without an ordering label.

**What was wrong.** The early installments preserve pre-NuFIT-6.0 approximations, while the later installments adopt NuFIT-6.0 only partially. In particular, $\sin^2\theta_{23}\approx0.55$ is not a single ordering-independent NO value; in the NuFIT-6.0 IC24-with-SK-atm table it is the IO best-fit value, while NO has $\sin^2\theta_{23}\approx0.470$.

**Corrected canonical snapshot.** For this treatise, "NuFIT-6.0" means the **IC24 with SK atmospheric data** variant of B59 (the fullest public NuFIT-6.0 global fit). Do not mix it with the IC19-without-SK-atm variant. Central values:

| Ordering | $\theta_{12}$ | $\theta_{23}$ | $\sin^2\theta_{23}$ | $\theta_{13}$ | $\delta_{CP}$ | $\Delta m^2_{21}$ | $\Delta m^2_{3\ell}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Normal (NO) | $33.68^\circ$ | $43.3^\circ$ | $0.470$ | $8.56^\circ$ | $212^\circ$ | $7.49\times10^{-5}\ \mathrm{eV}^2$ | $+2.513\times10^{-3}\ \mathrm{eV}^2$ |
| Inverted (IO) | $33.68^\circ$ | $47.9^\circ$ | $0.550$ | $8.59^\circ$ | $274^\circ$ | $7.49\times10^{-5}\ \mathrm{eV}^2$ | $-2.484\times10^{-3}\ \mathrm{eV}^2$ |

The octant remains unresolved at the quoted precision; both orderings remain allowed, with NO preferred in the IC24-with-SK-atm fit ($\Delta\chi^2=6.1$ for IO relative to NO). The $\delta_{CP}\approx-90^\circ$ values in Inst-03/04/05 are **superseded** for the 2026-11-24 cutoff and should be read only as historical approximations. The Inst-10 $\sin^2\theta_{23}\approx0.55$ entry is correct only for IO; for NO use $0.470$. Inst-10’s $\Delta m^2_{21}\approx7.53\times10^{-5}\ \mathrm{eV}^2$ and $|\Delta m^2_{3\ell}|\approx2.45\times10^{-3}$ (NO) / $-2.53\times10^{-3}$ (IO) eV² are also stale NuFIT-5-era values; use the IC24-with-SK-atm splittings in the table above. If a different NuFIT variant is used, it must be labeled explicitly.

**Verification.** NuFIT-6.0 (B59), Table 1, "IC24 with SK atmospheric data": NO $\theta_{23}=43.3^{+1.0}_{-0.8\circ}$, $\sin^2\theta_{23}=0.470^{+0.017}_{-0.013}$, $\delta_{CP}=212^{+26}_{-41\circ}$; IO $\theta_{23}=47.9^{+0.7}_{-0.9\circ}$, $\sin^2\theta_{23}=0.550^{+0.012}_{-0.015}$, $\delta_{CP}=274^{+22}_{-25\circ}$.

**Evidence.** Level B current research; source class: NuFIT-6.0 global fit (B59). **Severity resolved: MAJOR.**

---

### ERR-03 (audit F-3 — MAJOR): H → bb̄ tree-level partial-width factor-of-two error in Inst-06 §7.4.4

**Affected:** `PHYS-D22-Inst-06.md` §7.4.4 (~lines 168–176), continuity record (~lines 270, 313–314, 343–345); cross-reference `PHYS-D22-Inst-04.md` §5.4.5 vertex table (~line 204) and `PHYS-D22-Inst-06.md` §7.4.2 (~line 156).

**Original claim.** "$\Gamma(H\to f\bar f)=N_c y_f^2 m_H/(8\pi)(1-4m_f^2/m_H^2)^{3/2}$, $y_f=\sqrt2\,m_f/v$" and "$y_f\approx0.0155$" giving "$\Gamma(H\to b\bar b)\approx3.6$ MeV (tree level)." The continuity record later says "tree-level ~4.3 MeV vs full SM ~2.4 MeV."

**What was wrong.** The vertex coupling is $-i m_f/v=-i y_f/\sqrt2$, not $-i y_f$. With $y_f=\sqrt2\,m_f/v$, the printed formula is a factor of two too large. The ~4.3 MeV continuity value corresponds to using the pole mass $m_b\approx4.18$ GeV with the same coefficient error, not to the running-mass tree estimate.

**Corrected statement.** The tree-level fermionic width is

$$\Gamma(H\to f\bar f)=\frac{N_c G_F\,m_H m_f^2}{4\sqrt2\,\pi}\left(1-\frac{4m_f^2}{m_H^2}\right)^{3/2}
=\frac{N_c m_H}{8\pi}\left(\frac{m_f}{v}\right)^2\left(1-\frac{4m_f^2}{m_H^2}\right)^{3/2}
=\frac{N_c y_f^2 m_H}{16\pi}\left(1-\frac{4m_f^2}{m_H^2}\right)^{3/2},$$

where $y_f=\sqrt2\,m_f/v$ and $v=(\sqrt2G_F)^{-1/2}\approx246$ GeV.

For $m_b(m_H)\approx2.7$ GeV, $N_c=3$, $m_H=125.1$ GeV, $v=246$ GeV:

$$\Gamma(H\to b\bar b)_{\rm tree}\approx1.79\times10^{-3}\ \mathrm{GeV}\approx1.8\ \mathrm{MeV}.$$

This is closer to the quoted full-SM partial width $\Gamma(H\to b\bar b)\approx\mathcal B(b\bar b)\Gamma_H\approx0.584\times4.07\ \mathrm{MeV}\approx2.4$ MeV than the erroneous 3.6 MeV estimate; residual differences are due to running-mass choice, QCD corrections (~10–20%), and electroweak corrections. Using the pole mass $m_b\approx4.18$ GeV in the same corrected formula gives ~4.3 MeV, which explains the inconsistent continuity-record value but is not the appropriate running-mass tree estimate.

**Convention note.** Inst-06 §7.4.2 says "$y_f=m_f/v$"; that is the *vertex* coupling convention, not the Yukawa coupling convention. If $y_f$ denotes the Yukawa coupling, $y_f=\sqrt2\,m_f/v$ and the vertex is $-iy_f/\sqrt2=-im_f/v$.

**Evidence.** Level A for the amplitude/width formula; Level B for the numerical running-mass estimate; source class: B37/B47. **Severity resolved: MAJOR.**

---

### ERR-04 (audit F-4 — MAJOR): W-mass worked example mixes electroweak schemes in Inst-04 §5.4.10

**Affected:** `PHYS-D22-Inst-04.md` §5.4.10 (~lines 239–241); carried flag (e) in Inst-05/06/07/08 continuity records; `PHYS-D22-Inst-08.md` §10.1 (~line 152); `PHYS-D22-Inst-10.md` §13.9 (~line 185).

**Original claim.** The worked example uses $\sin^2\theta_W=0.23122$ in the tree-level relation $M_W=M_Z\sqrt{1-\sin^2\theta_W}$, obtaining $M_W^{\rm tree}\approx79.95$ GeV.

**What was wrong.** $\sin^2\theta_W=0.23122$ is the $\overline{\rm MS}$ value at $M_Z$ (and $\sin^2\theta_W^{\rm eff,lept}\approx0.23153$ is yet another effective-leptonic quantity). The tree-level mass relation requires the **on-shell** weak mixing angle, defined by $\sin^2\theta_W^{\rm OS}=1-M_W^2/M_Z^2$; the PDG on-shell value is approximately $0.22336$.

**Corrected statement.** Either (a) label the calculation explicitly as a scheme-mismatched estimate and do not interpret it as the tree-level prediction, or (b) use the on-shell value:

$$\sin^2\theta_W^{\rm OS}\approx0.22336,\qquad
M_W^{\rm tree}=M_Z\sqrt{1-\sin^2\theta_W^{\rm OS}}
\approx91.1876\sqrt{0.77664}\approx80.36\ \mathrm{GeV}.$$

This is much closer to the measured $M_W=80.377\pm0.012$ GeV and to the SM fit value (~80.36 GeV); the residual difference from the direct measurement is the known W-mass tension, not a tree-level formula error. The MS-bar/effective values must not be inserted into the on-shell tree formula without radiative-correction factors such as $\Delta r$.

**Evidence.** Level B for scheme definitions and numerical values; source class: B60 (Erler–Freitas PDG electroweak review), B47. **Severity resolved: MAJOR.**

---

### ERR-05 (audit F-5 — MODERATE): neutrino mean free path in Inst-07 §8.9.1

**Affected:** `PHYS-D22-Inst-07.md` §8.9.1 (~line 304); related rate discussion §8.9.8 (~line 332).

**Original claim.** "A 1 GeV neutrino has a mean free path of order $10^9$ cm $\approx10^4$ km of water-equivalent."

**Corrected statement.** For water, the nucleon number density is $n\approx3.3\times10^{23}\ \mathrm{nucleons\,cm^{-3}}$ (about $3.3\times10^{22}$ water molecules cm⁻³ times ~10 nucleons per molecule). With $\sigma\approx0.7\times10^{-38}\ \mathrm{cm^2}$ per nucleon at ~1 GeV,

$$\lambda=\frac{1}{n\sigma}\approx\frac{1}{(3.3\times10^{23})(0.7\times10^{-38})}
\approx4.3\times10^{14}\ \mathrm{cm}\approx4.3\times10^9\ \mathrm{km}.$$

This is roughly $3\times10^5$ times the Earth’s diameter, not $10^4$ km. The original value is wrong by about five orders of magnitude. The qualitative conclusion — neutrinos interact rarely — is unchanged, but the quantitative scale is far larger.

**Energy dependence.** The charged-current cross section rises approximately linearly with neutrino energy at GeV scales, so $\lambda\propto E_\nu^{-1}$ in that regime; at MeV energies the cross section is much smaller and the mean free path correspondingly larger.

**Evidence.** Level B for the cross-section normalization and water density; source class: B36/B47. **Severity resolved: MODERATE.**

---

### ERR-06 (audit F-6 — MODERATE): Higgs trilinear self-coupling normalization in Inst-06 §7.4.3 / Inst-04 §5.4.5

**Affected:** `PHYS-D22-Inst-06.md` §7.4.3 (~line 162); `PHYS-D22-Inst-04.md` §5.4.5 vertex table (~line 206); `PHYS-D22-Inst-09.md` §12.9 (~line 159) as a related potential-convention location.

**Original claim.** "The Higgs potential ... contains the trilinear coupling $\lambda_{hhh}=3\lambda v$ and quartic $\lambda_{hhhh}=6\lambda$" and the vertex table gives "h h h, h h h h: $-i3\lambda v$, $-i6\lambda$."

**What was wrong.** Under the stated SM potential $V(\Phi)=-\mu^2\Phi^\dagger\Phi+\lambda(\Phi^\dagger\Phi)^2$ with $\langle\Phi^\dagger\Phi\rangle=v^2/2$, expansion around the vacuum gives a cubic term $\lambda v\,h^3$ and a quartic term $(\lambda/4)h^4$. Therefore the conventional trilinear coupling is $\lambda_{hhh}=6\lambda v=3m_H^2/v$, not $3\lambda v$.

**Corrected statement.**

$$V(h)\supset \lambda v\,h^3+\frac{\lambda}{4}h^4
\quad\Longrightarrow\quad
\lambda_{hhh}=6\lambda v=\frac{3m_H^2}{v}\approx190\ \mathrm{GeV},
\qquad
\lambda_{hhhh}=6\lambda.$$

The Feynman-rule vertex for the $h^3$ term is $-i\,6\lambda v\approx-i\,190$ GeV (equivalently $-i\,3m_H^2/v$), while the quartic vertex remains $-i\,6\lambda$. The original $3\lambda v\approx95$ GeV is a factor of two low. If a different convention defines the vertex coupling as the coefficient $g$ in $\mathcal L_{\rm int}\supset-g\,h^3$, then $g=\lambda v$ and the vertex is still $-i\,6g$; the convention must be stated explicitly.

**Verification.** With $v=246$ GeV and $m_H=125.1$ GeV, $\lambda=m_H^2/(2v^2)\approx0.1293$ and $6\lambda v\approx190.9$ GeV.

**Evidence.** Level A for the algebra; source class: B37/B63. **Severity resolved: MODERATE.**

---

### ERR-07 (audit F-7 — MODERATE): Higgs mass-squared sign error in Inst-04 §5.3.4

**Affected:** `PHYS-D22-Inst-04.md` §5.3.4 (~line 156); `PHYS-D22-Inst-05.md` §6.4.1 (~line 205) as a related potential statement; `PHYS-D22-Inst-09.md` §12.9 (~line 159) uses the opposite-sign convention $V=+\mu^2\phi^\dagger\phi+\lambda(\phi^\dagger\phi)^2$ and must be read consistently.

**Original claim.** "$m_h^2=2\lambda v^2=-2\mu^2$" under $V(\Phi)=-\mu^2\Phi^\dagger\Phi+\lambda(\Phi^\dagger\Phi)^2$ with $\mu^2>0$.

**Corrected statement.** With the stated convention $V=-\mu^2\Phi^\dagger\Phi+\lambda(\Phi^\dagger\Phi)^2$ and $\mu^2>0$, minimization gives $\mu^2=\lambda v^2$ and

$$m_h^2=2\lambda v^2=+2\mu^2.$$

The minus sign in the original equality is incorrect. If instead one adopts the convention $V=+\mu^2\Phi^\dagger\Phi+\lambda(\Phi^\dagger\Phi)^2$, spontaneous breaking requires $\mu^2<0$ and then $m_h^2=-2\mu^2$; the two conventions must not be mixed. Inst-09’s $+\mu^2$ form should be interpreted with $\mu^2<0$ or rewritten in the Inst-04 convention.

**Evidence.** Level A algebra; source class: B37/B40/B47. **Severity resolved: MODERATE.**

---

### ERR-08 (audit F-8 — MODERATE): proton-decay exposure unit bookkeeping in Inst-08 §10.7.1

**Affected:** `PHYS-D22-Inst-08.md` §10.7.1 (~line 188).

**Original claim.** The parenthetical unit chain reads "$10^{34}\ \mathrm{s}\cdot(1\ \mathrm{yr}/3.15\times10^7\ \mathrm{s})\approx3\times10^{26}\ \mathrm{yr}$ — see note."

**Corrected statement.** The exposure calculation is

$$N_p\,t\,\epsilon/\mu_{\rm limit}
\approx(7.5\times10^{33})(6.3\times10^8\ \mathrm{s})(0.5)/(2.3)
\approx1.0\times10^{42}\ \mathrm{s}.$$

Converting to years,

$$1.0\times10^{42}\ \mathrm{s}\times\frac{1\ \mathrm{yr}}{3.15\times10^7\ \mathrm{s}}
\approx3.2\times10^{34}\ \mathrm{yr}.$$

Thus the order-of-magnitude result $\tau\sim10^{34}$–$10^{35}$ yr stands, but the printed intermediate "$10^{34}$ s" and "$3\times10^{26}$ yr" are wrong; the correct intermediate is ~$10^{42}$ s and the converted value is ~$3\times10^{34}$ yr.

**Evidence.** Level A arithmetic; Level C for the order-of-magnitude experimental sensitivity; source class: B47/B48. **Severity resolved: MODERATE.**

---

### ERR-09 (audit F-9 — MODERATE): Part-13 archive depth is representative, not complete

**Affected:** `plan/TOC_AND_ALLOCATION.md` §§13.1–13.6; `PHYS-D22-Inst-10.md` §§13.1, 13.3, 13.6 and continuity notes.

**Original/coverage claim.** The TOC calls for a glossary of ~250 terms, particle data tables with masses/lifetimes/couplings/decay modes, and cross-section/branching-ratio tables for key processes. The delivered Part 13 provides a sampled glossary, representative hadron/gauge-boson tables without a full decay-mode column, and a six-row benchmark table.

**Corrected disposition.** Part 13 must be read as a **representative lookup archive**, not a complete PDG replacement. The explicit qualifiers already present in Inst-10 (“sampled,” “representative,” “context only”) are controlling. To satisfy the original TOC intent, a future density errata installment (e.g., `PHYS-D22-ERRATA-02.md` or `PHYS-D22-DENSITY-01.md`) should either (a) expand §13.1 to ~250 glossary entries, add decay-mode columns and a complete hadron table to §13.3, and expand §13.6 to the key-process table set, or (b) the TOC/status should be explicitly re-scoped to “representative archive.” Until then, the coverage gap remains MODERATE and must not be described as complete.

**Evidence.** Level A for the coverage discrepancy; source class: audit Section C and TOC_AND_ALLOCATION §§13.1–13.6. **Disposition: MODERATE coverage erratum — scheduled remediation or explicit re-scope required; not silently waived.**

---

### ERR-10 (audit F-10 — MODERATE): neutrino mass direct-bound inconsistency (KATRIN)

**Affected:** `PHYS-D22-Inst-02.md` §3.3 table (~line 177); `PHYS-D22-Inst-03.md` §4.8.2 (~line 284); `PHYS-D22-Inst-10.md` §13.3 (~line 109).

**Original claims.** Inst-03 gives $m_\beta<0.45$ eV (KATRIN 90% CL); Inst-10 gives $m_{\nu_e}<0.8$ eV as a generic direct bound; Inst-02’s table also lists $<0.8$ eV.

**Corrected statement.** The current direct kinematic bound from KATRIN is $m_\beta<0.45$ eV at 90% CL (the 2024 result; verify the latest KATRIN/PDG update at each audit). The $0.8$ eV value is an older/conservative bound and should not be presented as the current best limit. For consistency, all direct-bound entries should quote $m_\beta<0.45$ eV and identify it as the KATRIN effective electron-neutrino mass bound; if a generic PDG bound is retained, label it as superseded/conservative.

**Evidence.** Level A/B for the experimental bound; source class: B47 (PDG) and KATRIN result. **Severity resolved: MODERATE.**

---

### ERR-11 (audit F-11 — MINOR): pileup crossing-frequency inconsistency in Inst-07 §8.2.3

**Affected:** `PHYS-D22-Inst-07.md` §8.2.3 (~lines 99–103).

**Original claim.** The text states $n_b\approx2800$ bunches and $f_{\rm cross}\approx1/(25\ \mathrm{ns})\approx4\times10^7\ \mathrm{s^{-1}}$ per interaction region, but the worked formula uses $3\times10^7\ \mathrm{s^{-1}}$ to obtain $\mu\approx50$.

**Corrected statement.** The crossing frequency per interaction point is $f_{\rm cross}=n_b f_{\rm rev}$. For $n_b\approx2800$ and $f_{\rm rev}\approx1.12\times10^4\ \mathrm{s^{-1}}$, $f_{\rm cross}\approx3.1\times10^7\ \mathrm{s^{-1}}$, which is consistent with the formula and gives

$$\mu=\frac{\mathcal L_{\rm inst}\sigma_{\rm inel}}{f_{\rm cross}}
\approx\frac{(2\times10^{34})(7.8\times10^{-26})}{3.1\times10^7}\approx50.$$

The value $4\times10^7\ \mathrm{s^{-1}}$ corresponds to a full 25 ns train (~3564 bunches), not to $n_b=2800$; either use $f_{\rm cross}\approx3.1\times10^7$ with $n_b=2800$, or use $4\times10^7$ and obtain $\mu\approx39$. The canonical corrected statement is $f_{\rm cross}\approx3\times10^7$–$3.2\times10^7\ \mathrm{s^{-1}}$ per IP and $\mu\approx40$–$50$.

**Evidence.** Level B for LHC machine parameters; source class: B34/B48. **Severity resolved: MINOR.**

---

### ERR-12 (audit F-12 — MINOR): stale/contradictory numerical constants

**Affected:** `PHYS-D22-Inst-04.md` §5.3.4 (~line 158); `PHYS-D22-Inst-06.md` §7.3.2 (~line 130) and §7.4.1 (~line 146); `PHYS-D22-Inst-07.md` §8.8.2 (~line 286); `PHYS-D22-Inst-09.md` §12.8 (~line 155); `PHYS-D22-Inst-10.md` §13.3 (~lines 101–102) and §13.9 (~lines 185–190).

**Corrected values.**

- Higgs mass: use the PDG 2024 average $m_H=125.20\pm0.11$ GeV (scale factor $S=1.4$). The values $125.1$ GeV and $125.10\pm0.14$ GeV are stale. Consequently $\lambda=m_H^2/(2v^2)\approx0.129$ remains correct to quoted precision.
- Z width: use $\Gamma_Z=2.4955\pm0.0023$ GeV. Inst-06’s $2.4952\pm0.0023$ GeV is stale; Inst-10’s $2.4955$ GeV is correct but should carry the uncertainty.
- CDF W mass: the CDF II 2022 result is $M_W=80.4335\pm0.0094$ GeV. Inst-07’s $0.0094$ GeV is correct; Inst-09’s $0.0099$ GeV should be corrected to $0.0094$ GeV (or explicitly identify a different combination if that was intended).
- $\sin^2\theta_W^{\rm eff}\approx0.23153$ and $\rho\approx1.0004$ in Inst-06 §7.3.2 are fit-combination dependent and were already flagged; retain the flag and do not mix them with the on-shell/MS-bar values used elsewhere.

**Evidence.** Level B for PDG/NuFIT constants; source class: B47/B60. **Severity resolved: MINOR.**

---

### ERR-13 (audit F-13 — MINOR): record-keeping and continuity-record typos

**Affected:** `PHYS-D22-Inst-05.md` header (~line 14) and SESSION CONTINUITY RECORD (~lines 403–404); `PHYS-D22-Inst-07.md` continuity record (~line 379); cumulative word counts in Inst-07/08/09/10/11 continuity records.

**Corrected statements.**

- Inst-05 header: `ACTUAL WORD COUNT` should be **8,097** (`wc -w` verified), not "PENDING." Its continuity record should read `ACTUAL: 8,097 words this installment` and `cumulative 37,813 words`.
- Inst-07 continuity record: the Asimov formula typo "$\ln(1+s/\mu)$" should be "$\ln(1+s/b)$". Its word count should be **8,473** (not 8,472) and cumulative **53,628** (not 53,627).
- Canonical cumulative `wc -w` counts: Inst-01 6,985; Inst-02 8,559 (cum. 15,544); Inst-03 6,977 (22,521); Inst-04 7,195 (29,716); Inst-05 8,097 (37,813); Inst-06 7,342 (45,155); Inst-07 8,473 (53,628); Inst-08 8,114 (61,742); Inst-09 3,993 (65,735); Inst-10 3,228 (68,963); Inst-11 2,513 (**71,476 total**). The off-by-one originated in Inst-07’s continuity record and propagated through Inst-10; Inst-11’s “prior installments summed 68,963” is correct.

**Evidence.** Level A record-keeping; source: `wc -w` rerun 2026-11-24. **Severity resolved: MINOR.**

---

### ERR-14 (audit F-14 — MINOR): neutrino-history omissions and unqualified low-energy cross section in Inst-02 §2.11

**Affected:** `PHYS-D22-Inst-02.md` §2.11 (~lines 114–120).

**Original claim.** The neutrino history names Reines–Cowan, Homestake, Super-K, SNO, KamLAND, T2K/Daya Bay, but does not name K2K or OPERA; the early description quotes "cross-section ~10⁻⁴⁴ cm²" without an energy qualifier.

**Corrected statement.** Add the missing long-baseline experiments to the historical sequence: **K2K** (KEK → Super-Kamiokande, ~250 km, 1999–2004) provided the first long-baseline accelerator neutrino-oscillation result, and **OPERA** (CNGS beam, CERN → Gran Sasso, ~730 km, 2008–2015) observed $\nu_\mu\to\nu_\tau$ appearance. The $10^{-44}\ \mathrm{cm^2}$ figure should be qualified as a **MeV-scale** neutrino cross section; at GeV energies the charged-current cross section is ~$10^{-38}\ \mathrm{cm^2}$ per nucleon.

**Evidence.** Level A for historical experiment identification; Level B for the energy-dependent cross section; source class: B26/B36. **Severity resolved: MINOR.**

---

### ERR-15 (audit F-15 — MINOR): missing-topic coverage erratum

**Affected:** treatise-wide coverage, especially Part 2 history density, Part 6/7 QCD methodology, and Part 8/9 astroparticle interfaces.

**Original/coverage status.** The audit identified notable omissions: proton spin structure / the EMC spin crisis; fixed-order perturbative-QCD methodology at NLO/NNLO (subtraction, matching) and the event-generator landscape (Pythia/Herwig/SHERPA); diffractive and two-photon DIS; and heavy-ion physics beyond the brief ALICE mention.

**Corrected disposition.** These are **topical coverage errata**, not single-number corrections. They should be addressed by a commissioned density/coverage installment (e.g., `PHYS-D22-DENSITY-01.md`) or explicitly waived in the audit record. They must not be silently inserted into audited installments. If the treatise is to claim complete coverage of the TOC’s intended scope, the proton-spin and pQCD/event-generator topics are the highest-priority additions; diffractive DIS and heavy-ion physics are lower-priority supplements.

**Evidence.** Level A for the coverage audit finding; source class: audit Sections C/E. **Disposition: MINOR topical erratum — future density installment or explicit waiver required; not silently resolved.**

---

## 3. Authoritative consolidated corrections

| Quantity | Incorrect value in installments | Corrected value | Primary location(s) |
|---|---:|---:|---|
| $10\ \mathrm{fb}$ in mb | $10^{-8}$ | $10^{-11}$ | Inst-10 §13.2 |
| $\sigma=10\ \mathrm{fb}$ in GeV⁻² | $2.57\times10^{-8}$ | $2.568\times10^{-11}$ | Inst-10 §13.2 |
| Events for $\sigma=10\ \mathrm{fb}$, $\mathcal L=1\ \mathrm{fb}^{-1}$ | $10^{-2}$ | $10$ | Inst-10 §13.2 |
| PMNS NO snapshot | $\theta_{23}\approx45^\circ$–$49^\circ$, $\delta_{CP}\approx-90^\circ$ | $\theta_{23}=43.3^\circ$, $\sin^2\theta_{23}=0.470$, $\delta_{CP}=212^\circ$ | Inst-03/04/05 → Inst-06/10 |
| PMNS IO snapshot | not consistently stated | $\theta_{23}=47.9^\circ$, $\sin^2\theta_{23}=0.550$, $\delta_{CP}=274^\circ$ | Inst-06/10 |
| $\Gamma(H\to b\bar b)$ tree, running mass | $3.6$ MeV | $1.8$ MeV | Inst-06 §7.4.4 |
| Higgs trilinear vertex | $-i3\lambda v$ | $-i6\lambda v=-i3m_H^2/v\approx-i190$ GeV | Inst-04/06 |
| $m_h^2$ in terms of $\mu^2$ | $-2\mu^2$ | $+2\mu^2$ under $V=-\mu^2\Phi^\dagger\Phi+\lambda(\Phi^\dagger\Phi)^2$ | Inst-04 §5.3.4 |
| Neutrino mfp at 1 GeV in water | $10^9$ cm | $4.3\times10^{14}$ cm | Inst-07 §8.9.1 |
| KATRIN direct bound | $0.8$ eV generic | $0.45$ eV at 90% CL | Inst-02/03/10 |
| CDF $M_W$ uncertainty | $0.0099$ GeV in Inst-09 | $0.0094$ GeV | Inst-07/09 |
| Higgs mass | $125.1$ / $125.10\pm0.14$ GeV | $125.20\pm0.11$ GeV | Inst-04/06/10 |
| $Z$ width | $2.4952$ GeV in Inst-06 | $2.4955\pm0.0023$ GeV | Inst-06/10 |

---

## 4. Session continuity record

```
CURRENT INSTALLMENT:     PHYS-D22-ERRATA-01.md
CURRENT PART:            Errata (audit corrections for Parts 1–15)
CURRENT CHAPTER:         N/A — correction installment
COMPLETED SECTIONS:      Audit findings F-1–F-15 dispositioned in ERR-01–ERR-15
SECTIONS IN PROGRESS:    none
REMAINING SECTIONS:      Re-audit per standards/AUDIT_PROMPT.md; optional Part-13
                         density errata for F-9/F-15 if commissioned
APPROXIMATE WORD COUNT:  3,471 words (wc -w verified); unbudgeted correction material
SOURCES CONSULTED:       audit/PHYS-D22_AUDIT.md; plan/BIBLIOGRAPHY.md B37, B47,
                         B59, B60; PDG 2024; NuFIT-6.0 IC24-with-SK-atm table
EQUATIONS DOCUMENTED:    Corrected fb→GeV⁻² conversion; PMNS canonical snapshot;
                         H→ff tree width; Higgs trilinear/quartic couplings;
                         m_h²=2λv²=2μ²; neutrino mean free path; pileup μ
WORKED EXAMPLES:         (a) 10 fb → 2.568e-11 GeV⁻² and N=10/fb⁻¹;
                         (b) H→bb̄ running-mass tree width ≈1.8 MeV;
                         (c) neutrino mfp ≈4.3e14 cm;
                         (d) proton-decay exposure ≈3.2e34 yr
IMPORTANT CONCEPTS ESTABLISHED: dated errata convention; scheme-dependent
                         electroweak angles; NuFIT variant labeling; Higgs-potential
                         coupling conventions; coverage vs prose-completeness distinction
CROSS-REFERENCES CREATED: audit/PHYS-D22_AUDIT.md F-1–F-15; STANDARDS_ADDENDUM S4
UNRESOLVED RESEARCH QUESTIONS: none blocking; F-9/F-15 require density errata or
                         explicit scope waiver
KNOWN ERRORS REQUIRING REVIEW: none within this errata; re-audit must verify
                         ERR-01–ERR-15 dispositions
EXACT NEXT TASK:          Run independent re-audit of PHYS-D22-ERRATA-01.md per
                         standards/AUDIT_PROMPT.md; update 00_metadata.json status
                         only after re-audit verdict
```

---

*End of PHYS-D22-ERRATA-01.md — Errata 01 of 1. Authoritative over Inst-01–11 prose wherever they conflict.*
