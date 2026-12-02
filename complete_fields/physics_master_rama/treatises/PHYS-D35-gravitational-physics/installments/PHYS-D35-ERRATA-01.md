---
title: "PHYS-D35 — ERRATA 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Issued after:** `audit/PHYS-D35_AUDIT.md` · **Protocol:** S4 — corrections recorded as errata; original installment prose is not silently rewritten."
---
# PHYS-D35 — ERRATA 01

**Date:** 2026-11-24 · **Issued after:** `audit/PHYS-D35_AUDIT.md` · **Protocol:** S4 — corrections recorded as errata; original installment prose is not silently rewritten.

This erratum records corrections to numerical results in worked examples. All three are confined to displayed/intermediate arithmetic; the surrounding qualitative conclusions are unaffected. Readers should apply these corrections when citing the examples.

---

## E-01 — Inst-08, Worked Example 8.1 (MAJOR)

**Location:** `installments/PHYS-D35-Inst-08.md`, §3.11.1 Worked Example 8.1.

**Problem:** The final displayed result $h(100\,\mathrm{Hz}) \approx 8.6\times10^{-22}$ is wrong by a factor of 10. The intermediate values are correct: numerator $8.5\times10^{35}$, denominator $9.94\times10^{57}$, ratio $\approx 8.6\times10^{-23}$.

**Corrected result:** $h(100\,\mathrm{Hz}) \approx 8.6\times10^{-23}$ (dimensionless strain, leading-order quadrupole estimate for GW170817 at $D_L = 40$ Mpc, $\mathcal{M}_c = 1.188\,M_\odot$, face-on).

**Impact:** The standard-siren argument and the derived $H_0 \approx 73$ km/s/Mpc are unaffected (they use $D_L$ and $z$, not the strain value). The corrected strain is still consistent with the observed SNR ~32 given the detector noise floor.

**Verification:** Direct recomputation of the example's own formula; confirmed in audit §A-1.

---


![PHYS-D35 Gravitational Physics and Gravitational Waves: Gravitational time dilation & effective potential](assets/plots/grav_potential.png) <!-- asset:PHYS-D35-grav_potential.png -->
## E-02 — Inst-30, Worked Example 10.5 (MAJOR)

**Location:** `installments/PHYS-D35-Inst-30.md`, §10.14.1 Worked Example 10.5.

**Problem:** The displayed number of GW cycles $N \sim 1.3\times10^{8}$ for a 4-year LISA EMRI observation is high by three orders of magnitude. With $f \sim 10^{-3}$ Hz (mHz band) and $T \approx 4\times365\times86400 \approx 1.26\times10^{8}$ s, $N = fT \approx 1.3\times10^{5}$.

**Corrected result:** $N \sim 10^{5}$ cycles in band for a canonical EMRI (order $10^4$–$10^6$ depending on mass ratio, spin, and eccentricity; the exact count requires the adiabatic waveform).

**Impact:** The conclusion — that EMRIs are precision probes of SMBH spacetimes because of their long duration and many cycles — is unchanged and in fact better supported by the corrected (still large) cycle count.

**Verification:** $N = fT$ dimensional check; confirmed in audit §A-2.

---

## E-03 — Inst-22, Worked Example 8.3 (MODERATE)

**Location:** `installments/PHYS-D35-Inst-22.md`, §8.6.1 Worked Example 8.3.

**Problem:** The intermediate Peters-formula arithmetic is incorrect: the displayed $da/dt \approx -2.48\times10^{-7}$ m/s and the derived intermediate $\dot P_b \approx -169\,\mu$s/yr do not follow from the stated inputs. A correct orbit-averaged evaluation gives $da/dt \approx -1.1\times10^{-7}$ m/s and $\dot P_b \approx -75\,\mu$s/yr (before the small kinematic correction), matching the observed $-76.1\,\mu$s/yr quoted in the example.

**Corrected result:** $\dot P_b^{\rm GR} \approx -75$ to $-76\,\mu$s/yr; observed $-75.4^{+0.4}_{-0.5}\,\mu$s/yr after kinematic correction [Level A].

**Impact:** The example's conclusion (first indirect GW detection confirmed to ~0.3%) is correct; only the intermediate steps should be disregarded or recomputed with the full eccentricity-weighted Peters integrals.

**Verification:** Recomputed Peters $\langle da/dt\rangle$, $\langle de/dt\rangle$ with $m_1=m_2=1.4\,M_\odot$, $a \approx 1.94\times10^9$ m, $e = 0.617$; confirmed in audit §A-3.

---

## E-04 — Phantom subsection labels (MINOR)

**Locations:** `installments/PHYS-D35-Inst-20.md` header claims "Part 7 §7.12–7.14" (TOC ends at §7.13.2); `installments/PHYS-D35-Inst-26.md` contents reference "§9.9–9.10" (TOC Part 9 ends at §9.8.2).

**Correction:** Read §7.14 as a label for the GW-cosmology material actually covering TOC §7.13; read §9.9–9.10 as covering TOC §9.8.1–9.8.2. No content is missing; only the labels over-reach the TOC numbering.

**Verification:** Cross-checked against `plan/TOC_AND_ALLOCATION.md` Part 7 and Part 9 section lists.
