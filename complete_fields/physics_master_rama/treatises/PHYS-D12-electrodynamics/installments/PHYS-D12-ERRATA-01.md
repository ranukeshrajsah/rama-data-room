---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D12
department: "III — Electromagnetism and Optics"
domain_number: 12
domain_title: Electrodynamics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise target; this errata is unbudgeted correction material)"
actual_word_count: "~4,900 (this installment only; treatise total unchanged at 71,779 across Inst-01–10)"
completion_status: "AUDIT CORRECTIONS — RE-AUDIT PENDING"
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "All prior installments of this treatise; audit/PHYS-D12_AUDIT.md Sections A–G"
primary_subjects: "Corrections to Installments 01–10 per independent audit PHYS-D12_AUDIT.md (findings F-1–F-17, issues A-1–A-23, C-1–C-5)"
related_domains: "PHYS-D11, PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D21, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45"
mathematical_requirements: "Vector calculus, relativistic kinematics, special functions (Airy, Bessel-K), dimensional analysis"
experimental_requirements: None
secondary_sources: "Rybicki & Lightman; Landau–Lifshitz, The Classical Theory of Fields; plan/BIBLIOGRAPHY.md entries B16, B39, B41"
known_limitations: "Prior installments are NOT edited; this installment supersedes them wherever they conflict. Re-audit of the errata required before status promotion."
next_installment: "Re-audit per standards/AUDIT_PROMPT.md (errata scope only); then status update and next corpus domain per BLUEPRINT order"
---
# PHYSICS DOMAIN 12 — ELECTRODYNAMICS

```
DOCUMENT ID:            PHYS-D12
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          12
DOMAIN TITLE:           Electrodynamics
DOCUMENT TYPE:          Errata and Corrections
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise target; this errata is unbudgeted correction material)
ACTUAL WORD COUNT:      ~4,900 (this installment only; treatise total unchanged at 71,779 across Inst-01–10)
COMPLETION STATUS:      AUDIT CORRECTIONS — RE-AUDIT PENDING
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: All prior installments of this treatise; audit/PHYS-D12_AUDIT.md Sections A–G
PRIMARY SUBJECTS:       Corrections to Installments 01–10 per independent audit PHYS-D12_AUDIT.md (findings F-1–F-17, issues A-1–A-23, C-1–C-5)
RELATED DOMAINS:        PHYS-D11, PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D21, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Vector calculus, relativistic kinematics, special functions (Airy, Bessel-K), dimensional analysis
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        PHYS-D12_AUDIT.md (2026-11-24); Jackson, Classical Electrodynamics 3rd ed. §14.1/§14.6; Griffiths, Introduction to Electrodynamics §11.2; Schwinger, Phys. Rev. 75, 1912 (1949); Hofmann, The Physics of Synchrotron Radiation; CODATA 2022
SECONDARY SOURCES:      Rybicki & Lightman; Landau–Lifshitz, The Classical Theory of Fields; plan/BIBLIOGRAPHY.md entries B16, B39, B41
KNOWN LIMITATIONS:      Prior installments are NOT edited; this installment supersedes them wherever they conflict. Re-audit of the errata required before status promotion.
NEXT INSTALLMENT:       Re-audit per standards/AUDIT_PROMPT.md (errata scope only); then status update and next corpus domain per BLUEPRINT order
```

**Installment:** ERRATA-01 · **Scope:** all findings F-1–F-17 of audit `audit/PHYS-D12_AUDIT.md` (dated 2026-11-24) · **Date of corrections:** 2026-11-24.

---


![PHYS-D12 Electrodynamics: Axial E-field of ±q dipole (arbitrary units)](assets/plots/dipole_field.png) <!-- asset:PHYS-D12-dipole_field.png -->
## 1. Purpose and convention

This installment records every correction required by the independent audit of PHYS-D12 (audit file `audit/PHYS-D12_AUDIT.md`, dated 2026-11-24, verdict NOT READY / `audited_with_flags`). The audited installments PHYS-D12-Inst-01 through Inst-10 are **not modified**: they remain as the historical record of what was written. Where an installment and this errata conflict, **this errata is authoritative** (standards S4: dated correction, never a silent edit). Each entry gives: the audit issue ID, the affected file and section, what was wrong, the correct statement with derivation or units where applicable, and the severity resolved. Section 3 consolidates every corrected numerical value in one authoritative table. Section 4 records dispositions for the B55–B60 citation flag, the coverage findings, and the deferred figures. Section 5 is the session continuity record.

Severity classes follow the audit: CRITICAL / MAJOR / MODERATE / MINOR. All F-items are dispositioned below; none is deferred silently.

The audit's meta-finding is worth restating for the record: **every error found is in arithmetic or algebraic transcription of a correct underlying formula, not in the physics content.** The corrections below were each recomputed independently before issue.

---

## 2. Correction entries

### ERR-01 (audit A-1 / F-1 — CRITICAL): Liénard power decomposition has ∥ and ⊥ swapped (Inst-04 §5.3.2)

**Affected:** `PHYS-D12-Inst-04.md`, §5.3.2, displayed equation and the two-bullet interpretation immediately following it (~lines 191–193). Eq. index entry E14 (Inst-09 §13.2) inherits the same defect — see ERR-12.

**What was wrong.** The installment prints

$$P = \frac{q^2\gamma^6}{6\pi\varepsilon_0 c^3}\left[a^2 - \frac{|\mathbf v\times\mathbf a|^2}{c^2}\right] = \frac{q^2\gamma^4}{6\pi\varepsilon_0 c^3}\left[a^2_\parallel + \gamma^2 a^2_\perp\right],$$

with prose claiming "parallel acceleration is unenhanced — the γ⁴ factor multiplies only the perpendicular part, so linear accelerators radiate far less per unit energy than circular ones." Both the bracket and the interpretation are wrong, and they contradict Inst-02 §2.3.3, which states the correct decomposition.

**Correct statement.** The Liénard power formula in SI (acceleration **a** in m/s², exact for a prescribed classical trajectory, radiation reaction neglected) is

$$\boxed{P = \frac{q^2\gamma^6}{6\pi\varepsilon_0 c^3}\left[a^2 - \frac{|\mathbf v\times\mathbf a|^2}{c^2}\right] = \frac{q^2\gamma^4}{6\pi\varepsilon_0 c^3}\left[a^2_\perp + \gamma^2 a^2_\parallel\right]}$$

where $a_\parallel, a_\perp$ are the components of **a** parallel and perpendicular to **v**.

**Derivation/verification.** $|\mathbf v\times\mathbf a|^2 = v^2 a^2 - (\mathbf v\cdot\mathbf a)^2 = v^2 a_\perp^2$, so the first bracket equals $a^2 - \beta^2 a_\perp^2 = a_\parallel^2 + a_\perp^2/\gamma^2$; multiplying by $\gamma^6$ gives $\gamma^6 a_\parallel^2 + \gamma^4 a_\perp^2 = \gamma^4(\gamma^2 a_\parallel^2 + a_\perp^2)$. Equivalently $a^2 + \gamma^2(\mathbf v\cdot\mathbf a)^2/c^2 = a_\perp^2 + \gamma^2 a_\parallel^2$ since $(\mathbf v\cdot\mathbf a)^2/c^2 = \beta^2 a_\parallel^2$ and $1+\gamma^2\beta^2 = \gamma^2$. **Units check:** $q^2/\varepsilon_0$ is J·m; $a^2/c^3$ is (m²/s⁴)/(m³/s³) = s/m; product = J/s = W ✓.

**Corrected interpretation.** (i) *Perpendicular acceleration* (circular/synchrotron motion) is enhanced by γ⁴ relative to the Larmor value — this is why synchrotron radiation dominates storage rings. (ii) *Parallel acceleration* (linear acceleration) is enhanced by γ⁶ — an *additional* γ² beyond the perpendicular case. For fixed acceleration magnitude, **linear acceleration radiates more, not less**; the oft-quoted "linacs radiate less" statement refers to the fact that linac beams are typically longer/lower-charge-density and that energy loss per unit *energy gain* scales differently, not to the per-charge Liénard formula. The downstream synchrotron results (P ∝ γ⁴/ρ², §5.3.3) are unaffected because perpendicular motion was used correctly there. **Verification:** Jackson 3rd ed. §14.1; Griffiths §11.2; consistent with the correct statement already printed in Inst-02 §2.3.3. **Severity resolved: CRITICAL.**

### ERR-02 (audit A-2 / F-2 — MAJOR): Liénard power denominator `c` should be `c³` (Inst-02 §2.3.3; Inst-05 Table 5.9-B)

**Affected:** `PHYS-D12-Inst-02.md` §2.3.3, first displayed form (~line 77): `P = (q²/6π ε₀ c)·γ⁶[a² − |v×a|²/c²]` hedged "[SI, with appropriate normalization]". `PHYS-D12-Inst-05.md` Table 5.9-B (~line 61) repeats both forms with `6πε₀c` denominators. (The companion second forms in Inst-02 line ~79 and the Inst-04 first form correctly use `c³`.)

**What was wrong.** With acceleration **a** in m/s², the denominator must be $c^3$: $q^2/\varepsilon_0$ has units J·m and $a^2/c$ would leave an extra factor of $c^2$ — the printed expression is off by $c^2 \approx 9\times10^{16}$ and is not watts. The "with appropriate normalization" hedge does not repair a dimensionally wrong displayed law.

**Correct statement.** Both displays should read

$$P = \frac{q^2\gamma^6}{6\pi\varepsilon_0 c^3}\left[a^2 - \frac{|\mathbf v\times\mathbf a|^2}{c^2}\right] = \frac{q^2\gamma^4}{6\pi\varepsilon_0 c^3}\left[a^2_\perp + \gamma^2 a^2_\parallel\right],$$

(SI; see ERR-01 for the derivation). The Inst-05 Table 5.9-B row's "units check → W" claim is valid only after this repair. **Severity resolved: MAJOR.**

### ERR-03 (audit A-3 / F-3 — MAJOR): Angular power distribution and radiation-zone field (Inst-02 §2.4.1)

**Affected:** `PHYS-D12-Inst-02.md` §2.4.1 (~lines 93–97): the $dP/d\Omega$ display uses denominator `16π²ε₀c` with $\dot{\mathbf a}$ = acceleration (m/s²); the $\mathbf E_{\rm rad}$ expression drops the explicit 1/R and carries a "(Gaussian-normalized)" hedge.

**Correct statement (SI, retarded-time evaluation).**

$$\frac{dP}{d\Omega} = \frac{q^2}{16\pi^2\varepsilon_0 c^3}\,\frac{\left|\mathbf n\times\left((\mathbf n-\boldsymbol\beta)\times\dot{\mathbf a}\right)\right|^2}{(1-\mathbf n\cdot\boldsymbol\beta)^5}, \qquad \mathbf E_{\rm rad} = \frac{q}{4\pi\varepsilon_0 c^2 R}\,\frac{\mathbf n\times\left((\mathbf n-\boldsymbol\beta)\times\dot{\mathbf a}\right)}{(1-\mathbf n\cdot\boldsymbol\beta)^3},$$

with $\dot{\mathbf a}$ the retarded acceleration in m/s², $R$ the source–observer distance, all quantities evaluated at retarded time. **Units check:** $q^2/(\varepsilon_0 c^3)\cdot\dot a^2$ = (J·m)·(s³/m³)·(m²/s⁴) = J/s = W per steradian ✓; $q/(\varepsilon_0 c^2 R)\cdot\dot a$ = V/m ✓ (this is exactly Eq. index E12, which was already correct — the body text should match it). Equivalently, with $\dot{\boldsymbol\beta} = \dot{\mathbf a}/c$ the angular distribution may be written with a single power of $c$; the two conventions must not be mixed. The beaming physics (fifth-power denominator, ~1/γ cone) narrated around the formula is correct and unaffected. **Severity resolved: MAJOR.**

### ERR-04 (audit A-5 / F-4 — MAJOR): Larmor worked example wrong by ~31 orders of magnitude (Inst-02 §2.3.2)

**Affected:** `PHYS-D12-Inst-02.md` §2.3.2 "Unit check (worked example)" (~line 60) and its continuity record.

**What was wrong.** For an electron with $a = 10^{15}$ m/s² the text claims $P \approx 1.70\times10^{8}$ W. Direct evaluation of the displayed (correct) formula gives $P \approx 5.7\times10^{-24}$ W — the printed value is wrong by ~31 orders of magnitude and is physically absurd (it would radiate the electron's rest energy in ~$10^{-21}$ s).

**Corrected calculation.** With $e = 1.602176634\times10^{-19}$ C, $\varepsilon_0 = 8.8541878128\times10^{-12}$ F/m, $c = 299\,792\,458$ m/s:

$$P = \frac{e^2 a^2}{6\pi\varepsilon_0 c^3} = \frac{(2.56697\times10^{-38})(10^{30})}{(6\pi)(8.8541878\times10^{-12})(2.99792458\times10^{8})^3} = \frac{2.56697\times10^{-8}}{4.497\times10^{15}} \approx \mathbf{5.7\times10^{-24}\ W}.$$

**Unit check:** numerator $e^2a^2/\varepsilon_0$ has units J·m·m²/s⁴·... = J·m³/s⁴·m⁻¹ bookkeeping gives J/s after the $1/c^3$ — the printed dimensional analysis in the installment is correct; only the arithmetic is wrong.

**Corrected interpretation.** The instantaneous Larmor power of a single electron at $a = 10^{15}$ m/s² is utterly negligible (~femtowatt-scale ×10⁻⁹). The classical-atom instability argument does **not** rest on this number: it rests on the *integrated* energy loss over an orbital period — an electron in a Bohr orbit radiates continuously and spirals inward on a timescale of ~$10^{-11}$ s despite each instantaneous power being small, because the loss is cumulative and uncompensated. The sentence "this is the quantitative origin of the classical atom's instability" should be read with that correction: the formula supplies the mechanism; the orbital-timescale integration (not shown) supplies the instability timescale. **Severity resolved: MAJOR.**

### ERR-05 (audit A-4 / F-5 — MAJOR): Synchrotron worked example off by 10³ in intermediates (Inst-02 §2.4.2 + Fig. 2.3)

**Affected:** `PHYS-D12-Inst-02.md` §2.4.2 "Worked example" (~lines 105–111) and the Figure 2.3 caption (~line 111).

**What was wrong.** For E = 5.0 GeV, B = 1.0 T the text gives ρ ≈ 1.671×10⁻² m, ω_c ≈ 2.52×10²² rad/s, f_c ≈ 4.0×10²¹ Hz, and "E_c = ħω_c ≈ 2.66×10⁻¹² J ≈ 16.6 keV". The intermediates are each wrong by 10³ (and 2.66×10⁻¹² J is actually 16.6 MeV, not keV); the final 16.6 keV is correct only because the errors cancel in print. A reader reproducing the arithmetic obtains 16.6 MeV.

**Corrected calculation** ($\gamma = E/m_ec^2 = 5.0\times10^9/5.1099895\times10^5 \approx 9785$; $m_ec = 2.7309\times10^{-22}$ kg·m/s; $e = 1.602176634\times10^{-19}$ C; $\hbar = 1.054571817\times10^{-34}$ J·s):

- $\rho = p/(eB) = \gamma m_e c/(eB) = (9785)(2.7309\times10^{-22})/(1.60218\times10^{-19}\times1.0) \approx \mathbf{16.7\ m}$ (not 1.671×10⁻² m).
- $\omega_c = \tfrac32\gamma^3 c/\rho = 1.5(9.368\times10^{11})(2.9979\times10^8)/16.7 \approx \mathbf{2.52\times10^{19}\ rad/s}$ (not 10²²).
- $f_c = \omega_c/2\pi \approx \mathbf{4.0\times10^{18}\ Hz}$.
- $E_c = \hbar\omega_c = (1.05457\times10^{-34})(2.52\times10^{19}) \approx 2.66\times10^{-15}\ \mathrm{J} \approx \mathbf{16.6\ keV}$ (internally consistent now: 2.66×10⁻¹⁵ J ÷ 1.602×10⁻¹⁹ J/eV ≈ 16.6×10³ eV).

**Cross-check:** $E_c[\mathrm{keV}] \approx 0.665\,E^2[\mathrm{GeV}]\,B[\mathrm{T}] = 0.665(25)(1.0) \approx 16.6$ keV ✓. The opening-angle estimate ~1/γ ≈ 1.0×10⁻⁴ rad is correct and unaffected. **Figure 2.3 caption** should read ω_c ≈ 2.5×10¹⁹ rad/s, f_c ≈ 4.0×10¹⁸ Hz. **Severity resolved: MAJOR.**

### ERR-06 (audit A-6 / F-6 — MAJOR): Larmor evaluations wrong (Inst-03 §3.6.1)

**Affected:** `PHYS-D12-Inst-03.md` §3.6.1 "Worked example (unit check)" (~line 76) and its continuity record (~lines 313–315, which repeats the wrong values).

**Corrected calculations** ($P = e^2a^2/(6\pi\varepsilon_0c^3)$; denominator $6\pi\varepsilon_0c^3 = 4.497\times10^{15}$ in SI throughout):

- For $a = 9.81$ m/s²: $P = (2.56697\times10^{-38})(96.24)/4.497\times10^{15} \approx \mathbf{5.5\times10^{-52}\ W}$ (printed 5.4×10⁻⁵⁵ — factor ~10³ low).
- For a hydrogen electron at $a \approx 10^{22}$ m/s²: $P = (2.56697\times10^{-38})(10^{44})/4.497\times10^{15} \approx \mathbf{5.7\times10^{-10}\ W}$ (printed 5.4×10⁻³⁰ — off by ~20 orders).
- At the more accurate atomic acceleration $a \approx 9\times10^{22}$ m/s²: $P \approx \mathbf{4.6\times10^{-8}\ W}$.

**Corrected conclusion.** "Still small per atom" is numerically wrong: the correct classical Larmor loss per atom is *large* (~10⁻⁸–10⁻¹⁰ W), which actually **strengthens** the intended point — a classical orbiting electron would radiate its binding energy in a tiny fraction of a second, making the classical-atom instability argument sharper, not weaker. The qualitative narrative (Larmor's classical failure motivates quantum discreteness) survives; only the numbers and the minimizing adjective were wrong. **Severity resolved: MAJOR.**

### ERR-07 (audit A-7 / F-7 — MAJOR): Rayleigh cross section wrong by 10² (Inst-04 §4.6.1)

**Affected:** `PHYS-D12-Inst-04.md` §4.6.1 "Worked example" (~lines 64–68) and continuity record (~line 415).

**Corrected calculation.** For $a = 50$ nm, $m = 1.33$, $\lambda = 550$ nm: $k = 1.142\times10^7$ m⁻¹, $x = ka = 0.571 \ll 1$, $(m^2-1)/(m^2+2) = 0.204$, $|\cdot|^2 = 0.0416$:

$$\sigma_{\rm sca} = \frac{8\pi}{3}k^4a^6\left|\frac{m^2-1}{m^2+2}\right|^2 = (8.378)(1.701\times10^{28})(1.5625\times10^{-44})(0.0416) \approx \mathbf{9.3\times10^{-17}\ m^2}$$

(printed 9.3×10⁻¹⁹ — factor 100 low; the intermediate factors printed are all correct, only the final product is wrong).

**Corrected ratio.** $\sigma_{\rm sca}/(\pi a^2) = 9.3\times10^{-17}/7.85\times10^{-15} \approx \mathbf{1.2\times10^{-2}}$ of the geometric area (printed ~10⁻⁴). The $\lambda^{-4}$ law, the Rayleigh/Mie boundary discussion, and the skylight argument are unaffected. **Severity resolved: MAJOR.**

### ERR-08 (audit A-8 / F-8 — MAJOR): Critical photon energy 111 eV misprinted as 111 keV (Inst-04 §5.3.3)

**Affected:** `PHYS-D12-Inst-04.md` §5.3.3 "Worked example" (~line 214) and continuity record (~line 418).

**What was wrong.** $\varepsilon_c = \hbar\omega_c = 1.779\times10^{-17}$ J was converted to "111.0 keV — hard X-rays". The conversion is off by 10³ and the spectral-regime label is wrong.

**Corrected statement.** $1.779\times10^{-17}\ \mathrm{J} \div 1.602\times10^{-19}\ \mathrm{J/eV} \approx \mathbf{111\ eV}$ — **extreme-ultraviolet**, not hard X-rays.

**Cross-check.** For the 1 GeV electron at ρ = 20 m, $B = p/(e\rho) = \gamma m_ec/(e\rho) \approx 0.167$ T, and the standard scaling $E_c[\mathrm{keV}] \approx 0.665\,E^2[\mathrm{GeV}]\,B[\mathrm{T}] = 0.665(1)(0.167) \approx 0.111$ keV = 111 eV ✓. The $\omega_c = 1.687\times10^{17}$ rad/s, $f_c = 26.8$ PHz, and power values in the same example are correct; only the J→eV conversion and label are wrong. **Severity resolved: MAJOR.**

### ERR-09 (audit A-9 / F-9 — MAJOR): Synchrotron power and beam bookkeeping (Inst-08 §10.3.1)

**Affected:** `PHYS-D12-Inst-08.md` §10.3.1 "Worked example 10.3-1" (~line 115) and continuity record (~line 299).

**Corrected per-electron power.** For $\gamma = 5.87\times10^3$, $\rho = 10$ m:

$$P = \frac{e^2c\gamma^4}{6\pi\varepsilon_0\rho^2} = \frac{2}{3}r_e m_e c^3\frac{\gamma^4}{\rho^2} \approx \frac{(2/3)(2.818\times10^{-15})(9.109\times10^{-31})(2.698\times10^{25})(1.187\times10^{15})}{100} \approx \mathbf{5.5\times10^{-7}\ W/e^-}$$

(printed 1.3×10⁻⁴ W — wrong by ~240×; verified two independent ways).

**Corrected beam bookkeeping.** "100 mA stored beam (~6×10¹⁷ e⁻)" conflates flux with population. $6\times10^{17}$ e⁻/s is the *flux* $I/e = 0.1/1.602\times10^{-19}$. For a ring of radius ρ = 10 m (circumference ≈ 62.8 m), the revolution time is $t_{\rm rev} = 2\pi\rho/c \approx 2.1\times10^{-7}$ s, so the stored population is $N \approx 6.24\times10^{17}\times2.1\times10^{-7} \approx \mathbf{1.3\times10^{11}\ e^-}$, giving total radiated power $P_{\rm tot} \approx 1.3\times10^{11}\times5.5\times10^{-7} \approx \mathbf{7\times10^{4}\ W}$ (not ~10¹³ W — off by ~8 orders). The $E_c \approx 6$ keV value in the same example is correct. **Severity resolved: MAJOR.**

### ERR-10 (audit A-10 / F-10 — MAJOR): Schwinger intensity unit/value inconsistency

**Affected:** `PHYS-D12-Inst-07.md` §7.12(b) (~line 141): "I_S ≈ 4.6×10²⁹ W/m²". `PHYS-D12-Inst-09.md` §12.2 (~line 75) and its continuity record (~line 551): "I_S = (1/2)cε₀E_S² ≈ 4.6×10²⁹ W/cm²".

**What was wrong.** The two installments state the same quantity in different units with different wrong values: Inst-07's W/m² figure is ~4 orders low; Inst-09's W/cm² figure is a factor 2 high (the formula includes the 1/2 but the number doesn't).

**Correct value** ($E_S = m_e^2c^3/(e\hbar) \approx 1.32\times10^{18}$ V/m; $\varepsilon_0 = 8.854\times10^{-12}$ F/m; $c = 2.998\times10^8$ m/s):

$$I_S = \tfrac12 c\varepsilon_0 E_S^2 = \tfrac12(2.998\times10^8)(8.854\times10^{-12})(1.32\times10^{18})^2 \approx 2.3\times10^{33}\ \mathrm{W/m^2} = \mathbf{2.3\times10^{29}\ W/cm^2}.$$

**Corrections required:** Inst-07 §7.12(b): replace "4.6×10²⁹ W/m²" with "≈ 2.3×10³³ W/m² (≈ 2.3×10²⁹ W/cm²)". Inst-09 §12.2 and continuity record: replace "4.6×10²⁹ W/cm²" with "2.3×10²⁹ W/cm²". **Consequence for A-20:** the correct ratio to the strongest laser intensities (~10²³–10²⁴ W/cm² at the 2026-11-24 cutoff) is ~5–6 orders of magnitude, not "ten orders" — Inst-09 §12.2's "roughly ten orders of magnitude above" should read "roughly five to six orders of magnitude above". **Severity resolved: MAJOR.**

### ERR-11 (audit A-11 / F-11 — MAJOR pending source check → RESOLVED): Synchrotron spectral-power prefactor

**Affected:** `PHYS-D12-Inst-04.md` §4.7.1 (~line 94) Airy form; `PHYS-D12-Inst-08.md` §10.3.1 (~line 109) K_{5/3} form; equation index E17 (Inst-09 §13.2, ~line 225) which reproduces the Inst-08 form; `00_metadata.json` equations list (same K form).

**What was wrong — both printed forms are defective, by different amounts.** The audit flagged a ~2ω_c disagreement between the two representations; independent recomputation shows the situation is worse and is now resolved definitively by integration against the total power.

- **Inst-04 Airy form** $dP/d\omega = (\sqrt3 e^2\gamma/4\pi\varepsilon_0 c)(\omega/\omega_c)\int_{\omega/\omega_c}^\infty \mathrm{Ai}(\xi)\,d\xi$ is **dimensionally inconsistent**: $e^2/(\varepsilon_0 c)$ carries units J·s, so the expression is J·s, not the required J for $dP/d\omega$. It is effectively missing a frequency-scale factor (a $1/\rho$-type factor; see below).
- **Inst-08 K_{5/3} form** $P(\omega) = (\sqrt3 e^2\gamma\omega/8\pi\varepsilon_0 c)\int_{\omega/\omega_c}^\infty K_{5/3}(\xi)\,d\xi$ is dimensionally consistent (J) but integrates to a total power larger than the correct Liénard synchrotron power by a factor **(3π/2)γ³ ≈ 4.7γ³** — verified analytically: $\int_0^\infty x\int_x^\infty K_{5/3}(\xi)d\xi\,dx = \tfrac12\int_0^\infty \xi^2 K_{5/3}(\xi)d\xi = 1.6123$, and substitution $\omega = \omega_c x$ produces an extra $\omega_c^2 \propto \gamma^6$ that the printed prefactor cannot absorb.

**Correct canonical form** (per unit *angular* frequency ω; multiply by 2π for per-unit-frequency ν), verified by exact integration to $P_{\rm tot} = e^2c\gamma^4/(6\pi\varepsilon_0\rho^2)$:

$$\boxed{\frac{dP}{d\omega} = \frac{e^2 c\gamma^4}{6\pi\varepsilon_0\rho^2}\cdot\frac{1}{\omega_c}\cdot F(x),\qquad x = \frac{\omega}{\omega_c},\qquad F(x) = \frac{9\sqrt3}{8\pi}\,x\int_x^\infty K_{5/3}(\xi)\,d\xi}$$

with $\int_0^\infty F(x)\,dx = 1$ (checked numerically: $(9\sqrt3/8\pi)\times1.61227 = 1.0000$), $F(x) \propto x^{1/3}$ as $x\to0$ and $F(x) \propto x^{1/2}e^{-x}$ as $x\to\infty$ — the standard universal synchrotron spectral function peaking at $x \approx 0.29$. Expanded in SI:

$$\frac{dP}{d\omega} = \frac{\sqrt3\,e^2\gamma}{8\pi^2\varepsilon_0\,\rho}\cdot\frac{\omega}{\omega_c}\int_{\omega/\omega_c}^\infty K_{5/3}(\xi)\,d\xi \qquad \left(\omega_c = \tfrac32\gamma^3 c/\rho\right).$$

**Equivalent Airy-integral representation** of the same function: $F(x) = 5.634\,x\int_x^\infty \mathrm{Ai}(\xi)\,d\xi$ (since $\int_0^\infty x\int_x^\infty\mathrm{Ai}\,dx = \tfrac12\int_0^\infty t^2\mathrm{Ai}(t)dt = 0.17751$, and $1/0.17751 = 5.634$), so the corrected Airy form of Inst-04 §4.7.1 is

$$\frac{dP}{d\omega} = \frac{e^2\gamma}{9\pi\varepsilon_0\rho}\cdot 5.634\,\frac{\omega}{\omega_c}\int_{\omega/\omega_c}^\infty \mathrm{Ai}(\xi)\,d\xi = \frac{\sqrt3\,e^2\gamma}{8\pi^2\varepsilon_0\,\rho}\cdot\frac{\omega}{\omega_c}\int_{\omega/\omega_c}^\infty K_{5/3}(\xi)\,d\xi,$$

i.e., the two representations are identical after the standard Airy–Bessel identities; the printed versions differed because each carried a wrong prefactor ($1/c$ where $1/\rho$ belongs in one, an extra $\omega$ in the other).

**Required edits:** Inst-04 §4.7.1 replace the displayed formula with the boxed form above (Airy or K version); Inst-08 §10.3.1 replace $P(\omega)$ with the boxed K_{5/3} form (the $(\omega/\omega_c)$-normalized version is recommended for clarity); E17 → `P(ω) = (√3 e²γ/8π²ε₀ρ)·(ω/ω_c)∫_{ω/ω_c}^∞ K_{5/3}(ξ)dξ` or the normalized $P_{\rm tot}F(x)/\omega_c$ form; metadata `equations` entry likewise. **Verification level:** Level A — checked by analytic integration against the independently verified total power $e^2c\gamma^4/(6\pi\varepsilon_0\rho^2)$ (itself verified in Inst-04 §5.3.3/Inst-05) and against the standard spectral-function properties; consistent with Schwinger 1949 [B16] and Hofmann [B39] as cited. **Severity resolved: MAJOR (was MODERATE pending source check; now resolved with derivation).**

### ERR-12 (audit A-12 / F-12 — MODERATE): Eq. index E14 bracket dimensionally wrong

**Affected:** `PHYS-D12-Inst-09.md` §13.2 equation index, entry E14 (~line 222).

**What was wrong.** `P_Liénard = e²γ⁶/(6πε₀c³)[a²−|β×a|²/c²]` — $|\boldsymbol\beta\times\mathbf a|^2/c^2$ has units s⁻², not m²/s⁴, so the bracket is dimensionally inconsistent.

**Corrected entry.** E14 should read

$$P_{\rm L\acute inard} = \frac{q^2\gamma^6}{6\pi\varepsilon_0 c^3}\left[a^2 - \frac{|\mathbf v\times\mathbf a|^2}{c^2}\right] = \frac{q^2\gamma^4}{6\pi\varepsilon_0 c^3}\left[a^2_\perp + \gamma^2 a^2_\parallel\right],$$

(i.e., use $|\mathbf v\times\mathbf a|^2/c^2$ or equivalently $|\boldsymbol\beta\times\mathbf a|^2$ — note $|\boldsymbol\beta\times\mathbf a|^2 = |\mathbf v\times\mathbf a|^2/c^2$ exactly, which is the cleanest fix), and the decomposition must carry the ERR-01 corrected $\perp/\parallel$ assignment. Using $q^2$ (or noting $q=e$ for an electron) keeps consistency with the catalog. **Severity resolved: MODERATE.**

### ERR-13 (audit A-13 / F-13 — MODERATE): Eq. index E20 Frank–Tamm garbled; E22/E26 schematic tags

**Affected:** `PHYS-D12-Inst-09.md` §13.2, entries E20 (~line 228), E22 (~line 230), E26 (~line 234).

**Corrected E20.** The Frank–Tamm energy-loss formula per unit path length and angular frequency (SI, uniform medium, $\beta > 1/n$, $\omega$ below the medium cutoff) is

$$\frac{d^2W}{dx\,d\omega} = \frac{e^2\omega}{4\pi\varepsilon_0 c^2}\left(1 - \frac{1}{\beta^2 n^2}\right),$$

replacing the garbled `(e²/4πε₀c²)(1−1/(β²n²))ω/c(1−...)` rendering. This is consistent with the correct integral form already printed in Inst-02 §2.4.3 and Inst-05 Table 5.9 (~line 91). Units: J·m⁻¹·s per (m·rad/s)... i.e., J/m per unit angular frequency ✓.

**E22, E26.** Tag both entries "(schematic index form — see §5.7 / §10.1 for full expressions)"; their ellipses (`ln(...)`, schematic ALD rendering) are acceptable as index shorthand but must be labeled as such per the audit. **Severity resolved: MODERATE.**

### ERR-14 (audit D / F-14 — MODERATE): B55–B60 named-but-uncited — targeted errata citations

**Affected:** historical passages in `PHYS-D12-Inst-01.md` §2.1.1–§2.1.2 (~lines 149–162) and `PHYS-D12-Inst-02.md` §2.3.3/§2.5.1 (~lines 81–85, 161); bibliography keys B55–B60 in `plan/BIBLIOGRAPHY.md`.

**Disposition: resolved by errata citation mapping (recommended option, adopted).** The six works exist, are correctly described, and are cross-checked by Tier-4 scholarship, so this was never a fabrication flag. Rather than a waiver, this errata records the direct citations that the installment text should carry. The authoritative citation insertions are:

| Key | Work | Passage to cite | Suggested bracketed citation |
|---|---|---|---|
| B55 | Ampère, *Théorie…* 1826 | Inst-01 §2.1.1, "Ampère's *Théorie mathématique des phénomènes électrodynamiques* (1826) systematized current interactions" (~line 149) | `[D12-B55]` |
| B56 | Biot–Savart 1820 | Inst-01 §2.1.1, "a force law that Biot and Savart independently formulated as a line-current integral (1820)" (~line 149); optionally Inst-02 §3.4.2 "instantaneous Biot–Savart field" (~line 217) | `[D12-B56]` |
| B57 | Neumann 1845 | Inst-01 §2.1.2, "Neumann formulated electrodynamic potentials in Lagrangian form in 1845" (~line 155) | `[D12-B57]` |
| B58 | Weber–Kohlrausch 1856 | Inst-01 §2.1.2, "Weber's and Kohlrausch's ratio of electromagnetic to electrostatic units" (~line 162) | `[D12-B58]` |
| B59 | Michelson–Morley 1887 | Inst-02 §2.5.1, "The Michelson–Morley experiment of 1887…" (~line 161); Inst-01 Figure 2.1 timeline node | `[D12-B59]` |
| B60 | Heaviside 1888 | Inst-02 §2.3.3 priority discussion, "Heaviside had obtained equivalent results in 1888–1891" (~line 85) | `[D12-B60]` |

Until the installment prose is next revised (or a corpus-level citation pass runs), **this table is the authoritative record** that these passages carry primary-source support; the named-but-uncited flag is hereby dispositioned as *citations assigned via errata*. If the corpus owner prefers prose-level brackets, the insertions above are drop-in. **Severity resolved: MODERATE.**

### ERR-15 (audit C-1 / F-15 — MODERATE): Grating/periodic-structure coverage gap

**Affected:** conceptual bridge between §7.4.1/§9.6.1/§10.6.2/§12.5 across Installments 06–09; no dedicated subsection exists.

**Disposition: resolved by errata note (coverage patch, no formula corrections).** The following paragraph is the authoritative coverage note pending any future deepening installment:

> *Grating and periodic-structure scattering.* The scattering formalism of Part 4 §4.6 treats isolated particles; the complementary canonical problem — scattering by a periodic surface or volume — is the diffraction grating: an incident plane wave couples to discrete diffraction orders at angles fixed by the grating equation $d(\sin\theta_m - \sin\theta_i) = m\lambda$ (m integer), with efficiencies governed by the groove/profile Fourier coefficients (blazing redirects energy into a chosen order; the Rayleigh–Wood anomaly marks the appearance/disappearance of grazing orders). Frequency-selective surfaces, metasurfaces, and photonic crystals invoked in §7.4.1, §9.6.1, §10.6.2, and §12.5 are all periodic-structure problems at heart: their unit-cell scattering is computed by the same Mie/MoM machinery applied to a supercell with Bloch boundary conditions, and their passivity/causality bounds (Part 10 §10.7) constrain what any grating can do. This treatise deliberately stops at the pointer level — rigorous grating theory (Rayleigh's method, perfectly-matched-layer eigenmode expansion, RCWA) is a computational-electromagnetics topic owned jointly with D42 — but the bridge stated here closes the conceptual gap flagged by the audit.

**Receiving-antenna thinness (C-2):** recorded as an accepted scope limitation — §9.1 treats MIMO/beamforming at the array-factor level and antenna effective aperture/noise temperature are deferred to a possible future deepening installment; no correction required, flag preserved. **Severity resolved: MODERATE (coverage note added; C-2 accepted as scope).**

### ERR-16 (audit A-14…A-23, C-4 / F-16 — MINOR bundle)

All minor editorial items, dispositioned:

1. **Inst-08 §10.1.1 (~line 69):** "external acceleration eE/m_e ≈ 1.76×10¹⁹ m/s²" for E = 10¹¹ V/m → correct value $eE/m_e = (1.602\times10^{-19})(10^{11})/(9.109\times10^{-31}) \approx \mathbf{1.76\times10^{22}\ m/s^2}$ (factor 10³; incidental to the ωτ₀ point).
2. **Inst-07 Figure 7.7-1 caption (~line 81):** "|F|² = 0.5 crossed at λ ≈ 5.3σ_z" → solving $\exp[-(2\pi\sigma_z/\lambda)^2] = 0.5$ gives $\lambda = 2\pi\sigma_z/\sqrt{\ln 2} \approx \mathbf{7.55\,\sigma_z}$.
3. **Inst-01 (~lines 199 and ~203):** the "Hertz figure-of-eight pattern" paragraph is duplicated nearly verbatim — the second, shorter occurrence should be deleted on next prose revision (first occurrence carries the fuller statement).
4. **Inst-06 §7.2.1 (~line 81):** literal placeholder "P = I₀²(πℓ/λ)²·(something)" → the intended expression is $P = \tfrac12 I_0^2 R_{\rm rad}$. **Convention flag (new, Level B):** the printed $R_{\rm rad} = 80\pi^2(\ell/\lambda)^2 \approx 790(\ell/\lambda)^2\ \Omega$ is the *uniform-current* Hertzian-dipole value; for the stated triangular distribution $I(z) = I_0(1-2|z|/\ell)$ the current moment is halved and the consistent value is $R_{\rm rad} = 20\pi^2(\ell/\lambda)^2 \approx 197(\ell/\lambda)^2\ \Omega$. The two conventions differ by the current-distribution normalization of $I_0$; flagged for verification against Balanis/Stutzman–Thiele at re-audit rather than silently chosen here.
5. **Inst-06 §7.2.1 (~line 83):** "corrected by lengthening to ~0.48–0.49λ" → 0.48–0.49λ is *shorter* than λ/2; should read "shortening" (resonant thin-dipole length ≈ 0.48–0.49λ for a purely resistive design).
6. **Inst-06 §7.5.1 (~line 147):** dangling "(§63)" → should read "§5.7 of Inst-02 / [D12-B63]".
7. **Section-label normalization:** Inst-02 header/continuity references "§§3.5–3.12" (lines 25, 171, 259, 281, 336) → actual TOC subsections are §§3.5–3.7 (Part 3 ends at §3.7); Inst-04 header "Part 4 §§4.6–4.12" (line 28) and note "§§4.9–4.12" → Part 4 ends at §4.8. Inst-04's own note already documents the quirk; all such labels should read the realized section ranges.
8. **Inst-09 §12.2:** "ten orders of magnitude above the strongest laser intensities" → "~5–6 orders" (see ERR-10).
9. **Metadata drift:** `00_metadata.json` sections_completed claims "glossary ~65 terms" vs actual ~54 rows (C-4) — cosmetic overstatement, correct to "~54 terms" or recount at next revision; audit noted treatise word count 71,779 (the 71,777 figure in some continuity records is stale by 2).
10. **Eq. index E22 (Bethe–Heitler) and E26 (ALD):** add "(schematic)" tags — see ERR-13.
11. **Metadata equations list:** the entry "cyclotron frequency … ≈ 28 GHz per tesla" omits that $\omega_c = eB/m_e$ is in rad/s (28 GHz is $f_c = \omega_c/2\pi$); body text is correct — annotate at next metadata revision.

**Severity resolved: MINOR (all items dispositioned).**

### ERR-17 (audit C-5 / F-17 — MINOR): Figures 14.1/14.2 rendering decision

**Affected:** `PHYS-D12-Inst-10.md` Figures 14.1 and 14.2, explicitly deferred "to the audit/errata stage."

**Disposition:** deferred to the corpus owner / parent agent — rendering pipeline decision, not a scientific correction. The textual descriptions in Inst-10 are scientifically accurate; no errata text change required. Flag preserved. **Severity resolved: MINOR (decision deferred, recorded).**

---

## 3. Consolidated corrected-values table (authoritative)

| Quantity | Wrong value(s) printed | Correct value | Location(s) corrected |
|---|---|---|---|
| Liénard decomposition | $[a^2_\parallel + \gamma^2 a^2_\perp]$ | $[a^2_\perp + \gamma^2 a^2_\parallel]$ | Inst-04 §5.3.2; E14 |
| Liénard denominator | $6\pi\varepsilon_0 c$ | $6\pi\varepsilon_0 c^3$ | Inst-02 §2.3.3; Inst-05 Table 5.9-B |
| dP/dΩ denominator | $16\pi^2\varepsilon_0 c$ | $16\pi^2\varepsilon_0 c^3$ | Inst-02 §2.4.1 |
| E_rad | missing 1/R, "Gaussian-normalized" | $(q/4\pi\varepsilon_0 c^2 R)[\,\cdots\,]$ | Inst-02 §2.4.1 (= E12) |
| Larmor P, a=10¹⁵ m/s² | 1.70×10⁸ W | **5.7×10⁻²⁴ W** | Inst-02 §2.3.2 |
| Synchrotron ρ (5 GeV, 1 T) | 1.671×10⁻² m | **16.7 m** | Inst-02 §2.4.2, Fig 2.3 |
| Synchrotron ω_c (same) | 2.52×10²² rad/s | **2.52×10¹⁹ rad/s** | Inst-02 §2.4.2, Fig 2.3 |
| Synchrotron f_c (same) | 4.0×10²¹ Hz | **4.0×10¹⁸ Hz** | Inst-02 §2.4.2, Fig 2.3 |
| Synchrotron E_c (same) | "2.66×10⁻¹² J ≈ 16.6 keV" | **2.66×10⁻¹⁵ J ≈ 16.6 keV** | Inst-02 §2.4.2 |
| Larmor P, a=9.81 m/s² | 5.4×10⁻⁵⁵ W | **5.5×10⁻⁵² W** | Inst-03 §3.6.1 |
| Larmor P, a=10²² m/s² | 5.4×10⁻³⁰ W | **5.7×10⁻¹⁰ W** (4.6×10⁻⁸ W at a≈9×10²²) | Inst-03 §3.6.1 |
| Rayleigh σ_sca (50 nm, m=1.33, 550 nm) | 9.3×10⁻¹⁹ m² | **9.3×10⁻¹⁷ m²** | Inst-04 §4.6.1 |
| Rayleigh/geometric ratio | ~10⁻⁴ | **~1.2×10⁻²** | Inst-04 §4.6.1 |
| Critical photon ε_c (1 GeV, ρ=20 m) | "111.0 keV, hard X-rays" | **111 eV, EUV** | Inst-04 §5.3.3 |
| Synchrotron power/e⁻ (γ=5.87×10³, ρ=10 m) | 1.3×10⁻⁴ W | **5.5×10⁻⁷ W** | Inst-08 §10.3.1 |
| 100 mA beam total power | ~10¹³ W (6×10¹⁷ "stored") | **~7×10⁴ W** (N_stored ≈ 1.3×10¹¹; 6×10¹⁷ is flux e⁻/s) | Inst-08 §10.3.1 |
| Schwinger intensity I_S | 4.6×10²⁹ W/m² (Inst-07); 4.6×10²⁹ W/cm² (Inst-09) | **2.3×10³³ W/m² = 2.3×10²⁹ W/cm²** | Inst-07 §7.12(b); Inst-09 §12.2 + continuity |
| Laser-intensity gap | "ten orders" | **~5–6 orders** | Inst-09 §12.2 |
| Synchrotron spectrum prefactor | two inconsistent forms | $dP/d\omega = P_{\rm tot}F(x)/\omega_c$ (boxed, ERR-11) | Inst-04 §4.7.1; Inst-08 §10.3.1; E17; metadata |
| eE/m_e (E=10¹¹ V/m) | 1.76×10¹⁹ m/s² | **1.76×10²² m/s²** | Inst-08 §10.1.1 |
| Form-factor half-max λ | 5.3σ_z | **7.55σ_z** | Inst-07 Fig. 7.7-1 |
| Frank–Tamm index entry | garbled ellipsis | $d^2W/(dx\,d\omega) = (e^2\omega/4\pi\varepsilon_0 c^2)(1-1/\beta^2n^2)$ | E20 |

Stale continuity-record values superseded by this table: Inst-03 (~lines 313–315), Inst-04 (~lines 415–418), Inst-08 (~line 299), Inst-09 (~line 551).

---

## 4. Dispositions summary

- **F-1–F-13:** all corrected above with derivations/unit checks; installment prose intentionally left unedited per S4.
- **F-14 (B55–B60):** resolved by errata citation mapping (ERR-14) — citations assigned authoritatively; no waiver needed.
- **F-15 (coverage):** grating/periodic-structure note added (ERR-15); §9.1 receiving-antenna thinness accepted as scope limitation.
- **F-16 (minors):** all eleven items dispositioned (ERR-16), including one new convention flag on the short-dipole radiation resistance.
- **F-17 (figures):** rendering decision deferred to corpus owner (ERR-17).

**Metadata action taken:** `00_metadata.json` updated — errata file added to `installments`, `errata` field records this document as authoritative, `status` remains `audited_with_flags`, `last_revised` = 2026-11-24, note "errata applied, ready for re-audit".

---

## 5. Session continuity record

- **Date:** 2026-11-24 · **Scope:** PHYS-D12-electrodynamics treatise, post-audit errata pass.
- **Inputs:** `audit/PHYS-D12_AUDIT.md` (17-item ERRATA table F-1–F-17 + coverage findings A-1–A-23, C-1–C-5); `standards/STANDARDS_ADDENDUM.md` S4; `standards/AUDIT_PROMPT.md`; installments Inst-01–10; `plan/BIBLIOGRAPHY.md`.
- **Actions:** every audit F-item verified against installment text and, where numerical, independently recomputed (all six wrong worked examples re-derived; Schwinger intensity recomputed from CODATA 2022; synchrotron spectral prefactor resolved by analytic integration — a case where the audit's "~2ω_c discrepancy, verify against Schwinger/Hofmann" was sharpened to "both printed forms defective; correct form derived and integration-verified").
- **Output:** this file `installments/PHYS-D12-ERRATA-01.md`; `00_metadata.json` errata reference added; status kept `audited_with_flags` pending re-audit.
- **Next:** re-audit of errata scope per `standards/AUDIT_PROMPT.md`; on pass, promote to `complete_audited`. Optional future work: prose-level citation insertion for B55–B60 (ERR-14 table is drop-in), short-dipole R_rad convention verification (ERR-16 item 4), Figures 14.1/14.2 rendering (ERR-17), coverage deepening installments (ERR-15 C-2).
- **Word count:** ~4,900 (errata installment only; treatise body unchanged at 71,779 words).
