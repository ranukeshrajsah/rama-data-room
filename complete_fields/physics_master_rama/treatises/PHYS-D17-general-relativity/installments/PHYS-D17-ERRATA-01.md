---
title: "PHYS-D17 GENERAL RELATIVITY — ERRATA 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-25
document_id: PHYS-D17
---
# PHYS-D17 GENERAL RELATIVITY — ERRATA 01

```
DOCUMENT ID:            PHYS-D17
DOCUMENT TYPE:          Errata installment (S4 protocol — corrections to prior installments;
                        original prose is NOT rewritten)
DATE:                   2026-11-25
TRIGGER:                audit/PHYS-D17_AUDIT.md findings A1 (MAJOR), A2 (MODERATE)
SCOPE:                  PHYS-D17-Inst-02.md (WE2), PHYS-D17-Inst-03.md (WE5)
STATUS:                 Corrections authoritative; supersede the cited passages
```

Per the S4 protocol, corrections are issued here rather than by silently editing installment prose. Readers should treat the corrected values below as authoritative.

---


![PHYS-D17 General Relativity: Gravitational time dilation & effective potential](assets/plots/grav_redshift.png) <!-- asset:PHYS-D17-grav_redshift.png -->

![PHYS-D17 General Relativity: Schwarzschild effective potential](assets/diagrams/potential_well.svg) <!-- asset:PHYS-D17-potential_well.svg -->
## ERRATUM E1 — Inst-03, Worked Example 5 (tidal/geodesic-deviation numbers)

**Location:** `installments/PHYS-D17-Inst-03.md`, "WORKED EXAMPLE 5 (consolidated) — Geodesic deviation order-of-magnitude: Earth vs black hole" (the §4-layer consolidated worked example).

**Problem:** three numerical results are incorrect.

1. **Earth surface, $L = 1$ m.** Printed: $a_{\text{tidal}} \approx 4.9\times10^{-7}\ \text{m s}^{-2}$. Correct:

$$a_{\text{tidal}} = \frac{2GM_\oplus L}{r^3} = \frac{2(6.674\times10^{-11})(5.97\times10^{24})(1)}{(6.378\times10^{6})^3} \approx 3.07\times10^{-6}\ \text{m s}^{-2} \approx 3.1\times10^{-7}\,g.$$

(The printed value is low by a factor ~6.3. The qualitative conclusion — negligible — is unchanged.)

2. **Solar-mass black hole at $r = 10r_s = 29.5$ km, $L = 1$ m.** Printed: $3.4\times10^{3}\ \text{m s}^{-2} \approx 350\,g$. Correct ($r_s = 2GM_\odot/c^2 = 2.955$ km, $r = 2.955\times10^{4}$ m):

$$a_{\text{tidal}} = \frac{2(6.674\times10^{-11})(1.99\times10^{30})(1)}{(2.955\times10^{4})^3} \approx 1.03\times10^{7}\ \text{m s}^{-2} \approx 1.05\times10^{6}\,g.$$

(The printed value is low by a factor ~3000.)

3. **Interpretation sentences.** (a) "at the horizon ($r=r_s$) a solar-mass hole's tidal field across a human body is already ~$10^{8}\,g$" — correct value across 1.7 m is $\approx 1.8\times10^{9}\,g$ (i.e., ~$10^{9}$–$10^{10}\,g$; consistent with the corrected §7.10 worked example in Inst-07, which gives ~$2\times10^{10}$ m s$^{-2}$ for 2 m). (b) "For a supermassive hole ($10^{9}M_\odot$) horizon crossing is gentle: $a_{\text{tidal}} \sim 10^{-3}\,g$ across 1.7 m" — the $10^{-3}\,g$ figure corresponds to $M \sim 10^{6}M_\odot$ (Sgr A* scale: computed $1.8\times10^{-3}\,g$); for $10^{9}M_\odot$ the correct value is ~$1.8\times10^{-9}\,g$. The intended statement — supermassive holes are gentle at horizon crossing — is correct for $M \gtrsim 10^{6}M_\odot$.

**Corrected takeaway (unchanged in kind):** Earth-surface tides across 1 m are ~$3\times10^{-7}\,g$; at 10 Schwarzschild radii of a solar-mass hole the tidal field is ~$10^{6}\,g$; at the horizon it is ~$10^{9}\,g$ across a human body; at $10^{6}$–$10^{9}M_\odot$ horizon crossing is survivable. Tidal forces — geodesic deviation — remain the invariant measure of curvature.

**Unit check (repeated for the record):** $2GM L/r^3$ has units $(\text{m}^3\text{kg}^{-1}\text{s}^{-2})(\text{kg})(\text{m})/(\text{m}^3) = \text{m s}^{-2}$. ✓ No $c^{-2}$ appears in the SI tidal-acceleration formula.

---

## ERRATUM E2 — Inst-02, Worked Example 2 (GPS gravitational redshift intermediate step)

**Location:** `installments/PHYS-D17-Inst-02.md`, "WORKED EXAMPLE 2 — Gravitational redshift and the Schwarzschild metric".

**Problem:** the displayed intermediate step
$$\frac{\Delta\nu}{\nu} \approx \frac{GM_\oplus}{c^2}\left(\frac{1}{r_e} - \frac{1}{r_o}\right) = \frac{4.435\times10^{-3}}{(6.378\times10^{6})(2.656\times10^{7})} \approx 2.6\times10^{-10}$$
is wrong twice over: the right-hand algebra collapses the difference of reciprocals into a product of radii in the denominator (dimensionally incorrect), and $2.6\times10^{-10}$ is not the value of either expression.

**Correct evaluation:** with $GM_\oplus/c^2 = 4.435\times10^{-3}$ m, $r_e = 6.378\times10^{6}$ m, $r_o = 2.656\times10^{7}$ m:

$$\frac{1}{r_e} - \frac{1}{r_o} = 1.5685\times10^{-7} - 3.7651\times10^{-8} = 1.1920\times10^{-7}\ \text{m}^{-1},$$

$$\frac{\Delta\nu}{\nu} \approx (4.435\times10^{-3})(1.1920\times10^{-7}) = 5.29\times10^{-10}.$$

**Corrected statement:** the gravitational (GR) contribution is $+5.3\times10^{-10}$, i.e. $+45.7$ μs/day; the special-relativistic contribution is $-7.2$ μs/day; net $+38.5$ μs/day — consistent with the values already stated later in the same example and in Inst-07 §7.3.2. Only the intermediate arithmetic line and its printed $2.6\times10^{-10}$ are superseded.

---

## Disposition

- Original installment files preserved unchanged (S4).
- These errata are the authoritative corrections; no other installment content is affected.
- Citation-format normalization (`-crossref` pseudo-keys → removed; single-digit `[D17-Bn]` → `[D17-Bnn]`) was applied mechanically on 2026-11-25 and is recorded in `audit/PHYS-D17_AUDIT.md` §F3 — no scientific content changed.
