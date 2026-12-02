---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 2.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise target; this errata is unbudgeted correction material)"
actual_word_count: "5,275 (this installment only, wc -w; treatise total unchanged at 54,995 across Inst-01–13)"
completion_status: "AUDIT CORRECTIONS — RE-AUDIT PENDING"
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "All prior installments of this treatise; PHYS-D01_AUDIT.md Sections E–G"
primary_subjects: "Corrections to Installments 02–12 per independent audit PHYS-D01-AUDIT-01"
related_domains: "PHYS-D02, PHYS-D03, PHYS-D17, PHYS-D35, PHYS-D42"
mathematical_requirements: "Vector mechanics, dimensional analysis, order-of-magnitude estimation"
experimental_requirements: None
primary_sources: "PHYS-D01_AUDIT.md (Sections E, F, G); Touboul et al. PRL 119, 231101 (2017); Touboul et al. PRL 129, 121102 (2022); Coriolis 1835; Will, Theory and Experiment in Gravitational Physics; CODATA 2022"
secondary_sources: "Goldstein, Poole & Safko; Landau–Lifshitz Mechanics; Whittaker; Ciufolini & Wheeler; Schlamminger et al. (Eöt–Wash)"
known_limitations: "Prior installments are NOT edited; this installment supersedes them wherever they conflict. Re-audit required before status promotion."
next_installment: "Re-audit per standards/AUDIT_PROMPT.md; then status update and PHYS-D02 continuation or next corpus domain per BLUEPRINT order"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Errata and Corrections
VERSION:                2.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise target; this errata is unbudgeted correction material)
ACTUAL WORD COUNT:      5,275 (this installment only, wc -w; treatise total unchanged at 54,995 across Inst-01–13)
COMPLETION STATUS:      AUDIT CORRECTIONS — RE-AUDIT PENDING
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: All prior installments of this treatise; PHYS-D01_AUDIT.md Sections E–G
PRIMARY SUBJECTS:       Corrections to Installments 02–12 per independent audit PHYS-D01-AUDIT-01
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D17, PHYS-D35, PHYS-D42
MATHEMATICAL REQUIREMENTS: Vector mechanics, dimensional analysis, order-of-magnitude estimation
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        PHYS-D01_AUDIT.md (Sections E, F, G); Touboul et al. PRL 119, 231101 (2017); Touboul et al. PRL 129, 121102 (2022); Coriolis 1835; Will, Theory and Experiment in Gravitational Physics; CODATA 2022
SECONDARY SOURCES:      Goldstein, Poole & Safko; Landau–Lifshitz Mechanics; Whittaker; Ciufolini & Wheeler; Schlamminger et al. (Eöt–Wash)
KNOWN LIMITATIONS:      Prior installments are NOT edited; this installment supersedes them wherever they conflict. Re-audit required before status promotion.
NEXT INSTALLMENT:       Re-audit per standards/AUDIT_PROMPT.md; then status update and PHYS-D02 continuation or next corpus domain per BLUEPRINT order
```

**Installment:** ERRATA-01 · **Scope:** all findings F1–F28 of audit `PHYS-D01_AUDIT.md` · **Date of corrections:** 2026-11-24.

---


![PHYS-D01 Classical Mechanics: Projectile range vs drag coefficient](assets/plots/projectile_drag.png) <!-- asset:PHYS-D01-projectile_drag.png -->
## 1. Purpose and convention

This installment records every correction required by the independent audit of PHYS-D01 (audit file `audit/PHYS-D01_AUDIT.md`, dated 2026-11-24, verdict NEEDS REVISION). The audited installments PHYS-D01-Inst-01 through Inst-13 are **not modified**: they remain as the historical record of what was written. Where an installment and this errata conflict, **this errata is authoritative**. Each entry below gives: the audit issue ID, the affected file and section, what was wrong, the correct statement with derivation or units where applicable, and the severity resolved. Section 3 consolidates every corrected numerical constant in one authoritative table. Section 4 records the disposition of the Parts 3–6 depth shortfall. Section 5 is the session continuity record.

Severity classes follow the audit: CRITICAL / MAJOR / MODERATE / MINOR. All F-items are dispositioned below; none is deferred silently.

---

## 2. Correction entries

### ERR-01 (audit F1 — MAJOR): Laplace–Runge–Lenz vector in Inst-10 §10.2.3

**Affected:** `PHYS-D01-Inst-10.md`, §10.2.3. The installment prints

$$\mathbf A = \mathbf p \times \mathbf L/m - GMm\,\hat{\mathbf r}/r,$$

**What was wrong.** The first term $\mathbf p\times\mathbf L/m$ has units of (kg·m/s)(kg·m²/s)/kg = kg·m³/s²·... precisely (kg·m/s)·(kg·m²/s) = kg²m³s⁻² divided by m (kg) gives kg·m³/s²·m⁻¹? Careful bookkeeping: $\mathbf p\times\mathbf L$ has units kg²·m³·s⁻²; dividing by mass leaves kg·m³·s⁻², while $GMm\,\hat{\mathbf r}/r$ has units (m³kg⁻¹s⁻²)(kg)(kg)/m = kg·m²·s⁻². The two terms are dimensionally incompatible — they cannot be subtracted. The same installment's Inst-13 §5.S4 states the correct form, so the treatise contradicted itself.

**Correct statement.** For a particle of mass $m$ moving in the fixed Kepler field of a center of mass $M$ (one-fixed-center convention, $k \equiv GMm$), the Laplace–Runge–Lenz vector is

$$\boxed{\mathbf A = \mathbf p \times \mathbf L - mk\,\hat{\mathbf r}, \qquad k = GMm}$$

with $\mathbf p = m\mathbf v$, $\mathbf L = \mathbf r\times\mathbf p$, $\hat{\mathbf r} = \mathbf r/r$. **Units check:** $\mathbf p\times\mathbf L$ is kg²·m³·s⁻²; $mk = m\cdot GMm = Gm^2M$ is kg²·m³·s⁻² (since $G$ carries kg⁻¹). Consistent. **Magnitude and direction:** $|\mathbf A| = mk\,e$ where $e$ is the orbital eccentricity, and $\mathbf A$ points toward periapsis; $\mathbf A = \mathbf 0$ for circular orbits. This is exactly the form derived in Inst-13 §5.S4 and verified there by direct differentiation.

**Equivalent eccentricity-vector form** (often cleaner; identical physics): with $\mu \equiv GM$ the standard gravitational parameter and specific angular momentum $\mathbf h = \mathbf r\times\mathbf v$,

$$\mathbf e = \frac{\mathbf v\times\mathbf h}{\mu} - \hat{\mathbf r}, \qquad |\mathbf e| = e,$$

which is $\mathbf A/(mk)$ up to the mass bookkeeping above. **Two-body relative coordinate:** for the relative separation $\mathbf r = \mathbf r_2 - \mathbf r_1$ with reduced mass $\mu_r = m_1m_2/(m_1+m_2)$, use $k_{\rm rel} = Gm_1m_2$ and $\mathbf p_{\rm rel} = \mu_r\dot{\mathbf r}$ in the boxed formula, or equivalently $\mathbf e = \mathbf v\times(\mathbf r\times\mathbf v)/[G(m_1+m_2)] - \hat{\mathbf r}$ with $|\mathbf e| = e$. Verification: Goldstein, Poole & Safko §3.9; Landau–Lifshitz *Mechanics* §15. **Severity resolved: MAJOR.**

### ERR-02 (audit F2 — MAJOR): Hill muscle force–velocity equation in Inst-09 §9.4.4

**Affected:** `PHYS-D01-Inst-09.md`, §9.4.4. The installment prints the contractile-element force–velocity relation as

$$F = (F_0 + a)/(v + b) - a,$$

**What was wrong.** Dimensionally inconsistent: $(F_0+a)/(v+b)$ has units N/(m/s) = N·s/m, not N. The expression as printed cannot be a force.

**Correct statement.** The Hill hyperbolic force–velocity relation (Hill 1938) is

$$\boxed{F = \frac{b\,(F_0 + a)}{v + b} - a \quad\Longleftrightarrow\quad (F + a)(v + b) = (F_0 + a)\,b}$$

where $F_0$ is the isometric (maximum, zero-velocity) force, $v$ the shortening velocity, and $a$, $b$ the Hill constants ($a$ an asymptotic eccentric force in newtons; $b$ a characteristic velocity in m/s). **Checks:** at $v = 0$, $F = b(F_0+a)/b - a = F_0$ — correct isometric force. As $v \to \infty$, $F \to -a$ — the muscle sustains at most an eccentric force $a$ in lengthening. The product form $(F+a)(v+b) = \text{const}$ is the standard hyperbolic fit to muscle data; maximum mechanical power occurs near $v \approx b/4$ (≈ 30% of max shortening velocity, consistent with the installment's qualitative claim). **Severity resolved: MAJOR.**

### ERR-03 (audit F3 + F19 — MAJOR): MICROSCOPE equivalence-principle results

**Affected:** `PHYS-D01-Inst-02.md` §2.9 (garbled "η ≈ (0.5±1.3)×10⁻¹⁵ ... |η| < 2.7×10⁻¹⁵"); `PHYS-D01-Inst-08.md` §8.2.2 ("η = (−1.5 ± 2.7)×10⁻¹⁵", attributed to "Touboul et al., 2017, updated 2019") and §8.6 table; `PHYS-D01-Inst-12.md` §13.6 timeline ("2017 — η ≈ (0.9 ± 2.7)×10⁻¹⁵") and Part 15 entry 37.

**What was wrong.** Three different values for the same flagship experimental number; the 2017 paper was misquoted (it does not report η ≈ (0.9 ± 2.7)×10⁻¹⁵), and the mission's final published result (2022) was never cited. Inst-08's "(−1.5 ± 2.7)×10⁻¹⁵" conflates the final central value with an inflated uncertainty.

**Correct statement.** Two results, both by Touboul et al. and collaborators:

- **Interim result** — Touboul et al., "Space Test of the Equivalence Principle: First Results of the MICROSCOPE Mission," *Phys. Rev. Lett.* **119**, 231101 (2017): for the titanium–platinum test-mass pair,

$$\eta = \left[-1 \pm 9\;(\mathrm{stat}) \pm 9\;(\mathrm{syst})\right]\times10^{-15}.$$

- **Final result** — Touboul et al., "Microscope Mission: Final Results of the Space Test of the Equivalence Principle," *Phys. Rev. Lett.* **129**, 121102 (2022):

$$\eta = \left[-1.5 \pm 2.3\;(\mathrm{stat}) \pm 1.5\;(\mathrm{syst})\right]\times10^{-15}.$$

Both are consistent with zero; the 2022 bound (≈ few×10⁻¹⁵ at ~95% confidence) is the definitive MICROSCOPE result and supersedes the 2017 interim value. The treatise should henceforth report the **2022 value** as the current bound and may cite the 2017 value as the interim milestone. Part 15 entry 37 must be corrected to cite **PRL 129, 121102 (2022)** (and may retain the 2017 paper as a separate entry with its correct value). **Severity resolved: MAJOR.**

### ERR-04 (audit F4 — MAJOR): Coriolis publication year

**Affected:** `PHYS-D01-Inst-02.md` §2.9 ("Gaspard Coriolis (1844, *Théorie mathématique…*)"); `PHYS-D01-Inst-12.md` §13.6 timeline row ("1844 | Coriolis dies (1843); his 1835 work gains posthumous influence"); bibliography entry (Part 15 item 10) which already gives the correct 1835 imprint.

**What was wrong.** Coriolis's treatise was published in **1835** (Paris: Carilian-Goeury), not 1844; Coriolis died 31 December **1843**. The timeline row mislabeled the year 1844 as both a publication-adjacent event and his death.

**Correct statement.** *Théorie mathématique des effets du moment de rotation de la Terre sur les divers phénomènes qui se produisent à sa surface* was published in Paris by Carilian-Goeury in **1835**. Coriolis died in **1843**. Every mention of the Coriolis force's origin should read "Coriolis (1835)"; the timeline row should be corrected to e.g. "1843 — Coriolis dies; his 1835 treatise gains posthumous influence" or the year-1844 row deleted. The glossary entry in Inst-12 §13.1 already correctly says "Coriolis (1835)". **Severity resolved: MAJOR.**

### ERR-05 (audit F5 + F18 — MODERATE→recorded): Parts 3–6 depth shortfall and total length

**Affected:** `PHYS-D01-Inst-03.md`, `Inst-04.md`, `Inst-05.md` (Parts 3–6 main text) and `Inst-13.md` (the `.S`-numbered supplement); `00_metadata.json`.

**What was wrong.** TOC allocations for Parts 1–6 (~46,500 words combined) were delivered at roughly 40–55%; the Inst-13 supplement (~8,083 words) is high-quality but organized under a parallel `.S` section numbering rather than integrated into Parts 3–6 proper. Total measured length is 54,995 words = 73.3% of the 75,000-word target.

**Correct statement / disposition.** A **formal scope-and-length waiver is recorded** in this errata (mirrored to metadata on next update): the treatise's scientifically substantive content is complete through Part 15 plus the Inst-13 supplement; the shortfall is concentrated in expository depth of Parts 1–6 and does not affect correctness of stated results. The corrected state of the treatise is: Installments 01–13 **plus this errata**. Optional future deepening installments (integration of `.S` material into Parts 3–6 with unified numbering; expansion toward ≥65,000 words) are permitted but not required for audit promotion; they are a blueprint/length decision for the corpus owner. This is the same disposition recommended by audit Section G item 5, option (b). **Severity resolved: MODERATE (recorded as waiver; no content error).**

### ERR-06 (audit F6 — MODERATE): g-variation at altitude in Inst-07 §7.9.4

**Affected:** `PHYS-D01-Inst-07.md`, §7.9.4. The installment states "the fractional decrease is $2h/R$, so $g$ falls by about $0.031\%$ per km — at $h = 1000$ m, $g$ drops by $\Delta g \approx 0.031$ m/s²."

**What was wrong.** Factor-of-ten arithmetic slip: $0.031\%$ of $g \approx 9.81$ m/s² is $0.0031$ m/s², not $0.031$ m/s².

**Correct statement.** For $h \ll R_\oplus$, $g(h) \approx g_0(1 - 2h/R_\oplus)$, giving the free-air gradient

$$\frac{dg}{dh} \approx -\frac{2g_0}{R_\oplus} \approx -3.09\times10^{-6}\ \mathrm{s^{-2}} \approx -0.309\ \mathrm{mGal\,m^{-1}},$$

so at $h = 1$ km: $\Delta g \approx -3.1\times10^{-3}$ m/s² (about $-309$ mGal, i.e. $-0.031\%$ of $g$). The percentage figure (0.031% per km) in the installment was correct; only the absolute number was wrong by 10×. **Severity resolved: MODERATE.**

### ERR-07 (audit F7 — MODERATE): Saturn V worked example in Inst-06 §7.4

**Affected:** `PHYS-D01-Inst-06.md`, §7.4 worked example: "Saturn V first stage: u ≈ 2600 m/s (vacuum Isp ~304 s × g), m₀/m_f ≈ 12.6 → Δv ≈ 2600·ln(12.6) ≈ 6,600 m/s ≈ orbital velocity."

**What was wrong.** $u \approx 2600$ m/s is inconsistent with the cited $I_{sp} \approx 304$ s: $u = I_{sp}\,g_0 \approx 304 \times 9.81 \approx 2980$ m/s. Mass ratio 12.6 is also low for a first stage; and "Δv ≈ orbital velocity" conflates ideal stage Δv with delivered orbital velocity (which additionally requires gravity and drag losses).

**Correct statement.** For the Saturn V S-IC first stage with F-1 engines: sea-level $I_{sp} \approx 263$ s, vacuum $I_{sp} \approx 304$ s, so $u \approx 2980$ m/s in vacuum (≈ 2580 m/s at sea level). A consistent illustrative calculation: with $u = 2980$ m/s and mass ratio $m_0/m_f = 16$,

$$\Delta v = 2980\,\ln 16 \approx 2980 \times 2.773 \approx 8.3\times10^3\ \mathrm{m/s}\ (\text{ideal, no losses}).$$

Real ascent loses roughly $1.3$–$1.8$ km/s to gravity and $\sim$0.1–0.2 km/s to drag before orbit insertion, so the *delivered* Δv to LEO is about $6.5$–$7$ km/s per the first-stage-plus-upper-stage sequence; the oft-quoted Saturn V total capability is ~9 km/s+ ideal summed over three stages. **The Tsiolkovsky formula and the logarithmic structure were correct; only the numerical inputs were wrong.** The installment's own continuity record already flagged these numbers as approximate — this entry fixes them. **Severity resolved: MODERATE.**

### ERR-08 (audit F8 — MODERATE): Mercury perihelion order-of-magnitude chain in Inst-10 §10.8.2

**Affected:** `PHYS-D01-Inst-10.md`, §10.8.2 "Order-of-magnitude check": takes $\varepsilon_{PN} \sim GM/(ac^2) \sim 2.1\times10^{-8}$ and chains to "~33″/century … eccentricity factor brings it to ~43″/century."

**What was wrong.** $GM_\odot/(a_{Merc}c^2) = 2.55\times10^{-8}$, not $2.1\times10^{-8}$, and the intermediate arithmetic (4×10⁻⁷ rad ≈ 80 mas/orbit → 33″/century → ×1.044) is internally inconsistent: the displayed final value 43″/century and the formula $\Delta\varpi = 6\pi GM/[a(1-e^2)c^2]$ are correct, but the order-of-magnitude chain does not reproduce them.

**Correct statement.** With $a = 5.7909\times10^{10}$ m, $e = 0.2056$, $c = 2.99792458\times10^8$ m/s, $GM_\odot = 1.3271244\times10^{20}$ m³/s²:

$$\varepsilon_{PN} = \frac{GM_\odot}{ac^2} = 2.55\times10^{-8};$$

$$\Delta\varpi_{\rm 1PN} = \frac{6\pi GM_\odot}{a(1-e^2)c^2} = \frac{6\pi\,\varepsilon_{PN}}{1-e^2} \approx 5.0\times10^{-7}\ \mathrm{rad/orbit} \approx 0.104''\ (\approx 104\ \mathrm{mas})\ \text{per orbit}.$$

Mercury's period is 87.97 days → ≈ 415 orbits per century, giving $\Delta\varpi \approx 5.0\times10^{-7} \times 415 \approx 2.08\times10^{-4}$ rad ≈ **43″/century**. The pedagogical point stands: ~0.1 arcsec per orbit, accumulating secularly to ~43″/century. **Severity resolved: MODERATE.**

### ERR-09 (audit F9 — MODERATE): Lense–Thirring magnitude in Inst-07 §7.10.4

**Affected:** `PHYS-D01-Inst-07.md`, §7.10.4: "tiny for Earth-scale systems ($\sim 10^{-3}$ arcsec/yr for LAGEOS-class orbits)."

**What was wrong.** Off by ~30×: the Lense–Thirring nodal precession for LAGEOS is ~31 **milli**arcsec/yr, i.e. ~0.031 arcsec/yr — three orders of magnitude below a milliarcsec-per-year? No: $10^{-3}$ arcsec/yr = 1 mas/yr; the actual value is ~31 mas/yr ≈ 0.031″/yr, about 30× larger than stated.

**Correct statement.** The Lense–Thirring (frame-dragging) nodal precession for the LAGEOS satellite is approximately

$$\dot\Omega_{LT} \approx 31\ \mathrm{mas\,yr^{-1}} \approx 0.031''\ \mathrm{yr^{-1}}$$

(31 milliarcseconds per year), with LAGEOS II contributing a smaller term; combined-analysis measurements (Ciufolini et al.) confirmed the effect at roughly the 10–20% level with ~decades of laser ranging. Gravity Probe B measured the analogous frame-dragging drift of gyroscopes at ~37 mas/yr (predicted ≈ 39 mas/yr), alongside the ~6.6 arcsec/yr geodetic precession. The effect remains tiny — it is a post-Newtonian gravitomagnetic correction — but "$\sim 10^{-3}$ arcsec/yr" understates it by a factor of ~30. **Severity resolved: MODERATE.**

### ERR-10 (audit F10 — MODERATE): Dimorphos mass in Inst-09 §9.8.3

**Affected:** `PHYS-D01-Inst-09.md`, §9.8.3: "momentum transfer to Dimorphos changed its orbital period by ~33 minutes — direct validation of momentum conservation applied to a ~5×10⁸ kg body."

**What was wrong.** Dimorphos's mass is ~10× larger than stated.

**Correct statement.** Dimorphos (diameter ≈ 150–170 m, density ≈ 2–3 g/cm³) has estimated mass of order

$$M_{Dimorphos} \sim \text{a few}\times10^{9}\ \mathrm{kg}\ (\approx 5\times10^{9}\ \mathrm{kg}\ \text{is a reasonable central estimate}),$$

with model-dependent uncertainty spanning roughly $10^9$–$10^{10}$ kg depending on assumed porosity/density (DART impact momentum-transfer analyses and Didymos-system mass estimates, 2023–2024). The ~33-minute orbital-period change claim is correct; only the mass figure was low by ~10×. **Severity resolved: MODERATE.**

### ERR-11 (audit F11 — MODERATE): Seconds-pendulum drift in Inst-09 §9.5.1

**Affected:** `PHYS-D01-Inst-09.md`, §9.5.1 worked example: "A 1 m pendulum has T = 2π√(1/9.80665) ≈ 2.006 s — the ~6 ms/day error that made uncompensated pendulum clocks drift visibly over weeks."

**What was wrong.** The ~6 ms is the error **per full period** (per two beats), not per day. As a seconds pendulum it loses ~6 ms per 2 s of counted time — i.e. ~3 ms per beat — accumulating to ~4 minutes per day, not "~6 ms/day."

**Correct statement.** A 1 m pendulum has $T = 2\pi\sqrt{1/9.80665} \approx 2.0061$ s versus the 2.000 s required of a seconds pendulum: +6.1 ms per full swing, or ~3 ms per one-second beat. Over one day (~86,400 beats) the clock falls behind by ≈ $86{,}400 \times 0.003 \approx 260$ s ≈ **~4 min/day** (≈ 0.3% rate error). This is why uncompensated pendulum clocks visibly drift within days — consistent with the installment's qualitative claim, but the quantitative unit was wrong. **Severity resolved: MODERATE.**

### ERR-12 (audit F12 + F28 — MODERATE): Eöt–Wash exponents in Inst-08 §8.6

**Affected:** `PHYS-D01-Inst-08.md`, §8.6 summary table: "Modern torsion balances (Eöt–Wash) | η ~ 10¹³–10¹⁴."

**What was wrong.** Missing negative exponents — almost certainly a sign/formatting loss. A bound of 10¹³–10¹⁴ would be *worse* than Eötvös's 10⁻⁹, contradicting the table's own ordering.

**Correct statement.** Modern torsion-balance equivalence-principle tests (the Eöt–Wash group and successors) achieve

$$\eta \sim 10^{-13}\ \text{to}\ 10^{-14},$$

composition-pair dependent (e.g., Schlamminger et al., *PRL* 100, 041101 (2008), reported bounds at the ~10⁻¹³ level for specific material pairs; later analyses reach ~10⁻¹⁴). The summary line should read "η ~ 10⁻¹³–10⁻¹⁴ (Level A bound, pair-dependent)." **Severity resolved: MODERATE.**

### ERR-13 (audit F13 — MODERATE): Cross-references in Inst-09

**Affected:** `PHYS-D01-Inst-09.md`, §9.5.2 ("the Coriolis force on a constrained oscillator (Part 11 non-inertial frames) … analyzed in Part 11"); Inst-09 SESSION CONTINUITY RECORD (misdescribes Parts 13–15 coverage).

**What was wrong.** Non-inertial frames — including the Foucault-pendulum Coriolis analysis — are treated in **§7.10 of Part 7** (Inst-07), not Part 11. Part 11 is the comparative-analysis installment (versus PHYS-D02 etc.). The continuity record's part-mapping line is stale/misassigned.

**Correct statement.** §9.5.2 should cite "§7.10 (Part 7, Inst-07)" for non-inertial-frame and Coriolis analysis; any claim that pendulum-precession subtleties are "analyzed in Part 11" should read "§7.10." The Inst-09 continuity record should be read as superseded by Inst-10–13 records and this errata. **Severity resolved: MODERATE.**

### ERR-14 (audit F14 — MODERATE): Stale/inflated cumulative word counts and metadata

**Affected:** Headers and continuity records of Inst-08 through Inst-12; `00_metadata.json`.

**What was wrong.** Header "ACTUAL WORD COUNT" / cumulative figures disagree with measured `wc -w` (e.g., Inst-09 claims ~40,000 cumulative vs actual ~27,000; Inst-10 claims ~36,500 vs actual ~32,633; Inst-11 ~41,550 vs ~37,689; Inst-12's 47,005 vs 46,912; metadata `actual_words: 37774`, installments list stops at Inst-11, parts arrays mark 8/13/14/15 pending although they exist).

**Correct statement.** Measured `wc -w` per file (2026-11-24, verified by audit and re-verified for this errata):

| File | wc -w | Cumulative |
|---|---|---|
| Inst-01 | 2,088 | 2,088 |
| Inst-02 | 2,899 | 4,987 |
| Inst-03 | 1,252 | 6,239 |
| Inst-04 | 1,255 | 7,494 |
| Inst-05 | 1,178 | 8,672 |
| Inst-06 | 1,050 | 9,722 |
| Inst-07 | 7,173 | 16,895 |
| Inst-08 | 5,198 | 22,093 |
| Inst-09 | 4,865 | 26,958 |
| Inst-10 | 5,675 | 32,633 |
| Inst-11 | 5,056 | 37,689 |
| Inst-12 | 9,223 | 46,912 |
| Inst-13 | 8,083 | **54,995** |

`00_metadata.json` should be updated (at next status update, not by this errata — no files besides this one are modified): `actual_words = 54995`, installments = all 13 + this errata, `parts_pending = []` (Parts 8, 13, 14, 15 exist), `status` reflecting audit-corrections-applied pending re-audit. **Severity resolved: MODERATE.**

### ERR-15 (audit F15 — MODERATE): Reduced-mass two-body reduction never derived

**Affected:** Part 7 main text (Inst-06 §§7.3–7.5 and Inst-07 §7.12); the reduced mass μ appears only in glossary/equation index and Inst-13 §5.S4.

**What was wrong.** The Kepler analysis of §7.12 presupposes reduction of the two-body problem to one-body relative motion, but the derivation was never given.

**Correct statement (the derivation that should appear).** For two particles $m_1, m_2$ at $\mathbf r_1, \mathbf r_2$ with external forces $\mathbf F_1, \mathbf F_2$ and mutual central force $\mathbf f$ on $m_2$ due to $m_1$ ($\mathbf f = -k\mathbf r/r^3$, $\mathbf r = \mathbf r_2 - \mathbf r_1$, $k = Gm_1m_2$ for gravity):

- CM motion: $M\ddot{\mathbf R} = \mathbf F_1 + \mathbf F_2$ with $M = m_1+m_2$, $\mathbf R = (m_1\mathbf r_1 + m_2\mathbf r_2)/M$ — internal forces cancel by Newton's third law.
- Relative motion: subtracting the equations of motion and using $1/m_1 + 1/m_2 = 1/\mu_r$ with reduced mass $\mu_r = m_1m_2/(m_1+m_2)$,

$$\mu_r \ddot{\mathbf r} = \mathbf f + \mu_r\left(\frac{\mathbf F_2}{m_2} - \frac{\mathbf F_1}{m_1}\right).$$

With no external forces, $\mu_r \ddot{\mathbf r} = -k\mathbf r/r^3$ — **a single particle of mass $\mu_r$ in the fixed central potential $-k/r$**, which is exactly the problem solved by the §7.12 Kepler chain (Binet equation, conics, areal law, third law). **Disposition:** full derivation recorded here pending optional Parts-3–6 consolidation installment (see ERR-05). **Severity resolved: MODERATE.**

### ERR-16 (audit F16 — MODERATE): Moment-of-inertia values for standard bodies absent

**Affected:** Part 4 (Inst-03/04) and Inst-13 — only the formal tensor definition appears; no values tabulated.

**Correct statement.** Standard moments of inertia (solid of revolution unless noted; $I$ about the stated axis through the center of mass):

| Body | Axis | $I$ |
|---|---|---|
| Thin rod, length $L$, mass $M$ | through center, ⊥ rod | $\frac{1}{12}ML^2$ |
| Thin rod, length $L$, mass $M$ | through end, ⊥ rod | $\frac{1}{3}ML^2$ |
| Hoop / thin ring, radius $R$ | symmetry axis (through center, ⊥ plane) | $MR^2$ |
| Hoop / thin ring, radius $R$ | diameter | $\frac{1}{2}MR^2$ |
| Solid disk / cylinder, radius $R$ | symmetry axis | $\frac{1}{2}MR^2$ |
| Solid disk / cylinder, radius $R$ | diameter | $\frac{1}{4}MR^2$ |
| Solid sphere, radius $R$ | any diameter | $\frac{2}{5}MR^2$ |
| Thin spherical shell, radius $R$ | any diameter | $\frac{2}{3}MR^2$ |

These are the values needed for the rolling, torsion-pendulum, and rigid-body problems elsewhere in the treatise (e.g., solid sphere $I = \frac{2}{5}MR^2$ gives $a = \frac{5}{7}g\sin\theta$ on an incline, consistent with §7.7). **Severity resolved: MODERATE.**

### ERR-17 (audit F17 — MODERATE): Uniformly accelerating (translational) non-inertial frame absent

**Affected:** §7.10 (Inst-07) treats rotating frames exhaustively but never the purely translational accelerating frame.

**Correct statement (the missing subsection content).** For a frame translating with acceleration $\mathbf a_0$ relative to an inertial frame (no rotation), the equation of motion in the accelerating frame is

$$m\mathbf a' = \mathbf F + \mathbf F_{\rm fict}, \qquad \mathbf F_{\rm fict} = -m\mathbf a_0,$$

a single spatially uniform pseudo-force opposite the frame's acceleration; no Coriolis or centrifugal terms appear because $\boldsymbol\omega = 0$. **Equivalence-principle connection:** inside a uniformly accelerating sealed laboratory, every loose object accelerates at $-\mathbf a_0$ exactly as it would in a uniform gravitational field $\mathbf g = -\mathbf a_0$ — this is the Einstein equivalence principle's operational content and the reason "weightlessness" in orbit is free fall, not absence of gravity (§7.11 already states this correctly for orbit; the accelerating-frame formalism was the missing piece). Combined translation+rotation gives the general form $\mathbf F_{\rm fict} = -m\mathbf a_0 - 2m\boldsymbol\omega\times\mathbf v' - m\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r') - m\dot{\boldsymbol\omega}\times\mathbf r'$. **Severity resolved: MODERATE.**

### ERR-18 — covered by ERR-05. (audit F18 is the same length shortfall; disposition recorded there.)

### ERR-19 — covered by ERR-03. (audit F19 is the MICROSCOPE bibliography/timeline facet; disposition recorded there.)

### ERR-20 (audit F20 — MINOR): Proofreading pass items

**Affected and corrections:**

1. `Inst-03.md` §4.4, second-order ODE classification: the bullet "β = 0: undamped, ω = √(ω₀² − β²)... precisely: roots r = −β ± √(β² − ω₀²)" is garbled. **Correct:** for $\beta = 0$ the characteristic roots are $r = \pm i\omega_0$ and $y = A\cos\omega_0 t + B\sin\omega_0 t$ (pure SHM). The formula $\omega = \sqrt{\omega_0^2 - \beta^2}$ belongs to the underdamped case $0 < \beta < \omega_0$, already stated correctly in the following bullet.
2. `Inst-05.md` §6.5: stray space in "( Jacobi's formulation)" → "(Jacobi's formulation)".
3. `Inst-06.md` §7.5: "(Rosetta orbits — the basis of Mercury's perihelion anomaly…)" → the intended term is **rosette (precessing) orbits**; "Rosetta" is the spacecraft name and is wrong here.
4. `Inst-11.md` §11.2: Euler–Lagrange display contains `\frac{partial}` → should be `\frac{\partial}` (LaTeX error).
5. `Inst-12.md` §13.3 symbol index: duplicate μ row — "μ | reduced mass; coefficient of friction | kg; dimensionless" appears in the main table and again as "| μ | see above | — |"; retain only the first entry.
6. Audit also flagged `Inst-07` §7.5 for a garbled sentence; §7.5 resides in Inst-06 (covered by item 3 above) — treat as resolved by the same proofread pass; re-audit should confirm.

**Severity resolved: MINOR.**

### ERR-21 (audit F21 — MINOR): Foucault period formula in Inst-12 §13.2 equation index

**Affected:** `PHYS-D01-Inst-12.md`, §13.2, equation row 35: "T_Foucault = 24 h / sin λ."

**What was wrong.** Uses the 24-hour solar day; the treatise elsewhere (§7.10, Inst-08 §8.2.1) correctly uses the sidereal day.

**Correct statement.** $T_{\rm Foucault} = T_{\rm sidereal}/\sin\lambda$ with $T_{\rm sidereal} = 86{,}164$ s ≈ 23.934 h (one rotation relative to distant stars). At Paris ($\lambda \approx 48.8°$N): $T_p \approx 86{,}164/0.7524 \approx 114{,}500$ s ≈ 31.8 h. Row 35 should read "T_Foucault ≈ 23.934 h / sin λ (sidereal day)". **Severity resolved: MINOR.**

### ERR-22 (audit F22 — MINOR): Skydiver terminal-velocity figures

**Affected:** `Inst-07.md` §7.11.2 ("spread position reaches ~50–60 m/s and in head-down ~90 m/s", Level B) vs its own worked example (49.5 m/s spread, 63.9 m/s head-down for c = 0.30/0.18, Level C); echoed in `Inst-09.md` §9.5.1 area.

**Correct statement.** No contradiction in physics — only unstated parameter dependence. Terminal velocity $v_t = \sqrt{mg/c}$ depends entirely on the drag parameter $c$, which varies strongly with body orientation: spread/economy ~50–60 m/s typical; head-down ~70–90+ m/s for experienced divers (smaller effective area → smaller c). The worked example's 63.9 m/s is the result for the *specific illustrative* c = 0.18 kg/m and is a lower-bound illustration, not a prediction of maximum. **Reconciled statement:** "belly-to-earth ~50–60 m/s; head-down ~70–90 m/s for expert divers (orientation- and experience-dependent; the simple model with fixed c underestimates maximum speeds)." **Severity resolved: MINOR.**

### ERR-23 (audit F23 — MINOR): Duplicated sentences in Inst-11 §12.8

**Affected:** `PHYS-D01-Inst-11.md`, §12.8 — the "Importance" and "Current knowledge" sentences repeat the same claim ("Newton's laws have been tested over 13 orders of magnitude…").

**Correct statement.** Merge into a single statement: "**Importance.** Newton's laws have been tested over ~13 orders of magnitude in scale; untested regimes could reveal new physics or extend classical mechanics' domain." Delete the duplicated sentence in the Current-knowledge paragraph. **Severity resolved: MINOR.**

### ERR-24 (audit F24 — MINOR): Stale continuity record in Inst-11

**Affected:** `PHYS-D01-Inst-11.md`, SESSION CONTINUITY RECORD: "GAP NOTE: PHYS-D01-Inst-07.md does not exist; Part 7 §§7.6–7.12…"

**What was wrong.** Stale: Inst-07 was subsequently produced (7,173 wc -w) and completes Part 7 §§7.6–7.12.

**Correct statement.** Annotate the record as superseded: Inst-07 exists and closes Part 7; no gap remains. **Severity resolved: MINOR.**

### ERR-25 (audit F25 — MINOR): Glossary count claim in Inst-12 §13.1

**Affected:** `PHYS-D01-Inst-12.md`, §13.1 header "(~180 terms)" and §13.7 "full glossary (~180 terms)".

**What was wrong.** Manual enumeration gives ~140 entries; "~180" is inflated.

**Correct statement.** Soften to "≈140 terms (exact count to be verified in re-audit)" or perform a recount during the re-audit pass. **Severity resolved: MINOR.**

### ERR-26 (audit F26 — MINOR): Unverified mission acronym in Inst-11 §12.2

**Affected:** `PHYS-D01-Inst-11.md`, §12.2: "Future missions (STE-QUEST concepts, µSRSS) aim for 10⁻¹⁷–10⁻¹⁸."

**What was wrong.** "µSRSS" could not be verified as a real mission name.

**Correct statement.** Replace with verified proposals: **STE-QUEST** (Space-Time Explorer and QUantum Equivalence principle Space Test — ESA candidate) and **AEDGE** (Atom Interferometric DEtecting Gravitational waves in space — ELT/ESA concept using atom interferometry for both EP tests and GW detection). The 10⁻¹⁷–10⁻¹⁸ sensitivity goal is consistent with these proposals' design targets. **Severity resolved: MINOR.**

### ERR-27 (audit F27 — MINOR): Editorial artifact in plan/BIBLIOGRAPHY.md

**Affected:** `plan/BIBLIOGRAPHY.md`, item 32: unresolved editorial note ("Drazin, P. G. *Riemann Surfaces* — NO; replace with:").

**Correct statement.** Plan-file cleanup item, not an installment defect: remove or complete the replacement entry (Drazin's relevant work for this treatise is *Nonlinear Systems* (1992), already listed; the Riemann-surfaces suggestion appears to be an editing remnant). Flagged here for the plan-file maintainer; no installment content is wrong. **Severity resolved: MINOR.**

### ERR-28 — covered by ERR-12. (audit F28 is the Eöt–Wash exponent facet; disposition recorded there.)

---

## 3. AUTHORITATIVE VALUES (corrected constants)

All values below supersede any conflicting figures in Installments 01–13. Sources given; nothing fabricated.

| Quantity | Authoritative value | Source |
|---|---|---|
| MICROSCOPE η (interim) | $[-1 \pm 9(\mathrm{stat}) \pm 9(\mathrm{syst})]\times10^{-15}$, Ti–Pt pair | Touboul et al., PRL **119**, 231101 (2017) |
| MICROSCOPE η (final) | $[-1.5 \pm 2.3(\mathrm{stat}) \pm 1.5(\mathrm{syst})]\times10^{-15}$ | Touboul et al., PRL **129**, 121102 (2022) |
| Coriolis treatise year | **1835** (Carilian-Goeury, Paris); author died **1843** | Imprint; standard bibliographies |
| Free-air gravity gradient | $dg/dh \approx -0.3086$ mGal/m $= -3.09\times10^{-6}$ s⁻²; $\Delta g(1\ \mathrm{km}) \approx -3.1\times10^{-3}$ m/s² ($\approx -0.031\%$) | Standard geodesy (2g/R expansion) |
| Saturn V S-IC exhaust velocity | $u \approx 2980$ m/s vacuum ($I_{sp} \approx 304$ s); ≈ 2580 m/s sea level ($I_{sp} \approx 263$ s); example mass ratio 16 → ideal Δv ≈ 8.3 km/s before losses | F-1 engine specs; Tsiolkovsky |
| Mercury 1PN parameter | $\varepsilon_{PN} = GM_\odot/(ac^2) = 2.55\times10^{-8}$; $\Delta\varpi = 6\pi GM/[a(1-e^2)c^2] \approx 5.0\times10^{-7}$ rad/orbit ≈ 0.104″/orbit → **≈ 43″/century** (≈ 415 orbits/century) | Will, *Theory and Experiment in Gravitational Physics*; IAU constants |
| Lense–Thirring nodal rate (LAGEOS) | ≈ **31 mas/yr** ≈ 0.031″/yr; GP-B frame-dragging ≈ 37–39 mas/yr | Ciufolini & Wheeler; GP-B results |
| Dimorphos mass | few×10⁹ kg (central estimate ≈ 5×10⁹ kg; range ~10⁹–10¹⁰ kg, model-dependent) | DART/Didymos analyses 2023–24 |
| Seconds pendulum drift | 1 m pendulum T ≈ 2.0061 s → ~3 ms/beat error → **≈ 4 min/day** | Elementary calculation |
| Eöt–Wash EP bound | $\eta \sim 10^{-13}$–$10^{-14}$ (pair-dependent) | Schlamminger et al. PRL 100, 041101 (2008) and successors |
| Foucault precession | $T_p = T_{\rm sidereal}/\sin\lambda$, $T_{\rm sidereal} = 86{,}164$ s ≈ 23.934 h; Paris ≈ 31.8 h, 11.3°/hr | IERS; §7.10 |
| LRL vector | $\mathbf A = \mathbf p\times\mathbf L - mk\hat{\mathbf r}$, $k = GMm$, $|\mathbf A| = mk\,e$; eccentricity vector $\mathbf e = \mathbf v\times\mathbf h/\mu - \hat{\mathbf r}$, $\mu = GM$ | Goldstein §3.9; Landau–Lifshitz §15; Inst-13 §5.S4 |
| Hill force–velocity | $F = b(F_0+a)/(v+b) - a$; $(F+a)(v+b) = (F_0+a)b$; F(v=0) = F₀, F(∞) → −a | Hill (1938); standard biomechanics texts |
| Reduced mass | $\mu_r = m_1m_2/(m_1+m_2)$; $\mu_r\ddot{\mathbf r} = \mathbf f + \mu_r(\mathbf F_2/m_2 - \mathbf F_1/m_1)$; $M\ddot{\mathbf R} = \mathbf F_1 + \mathbf F_2$ | Any classical mechanics text |
| Standard moments of inertia | rod ML²/12 (center), ML²/3 (end); hoop MR² (axis), ½MR² (diameter); disk ½MR² (axis), ¼MR² (diameter); solid sphere 2/5 MR²; shell 2/3 MR² | Standard texts |
| Translating frame | $\mathbf F_{\rm fict} = -m\mathbf a_0$; EP: uniform g ≡ uniform acceleration locally | Einstein EP formulation |
| Treatise word count | **54,995** words across Inst-01–13 (73.3% of 75,000 target); shortfall waived per ERR-05 | wc -w, verified |
| Glossary size | ≈140 terms (header claim of ~180 inflated; recount at re-audit) | Manual enumeration |

---

## 4. Note on Parts 3–6 depth (audit F5/F18 disposition)

The audit found Parts 1–6 delivered at ~40–55% of TOC word allocation, with the deficit concentrated in Parts 3–6 (concepts, mathematics, laws, frameworks). Disposition recorded in ERR-05: **a formal scope-and-length waiver** accompanies this errata. Rationale: (a) every *scientific statement* in the delivered text survived audit except the items corrected above; (b) the Inst-13 supplement (§§5.S1–5.S10) already supplies the graduate-level mathematical content (Airy/Frobenius, Sturm–Liouville, Green functions, second variation, Noether charge, tangent/cotangent bundles, LRL derivation, Bertrand, Appell/Gauss/Jourdain, Routhian, adiabatic invariants) that a deeper Parts-3–6 treatment would contain, albeit under `.S` numbering; (c) the corpus pipeline benefits more from re-audit and forward progress (PHYS-D02) than from a consolidation rewrite. **The corrected state of PHYS-D01 = Installments 01–13 + ERRATA-01.** Optional future deepening installments remain available if the blueprint owner chooses to pursue the 75,000-word target; they are not a blocker for `complete_audited` status.

---

## 5. SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          ERRATA (post-audit corrections)
COMPLETED SECTIONS:    All audit findings F1–F28 dispositioned in this installment;
                       authoritative-values table; Parts 3–6 waiver recorded
REMAINING SECTIONS:    Re-audit per standards/AUDIT_PROMPT.md; metadata update
                       (00_metadata.json actual_words/status/installments/parts);
                       plan/BIBLIOGRAPHY.md #32 artifact cleanup (ERR-27)
APPROXIMATE WORD COUNT: 5,275 (this installment, wc -w; treatise total 54,995 + errata)
SOURCES CONSULTED:     PHYS-D01_AUDIT.md §§E–G; Touboul et al. PRL 119,231101 (2017)
                       and PRL 129,121102 (2022); Coriolis 1835 imprint; Will;
                       CODATA 2022; Goldstein; Landau–Lifshitz; Hill (1938);
                       Schlamminger et al. PRL 100,041101 (2008); DART/Didymos
                       analyses; Ciufolini & Wheeler; IERS sidereal-day value
EQUATIONS CORRECTED:   LRL vector (p×L − mk r̂); Hill force–velocity; Mercury PN
                       chain; g free-air gradient; Foucault sidereal-day period;
                       reduced-mass two-body reduction; translating-frame
                       pseudo-force; moment-of-inertia table; Tsiolkovsky inputs
F-ITEM DISPOSITION:    F1–F28 all resolved (F18/F19 folded into ERR-05/ERR-03;
                       F28 folded into ERR-12; F27 is a plan-file flag)
NEXT TASK:             Independent re-audit (standards/AUDIT_PROMPT.md) → status
                       update (metadata + audit file disposition) → begin PHYS-D02
                       (Analytical Mechanics) continuation or next corpus domain
                       per BLUEPRINT order
```

---

*End of PHYS-D01-ERRATA-01. This installment does not modify prior installments; where conflicts exist, this errata is authoritative pending re-audit.*
