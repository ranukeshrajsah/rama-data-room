---
title: "PHYSICS DOMAIN 07 — STATISTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D07-statistical-mechanics/installments/PHYS-D07-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D07
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
status: "ERRATA — corrections to Installments 04–09 per"
---
# PHYSICS DOMAIN 07 — STATISTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D07
DOCUMENT TYPE:          Errata installment (dated correction record)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
STATUS:                 ERRATA — corrections to Installments 04–09 per
                        audit/PHYS-D07_AUDIT.md findings F1–F12
SCOPE:                  PHYS-D07-Inst-04.md, Inst-05.md, Inst-06.md,
                        Inst-07.md, Inst-08.md, Inst-09.md
PROTOCOL:               S4 — original installment prose is NOT silently
                        rewritten; corrections are recorded here and applied
                        as dated errata
```

**Errata date:** 2026-11-24 · **Source:** audit/PHYS-D07_AUDIT.md (findings B1–B8, F1–F12)

Per the S4 protocol, the original installment text is preserved; the corrections below are authoritative for the quantities stated. Each entry gives the location, the error, the correction with recomputation, and the verification basis.

---


![PHYS-D07 Statistical Mechanics: Maxwell–Boltzmann speed distribution f(v) — H₂](assets/plots/maxwell_speed.png) <!-- asset:PHYS-D07-maxwell_speed.png -->
## ERR-01 (MAJOR) — Kibble–Zurek exponent and defect density (Inst-08 §10.9)

**Error.** The worked example for $^4$He quenched through $T_\lambda$ used exponent $-1.6$ in $n_{\rm defect} \propto \tau_Q^{-d\nu/(1+z\nu)}$ and reported $n \sim 4\times10^{19}$ m⁻³.

**Correction.** For $d=3$, $\nu \approx 0.671$ (3D XY), $z \approx 2$: the exponent is
$$\frac{d\nu}{1+z\nu} = \frac{3(0.671)}{1+2(0.671)} = \frac{2.013}{2.342} = 0.859.$$
With $\tau_Q = T_\lambda/(dT/dt) = 2.17/(10^6) = 2.17\times10^{-6}$ s, $\tau_0 \sim 10^{-12}$ s, $\xi_0 \sim 10^{-10}$ m:
$$n \sim \xi_0^{-3}\left(\frac{\tau_Q}{\tau_0}\right)^{-0.859} = 10^{30}\times(2.17\times10^{6})^{-0.859} \approx 10^{30}\times3.6\times10^{-6} \approx 3.6\times10^{24}\ \mathrm{m^{-3}}.$$
**Corrected value:** $n \sim 4\times10^{24}$ m⁻³ (order-of-magnitude; depends sensitively on assumed $\tau_0$ and $\xi_0$; the printed $4\times10^{19}$ was wrong by ~10⁵). Unit check: m⁻³ ✓. Note: vortex *line* density quoted in experiments is per unit area; conversion requires the sample geometry — flagged as a modeling caveat, not an error.

## ERR-02 (MODERATE) — Critical slowing down numbers (Inst-08 §10.6)

**Error.** Printed $\tau \sim 6$ µs at $t=10^{-3}$ and $\tau \sim 6$ ms at $t=10^{-6}$.

**Correction.** With $z\nu \approx 2.02\times0.630 = 1.273$ and $\tau_0 \sim 10^{-12}$ s:
- $t=10^{-3}$: $\tau = 10^{-12}(10^{-3})^{-1.273} = 10^{-12}\times6.6\times10^{3} \approx 6.6\times10^{-9}$ s = **6.6 ns**.
- $t=10^{-6}$: $\tau = 10^{-12}(10^{-6})^{-1.273} = 10^{-12}\times4.3\times10^{7} \approx 4.3\times10^{-5}$ s = **43 µs**.

Both printed values were ~10³ too large; the qualitative conclusion (critical slowing down is dramatic and measurable) is unchanged.

## ERR-03 (MODERATE) — OU mean first-passage formula (Inst-05 §6.5)

**Error.** The displayed MFPT expression for the Ornstein–Uhlenbeck process was dimensionally inconsistent and could not reproduce the stated $\langle T\rangle \approx 53/\theta$.

**Correction.** For $\dot x = -\theta x + \xi(t)$, $\langle\xi(t)\xi(t')\rangle = 2D\delta(t-t')$, absorbing boundary at $x=0$, the exact MFPT from $x_0>0$ is
$$\langle T\rangle = \frac{1}{D}\int_0^{x_0} dy\; e^{\theta y^2/(2D)} \int_y^{\infty} dz\; e^{-\theta z^2/(2D)}.$$
Units: (1/D)[m²/s]⁻¹ × m × m = s ✓. In the large-barrier regime $x_0 \gg \sqrt{D/\theta}$ this reduces to the Kramers form $\langle T\rangle \approx (\omega_a\omega_b/2\pi\gamma)e^{\beta\Delta U}$ with $\beta\Delta U = \theta x_0^2/(2D)$. The numerical estimate $\langle T\rangle \approx 53/\theta$ for $x_0=3\sqrt{D/\theta}$ is withdrawn pending a clean evaluation of the integral; the qualitative statement (exponential sensitivity to barrier height) stands.

## ERR-04 (MODERATE) — Green–Kubo correlator convention (Inst-04 §5.5)

**Error.** $\sigma = (k_BT)^{-1}\int_0^\infty\langle J(0)J(t)\rangle dt$ and $\kappa = (k_BT^2)^{-1}\int_0^\infty\langle J_Q(0)J_Q(t)\rangle dt$ lack an explicit volume/per-volume specification and are dimensionally ambiguous as printed.

**Correction.** With $j$ the electrical current *density* (A/m²) and $\mathbf{j}_Q$ the heat-flux *density* (W/m²), the standard forms are
$$\sigma = \frac{V}{k_BT}\int_0^\infty dt\,\langle j_x(0)j_x(t)\rangle, \qquad \kappa = \frac{V}{k_BT^2}\int_0^\infty dt\,\langle j_{Q,x}(0)j_{Q,x}(t)\rangle,$$
equivalently written with *total* currents and correlators normalized per unit volume. Units check: $V\cdot(A/m^2)^2\cdot s/(J) = m^3 A^2 s/(m^4 V A s) = A/(V m) = S/m$ ✓; for $\kappa$: $m^3 (W/m^2)^2 s/(J\cdot K) = W/(m\cdot K)$ ✓. The diffusion form $D=\int_0^\infty\langle v(0)v(t)\rangle dt$ is already correct (m²/s) for a single tagged particle.

## ERR-05 (MINOR) — Debye lattice specific heat of Cu at 10 K (Inst-07 §8.4)

**Error.** Used prefactor 194.4 and obtained $C_V^{\rm ph} \approx 51.7$ mJ/(mol·K); electronic fraction quoted ~12%.

**Correction.** $C_V^{\rm ph} = \frac{12\pi^4}{5}R(T/\Theta_D)^3 = 233.78\times8.314\times(10/315)^3 \approx 62$ mJ/(mol·K). Electronic $C_V^{\rm el} = \gamma T = 6.95$ mJ/(mol·K) is then ~10% of the total at 10 K; at 1 K the electronic term exceeds the lattice term by ~11×. Qualitative conclusions unchanged.

## ERR-06 (MINOR) — CO₂ correlation lengths (Inst-07 §8.3)

**Error.** Printed $\xi \approx 14.8$ nm at $\Delta T = 0.1$ K and $\approx 63$ nm at $\Delta T = 0.01$ K.

**Correction.** With $\xi_0 = 1.0$ Å, $\nu = 0.630$, $T_c = 304.1$ K:
- $\Delta T = 0.1$ K: $|t| = 3.29\times10^{-4}$, $|t|^{-0.630} \approx 156$ → $\xi \approx 15.6$ nm.
- $\Delta T = 0.01$ K: $|t|^{-0.630} \approx 667$ → $\xi \approx 67$ nm.
- $\Delta T = 0.001$ K: $\xi \approx 285$ nm (printed ~270 nm — also corrected).

## ERR-07 (MINOR) — Debye C_V of Cu at 30 K (Inst-06 §7.1)

**Error.** Printed "≈0.03×24.94 ≈ 0.75 J/(mol·K)".

**Correction.** $C_V = \frac{12\pi^4}{5}R(T/\Theta_D)^3 = 233.78\times8.314\times(30/315)^3 \approx 1.68$ J/(mol·K), i.e., ratio to $3R$ is $\approx 0.067$ (not 0.03). The 33-fold reduction claim is corrected to ~15-fold.

## ERR-08 (MINOR) — Random close packing value (Inst-08 §10.8)

**Error.** Printed "glasses form at $\phi \approx 0.58$–$0.60$ (random close packing)".

**Correction.** Random close packing for *monodisperse* hard spheres is $\phi_{\rm RCP} \approx 0.64$; the range 0.58–0.60 applies to polydisperse or frictional systems. The MCT–RCP gap ($\phi_c^{\rm MCT} \approx 0.516$ vs $\phi_{\rm RCP} \approx 0.64$) is in fact larger than printed, strengthening the stated discrepancy.

## ERR-09 (MINOR) — XY universality-class table entry (Inst-09 §13.8)

**Error.** 2D XY row contained the informal cell "β = 1/8? No — BKT transition".

**Correction.** The 2D XY model has a Berezinskii–Kosterlitz–Thouless transition at $T_{\rm BKT}$ with *essential-singularity* divergence $\xi \sim \exp(b|t|^{-1/2})$ — there is no power-law order-parameter exponent $\beta$ in 2D XY (quasi-long-range order below $T_{\rm BKT}$). 3D XY exponents listed ($\beta\approx0.348$, $\gamma\approx1.316$, $\nu\approx0.672$) are correct.

## ERR-10 (MINOR) — Part 3 section-numbering duplication

**Status.** Already documented in every continuity record since Inst-03: content sections numbered §3.1–§3.13 in Inst-02 collide with TOC §3.11 (misconceptions catalog). No silent renumbering performed per S4; resolution deferred to the Part-13 archive pass (now executed — archive retains both mappings explicitly).

## ERR-11 (MODERATE) — Bibliography gaps (plan/BIBLIOGRAPHY.md)

Named references appearing in text without `[D07-Bnn]` keys (bibliography gaps — sources are real and correctly described, but no entry exists): Debye (1912), Landauer (1961), Szilard (1929), Bennett (1982), Ramsey (1956), Purcell (1951), Einstein (1907), Mori (1965), Zwanzig (1961), Hohenberg–Halperin (1977), Parisi (1979–80), Sinai (1963/1970), Chernov–Sinai, Bohigas–Giannoni–Schmit (1984), Lieb–Liniger (1963), Percus–Yevick (1958), Bustamante–Liphardt–Ritort (2005), Zurek (1985), de Gennes, Lieb, Simon. **No keys were fabricated;** these are recorded as gaps for a future bibliography expansion. Citations that do appear all resolve to real entries.

## ERR-12 (MODERATE) — Word-count shortfall vs target

Actual cumulative prose: **53,271 words** (`wc -w`, all nine installments) vs 75,000 target (~29% under). Shortfall concentrated in Inst-05 (4,734 vs ~7,500) and Inst-06 (3,318 vs ~4,500). Coverage of all TOC sections is complete; depth is monograph-introductory. Recorded as a residual limitation, not an error.

---

## Verification statement

All corrections above were recomputed independently during the audit pass. ERR-01/ERR-02 change quantitative results but not qualitative conclusions; ERR-03 withdraws one unverifiable number; ERR-04 is a convention clarification; ERR-05–ERR-09 are numerical/table corrections; ERR-10–ERR-12 are documentation residuals. No CRITICAL findings exist; all MAJOR/MODERATE findings are dispositioned by this errata.

*End of errata.*
