---
title: "PHYS-D42 — ERRATA 01 (2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
location: "installments/PHYS-D42-Inst-05.md, §4.14, paragraph beginning \"*Setup.* 1-D Poisson $-u'' = f$\"."
problem: "The text reads \"...$\\lambda_{\\max} \\approx 4N^2/\\pi^2 \\cdot$ ... more precisely for the discrete operator $\\kappa \\approx (2N/\\pi)^2 \\approx (2000/\\pi)^2 \\approx 4.05\\times10^5$.\" — a leftover editing artifact (stray \"· ... more precisely\")."
correction: "The intended statement is: for the second-order FD discretization of $-u''=f$ on $N=1000$ interior nodes ($h = 1/(N+1)$), the extreme eigenvalues satisfy $\\lambda_{\\min} \\approx \\pi^2$ and $\\lambda_{\\max} \\approx 4/h^2 \\approx 4(N+1)^2$, giving $\\kappa \\approx 4N^2/\\pi^2 = (2N/\\pi)^2 \\approx 4.05\\times10^5$. The subsequent bound ($\\sqrt{\\kappa}\\approx636$, factor $0.99686$, $k\\gtrsim4600$) is correct as written."
---
# PHYS-D42 — ERRATA 01 (2026-11-24)

*Per S4 protocol: corrections are recorded here; installment prose is not silently rewritten. Audit reference: audit/PHYS-D42_AUDIT.md findings B-1, B-2, B-3.*

## E-01.1 — Inst-05 §4.14 (Worked Example 4.14) garbled sentence

**Location:** installments/PHYS-D42-Inst-05.md, §4.14, paragraph beginning "*Setup.* 1-D Poisson $-u'' = f$".

**Problem:** The text reads "...$\lambda_{\max} \approx 4N^2/\pi^2 \cdot$ ... more precisely for the discrete operator $\kappa \approx (2N/\pi)^2 \approx (2000/\pi)^2 \approx 4.05\times10^5$." — a leftover editing artifact (stray "· ... more precisely").

**Correction:** The intended statement is: for the second-order FD discretization of $-u''=f$ on $N=1000$ interior nodes ($h = 1/(N+1)$), the extreme eigenvalues satisfy $\lambda_{\min} \approx \pi^2$ and $\lambda_{\max} \approx 4/h^2 \approx 4(N+1)^2$, giving $\kappa \approx 4N^2/\pi^2 = (2N/\pi)^2 \approx 4.05\times10^5$. The subsequent bound ($\sqrt{\kappa}\approx636$, factor $0.99686$, $k\gtrsim4600$) is correct as written.


![PHYS-D42 Computational Physics: Richardson convergence — trapezoid error vs h](assets/plots/convergence.png) <!-- asset:PHYS-D42-convergence.png -->
## E-01.2 — Inst-08 §7.11 effective sample size convention

**Location:** installments/PHYS-D42-Inst-08.md, §7.11, Worked Example 7.11 and surrounding text.

**Problem:** The text states $ESS = N/(1+2\sum_{k=1}^\infty \rho_k)$ and then $ESS \approx N/(2\tau_{int})$. Under the standard convention $\tau_{int} = 1+2\sum_{k\ge1}\rho_k$, one has $ESS = N/\tau_{int}$, not $N/(2\tau_{int})$. The factor 1/2 arises only under an alternative definition of the integrated autocorrelation time.

**Correction:** Read $ESS \approx N/(2\tau_{int})$ as $ESS \approx N/\tau_{int}^{*}$ where $\tau_{int}^{*} = 2\tau_{int}$ is twice the standard integrated autocorrelation time — i.e., the example's quoted $\tau_{int}=5$ should be interpreted as $\tau_{int}^{*}=10$ in standard notation, giving $ESS = 10^5/10 = 10^4$ either way. The numerical result is unchanged; only the naming convention needed clarification. For consistency with Binder & Heermann [D42-B92], use $ESS = N/\tau_{int}$ with $\tau_{int} = 1+2\sum\rho_k$ in future revisions.

## E-01.3 — Inst-05 §4.10 lattice-unit viscosity formula

**Location:** installments/PHYS-D42-Inst-05.md, §4.10, equation $\nu = c_s^2(\tau-\tfrac12)\Delta t$.

**Problem:** The formula is written in mixed units. In lattice units ($\Delta x = \Delta t = 1$, $c_s^2 = 1/3$) it reduces to $\nu_{lat} = (\tau-\tfrac12)/3$; in physical units the correct expression is $\nu = c_s^2(\tau-\tfrac12)\Delta t$ with $c_s = \Delta x/(\sqrt{3}\,\Delta t)$, i.e. $\nu = \frac{\Delta x^2}{3\Delta t}(\tau-\tfrac12)$.

**Correction:** Both forms are consistent; readers should note that $c_s^2$ carries units of (length/time)² and the physical viscosity follows from the lattice-unit mapping of §4.10. No numerical content affected.

## Disposition of remaining audit findings

- **C-1/C-2 (word-count shortfall, uneven depth):** WAIVED with justification — all TOC sections are covered; compression documented in 00_metadata.json `target_words_note` and `known_limitations`. Expansion is a future revision, not a correctness defect.
- **D-1 (bibliography gaps):** DEFERRED — ~40 primary sources flagged in Inst-05–13 continuity records and audit §D-1/§15.2; to be added to plan/BIBLIOGRAPHY.md in a dedicated bibliography revision (requires verification of each entry's bibliographic data).
- **E-3 (Part 15 annotated bibliography):** DEFERRED with D-1.
- **B-4 note:** No other mathematical errors were found in the audit's worked-example verification.
