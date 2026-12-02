---
title: "PHYS-D34 — ERRATA 01 (dated 2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/installments/PHYS-D34-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
error: "The displayed evaluation gives $T_H \\approx 2.46\\times10^{-7}$ K and $t_{\\rm evap} \\approx 10^{68}$ yr."
correction: "The denominator $8\\pi GMk_B$ was mis-evaluated. For $M = 10\\,M_\\odot = 1.989\\times10^{31}$ kg:"
---
# PHYS-D34 — ERRATA 01 (dated 2026-11-24)

*Per S4 protocol: corrections are recorded here; original installment prose is not silently rewritten. Readers should apply these corrections when consulting the affected installments.*

Audit reference: `audit/PHYS-D34_AUDIT.md` findings A-1–A-10.

---

## E-01.1 — Inst-02, WORKED EXAMPLE 1 (Hawking temperature & evaporation, 10 M☉)

**Error:** The displayed evaluation gives $T_H \approx 2.46\times10^{-7}$ K and $t_{\rm evap} \approx 10^{68}$ yr.

**Correction:** The denominator $8\pi GMk_B$ was mis-evaluated. For $M = 10\,M_\odot = 1.989\times10^{31}$ kg:

$$T_H = \frac{\hbar c^3}{8\pi GMk_B} \approx 6.2\times10^{-9}\ \mathrm{K}$$

(equivalently $6.17\times10^{-8}$ K × $M_\odot/M$). The evaporation timescale is

$$t_{\rm evap} \approx 5120\pi\frac{G^2M^3}{\hbar c^4} \approx 2\times10^{70}\ \mathrm{yr}$$

($\sim 10^{67}$ yr × $(M/M_\odot)^3$). Conclusions unchanged: the hole is far colder than the CMB and effectively eternal.


![PHYS-D34 Black Hole Physics & Relativistic Astrophysics: Hawking temperature vs mass](assets/plots/hawking.png) <!-- asset:PHYS-D34-hawking.png -->
## E-01.2 — Inst-02, WORKED EXAMPLE 2 (Eddington luminosity, 10 M☉)

**Error:** $L_{\rm Edd}$ was computed as $1.26\times10^{31}$ W ($1.26\times10^{38}$ erg/s) — the 1 M☉ value — and $\dot M_{\rm Edd} \approx 2.2\times10^{-8}\,M_\odot$/yr.

**Correction:** For $M = 10\,M_\odot$:

$$L_{\rm Edd} = 1.26\times10^{38}\frac{M}{M_\odot}\ \mathrm{erg\,s^{-1}} = 1.26\times10^{39}\ \mathrm{erg\,s^{-1}} = 1.26\times10^{32}\ \mathrm{W},$$

$$\dot M_{\rm Edd} = \frac{L_{\rm Edd}}{\eta c^2} \approx 1.4\times10^{16}\ \mathrm{kg\,s^{-1}} \approx 2.2\times10^{-7}\ M_\odot\,\mathrm{yr^{-1}}\ (\eta = 0.1).$$

(The quoted $2.2\times10^{-8}\,M_\odot$/yr is correct *per solar mass*; the Salpeter-time conclusion $t_{\rm Sal} \approx 4\times10^7$ yr is unchanged.)

## E-01.3 — Inst-03, WORKED EXAMPLE 2 (Bondi accretion rate, Sgr A*)

**Error:** Displayed result $\dot M_B \approx 4\times10^{18}$ g/s $\approx 6\times10^{-8}\,M_\odot$/yr.

**Correction:** Direct evaluation gives

$$\dot M_B = 4\pi\lambda\frac{G^2M^2\rho_\infty}{c_s^3} \approx 4\times10^{23}\ \mathrm{g\,s^{-1}} \approx 6\times10^{-3}\ M_\odot\,\mathrm{yr^{-1}}$$

for the stated inputs ($M = 4.3\times10^6\,M_\odot$, $\rho_\infty = 10^{-22}$ g/cm³, $c_s = 10^7$ cm/s, $\lambda \approx 1$). With more realistic $c_s \sim 4\times10^7$ cm/s the rate is $\sim 10^{-4}\,M_\odot$/yr — still orders of magnitude above the actual $\sim 10^{-9}\,M_\odot$/yr accretion rate. The "missing accretion" interpretation is unchanged and strengthened.

## E-01.4 — Inst-05, §7.5.3 WORKED EXAMPLE 1 (TDE fallback rate)

**Error:** Peak fallback rate stated as "$\approx 0.02\,M_\odot$/yr — marginally Eddington."

**Correction:** $\dot M_{\rm fb,peak} \sim M_*/t_{\rm fb} \approx 1.2\times10^{30}$ g/s $\approx 2\times10^{4}\,M_\odot$/yr — roughly $10^6$ times the Eddington rate for a $10^6\,M_\odot$ hole ($\dot M_{\rm Edd} \approx 0.022\,M_\odot$/yr). The fallback is strongly super-Eddington, as expected; the observed luminosity is regulated by radiative efficiency and outflows, not by the fallback rate itself.

## E-01.5 — Inst-05, §7.1.2 (tidal radius numbers)

**Error:** For a solar-type star around $10^6\,M_\odot$, $r_t$ stated as $\approx 7\times10^{10}$ cm; for $10\,M_\odot$, stated $\sim 2\times10^{10}$ cm "comparable to the horizon radius."

**Correction:** $r_t = R_*(M/m_*)^{1/3}$:

- $10^6\,M_\odot$: $r_t \approx 100\,R_\odot \approx 7\times10^{12}$ cm — $\approx 24\,r_s$ and $\approx 8\,r_{\rm ISCO}$ (outside both; star disrupted well before horizon crossing).
- $10\,M_\odot$: $r_t \approx 2.2\,R_\odot \approx 1.5\times10^{11}$ cm — $\sim 5\times10^4$ times the horizon radius ($3\times10^6$ cm). The "comparable to horizon" remark is incorrect; the tidal radius remains far outside the horizon for stellar-mass BHs as well.

Inst-05 WE1's computed $r_t = 6.96\times10^{12}$ cm is correct; its phrase "$r_t \approx 7.9\,r_s$" should read "$r_t \approx 7.9\,r_{\rm ISCO}$ (and $\approx 24\,r_s$)."

## E-01.6 — Inst-02 §2.6.3, Inst-07 §8.1.1 and WE1 (Cygnus X-1 mass)

**Error:** The value $21.2\pm2.2\,M_\odot$ is attributed to Orosz et al. (2011) [D34-B100], and Inst-07 WE1 claims the mass-function inputs ($f(M)=0.24\,M_\odot$, $i=27.1°$, $M_*=19.2\,M_\odot$) yield $M_{\rm BH}\approx21\,M_\odot$.

**Correction:** (i) Orosz et al. 2011 (ApJ 742:84) reported $M_{\rm BH} = 14.81\pm1.00\,M_\odot$; the $21.2\pm2.2\,M_\odot$ value derives from Miller-Jones et al. 2021 (Nature Astronomy) using a VLBI parallax distance of 2.22 kpc — a source not currently in the bibliography (gap noted). (ii) Direct evaluation of the mass function with the stated inputs gives $M_{\rm BH}\approx14$–$15\,M_\odot$, consistent with Orosz 2011, not 21.2. The black-hole interpretation ($M_{\rm BH} \gg M_{\rm NS,max}$) is unaffected.

## E-01.7 — Inst-04, WORKED EXAMPLE 2 (BZ jet power)

**Correction:** The estimate $P_{\rm BZ} \sim 8\times10^{48}$ erg/s is an order-of-magnitude scaling exercise with an uncalibrated order-unity coefficient; treat the credible range as $P_{\rm BZ} \sim 10^{45}$–$10^{48}$ erg/s pending GRMHD calibration of $f(a_*)$. The scaling $P \propto a_*^2\Phi_H^2\Omega_H^2$ and the conclusion that BZ can power luminous AGN jets are unchanged.

## E-01.8 — Inst-03, §4.3.4 (Smarr formula)

**Error:** The displayed Smarr-type relation is nonstandard.

**Correction:** For Kerr–Newman black holes the mass formula may be written (geometric units)

$$M^2 = \frac{A}{16\pi}\left(1 + \frac{4\pi J^2}{A^2}\right) + \frac{Q^2}{2} + \frac{\pi Q^4}{A/16\pi}$$

with the irreducible mass $M_{\rm irr} = \sqrt{A/16\pi}$ and $M^2 = M_{\rm irr}^2 + M_{\rm ext}^2$. The Christodoulou/irreducible-mass discussion that follows is correct.

## E-01.9 — Bibliography note

[D34-B85] misspells "Abbott" as "Abbot" in `plan/BIBLIOGRAPHY.md`; cosmetic — correct at Stage-3 bibliography finalization. Miller-Jones et al. 2021 (Cygnus X-1 parallax mass) should be added to the bibliography at the next planning pass.

---

*End of ERRATA-01. No further errata issued at this time; residual flags (word-count shortfall, bibliography gaps) are tracked in 00_metadata.json.*
