---
title: "03. Unilateral vs. Bilateral CVA: Default Ordering and the First-to-Default Problem"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/03_unilateral_vs_bilateral_cva.md
document_type: document
last_reviewed: 2026-11-30
subtlety: "after our default, the counterparty becomes a creditor of our estate. If $V>0$ (they owe us), they still owe our estate in full — we recover $V$ through the estate. If $V<0$ (we owe them), they have a claim of $|V|$ on our estate and recover $R_B |V|$ — we save $\\mathrm{LGD}_B |V|$. This is exactly the DVA term."
---
# 03. Unilateral vs. Bilateral CVA: Default Ordering and the First-to-Default Problem

## 3.1 Introduction

Unilateral CVA treats the counterparty as the only party that can default. Bilateral CVA (or "bilateral counterparty risk") recognizes that *we* can default first, which changes both the magnitude and the sign structure of the adjustment. The distinction is not academic: for dealers with weak own credit, bilateral DVA can be a large fraction of gross CVA, and the correct treatment materially affects pricing, capital, and hedge ratios. This chapter develops the bilateral framework, the first-to-default allocation, and the numerical implementation.

**Canonical references.** Gregory, *Counterparty Credit Risk*; Brigo & Masetti (2005) on bilateral counterparty risk; Burgard & Kjaer (2011); Gregory & Spitznagel on XVA; BCBS *Application of Basel II to trading activities* (2009).

## 3.2 The Bilateral Loss Structure

Consider a netting set with value $V(t)$ to us (positive = counterparty owes us). At any time, the close-out amount under the ISDA Master Agreement is the *net* MTM. Two default events matter:

- $\tau_C$: counterparty default.
- $\tau_B$: our (bank's) default.

Whichever occurs first determines who is the "survivor" computing the close-out claim.

### 3.2.1 Case analysis

**Case 1: counterparty defaults first ($\tau_C < \tau_B$).**
We compute the net value $V(\tau_C)$. If $V>0$, the counterparty owes us; we recover $R_C \cdot V$ and lose $\mathrm{LGD}_C \cdot V$ — a CVA loss. If $V<0$, we owe the counterparty's estate the full amount (our claim is a liability, not an asset). **No gain from our own default in this branch**, because the counterparty's estate is owed in full by us (subject to our own recovery mechanics, but the trade close-out is at par).

**Case 2: we default first ($\tau_B < \tau_C$).**
Our estate computes the net value $V(\tau_B)$ from *our* perspective — equivalently $-V$ from the counterparty's. If $V<0$ (we owe), our creditors recover only $R_B$ of the claim, so we effectively pay $R_B \cdot |V|$ instead of $|V|$ — a **DVA gain** of $\mathrm{LGD}_B \cdot |V|$. If $V>0$, the counterparty owes our estate; we recover $R_C \cdot V$ if they also default, but in this branch $\tau_B < \tau_C$ so the counterparty is alive and must pay in full — we receive $V$ (no loss, because our own default doesn't impair *their* obligation... but see below).

**Subtlety:** after our default, the counterparty becomes a creditor of our estate. If $V>0$ (they owe us), they still owe our estate in full — we recover $V$ through the estate. If $V<0$ (we owe them), they have a claim of $|V|$ on our estate and recover $R_B |V|$ — we save $\mathrm{LGD}_B |V|$. This is exactly the DVA term.

### 3.2.2 The bilateral adjustment formula

Define, for each time $u$, the expected exposure *conditional on who defaults first*. The standard bilateral CVA–DVA formula (Brigo & Masetti 2005; Gregory) is

$$
\mathrm{Bilateral\ XVA} = \mathrm{LGD}_C \int_t^T \mathbb{E}\!\left[ D(t,u)\, \max(V(u),0)\, \mathbf{1}_{\{\tau_C < \tau_B,\ \tau_C \in du\}} \right] - \mathrm{LGD}_B \int_t^T \mathbb{E}\!\left[ D(t,u)\, \max(-V(u),0)\, \mathbf{1}_{\{\tau_B < \tau_C,\ \tau_B \in du\}} \right].
$$

The first term is CVA (counterparty defaults first while we are owed); the second is DVA (we default first while we owe). Note the asymmetry: CVA applies to $\max(V,0)$, DVA to $\max(-V,0)$, and each is gated by the *first-default* indicator.

### 3.3 Unilateral CVA as a Special Case

Unilateral CVA assumes $\tau_B = \infty$ (we never default), so $\mathbf{1}_{\{\tau_C < \tau_B\}} = 1$ always and

$$
\mathrm{CVA}_{\text{unilat}} = \mathrm{LGD}_C \sum_i \mathbb{E}[D(t,t_i)\,\max(V(t_i),0)]\, (Q_C(t_{i-1}) - Q_C(t_i)).
$$

Unilateral CVA **overstates** bilateral CVA when our own default probability is non-negligible: in the paths where we default first, the counterparty's default no longer creates a loss for us (our estate handles the close-out), so those CVA contributions are removed. Conversely, bilateral DVA is a *gain* that partially offsets CVA.

**Quantitative example.** Using the 5Y swap from Chapter 09.02: counterparty LGD 60%, own LGD 60%, both hazard ~2%/yr. Unilateral CVA ≈ $247$k. Bilateral CVA is lower because in ~2%/yr of paths we default first and truncate the counterparty's exposure window; bilateral DVA ≈ $132$k offsets further. Net bilateral XVA ≈ $247 \times (\text{first-default haircut} \approx 0.85) - 132 \approx 78$k — roughly **one-third** of the unilateral charge. The haircut depends on the ratio of default intensities: when $\lambda_B \gg \lambda_C$, nearly all first-defaults are ours and bilateral CVA collapses toward zero while DVA dominates.

### 3.4 Simulation Implementation

### 3.4.1 Default time sampling

For each counterparty and each simulation path, sample default times $\tau_C$ and $\tau_B$ independently from their survival curves (or correlated, see §3.5). In practice:

1. Build the exposure profile $V(t_i)$ along each market path.
2. Sample $\tau_C \sim$ counterparty default distribution, $\tau_B \sim$ own default distribution.
3. If $\tau_C < \tau_B$ and $\tau_C \le T$: CVA contribution $= \mathrm{LGD}_C \cdot D(0,\tau_C)\cdot \max(V(\tau_C),0)$.
4. If $\tau_B < \tau_C$ and $\tau_B \le T$: DVA contribution $= -\mathrm{LGD}_B \cdot D(0,\tau_B)\cdot \max(-V(\tau_B),0)$.
5. Average over paths.

Because default times and market factors can be correlated (wrong-way risk, Chapter 09.08), joint simulation is required for full generality. The standard simplification samples defaults independently and applies a wrong-way multiplier afterward.

### 3.4.2 The "first-to-default" exposure profiles

A useful computational device is to compute *two* exposure profiles:

- $\mathrm{EE}^{C \text{ first}}(u)$: expected exposure given counterparty defaults first — used in the CVA term.
- $\mathrm{EE}^{B \text{ first}}(u)$: expected *negative* exposure given we default first — used in the DVA term.

These differ from the unconditional EE because conditioning on first-default changes the market-factor distribution (if defaults correlate with market moves). In the independent-default approximation, the profiles reduce to the standard EE and ENE (expected negative exposure), and the first-default indicators reduce to survival-probability ratios:

$$
\mathbb{P}(\tau_C \in du,\ \tau_C < \tau_B) \approx \frac{\lambda_C(u) Q_C(u) Q_B(u)}{\lambda_C(u) + \lambda_B(u)}\, du
$$

for small $du$, where $\lambda$ are the default intensities. This "competing risks" weighting is the analytic shortcut most desk implementations use.

### 3.5 Correlation Between Defaults

Independent default sampling ignores the empirical correlation between a counterparty's credit and our own (both deteriorate in crises; both improve in booms). The BCBS and industry practice allow for a **default correlation** $\rho_{CB}$, typically 20–40% for investment-grade pairs, higher in stress. Implementation options:

1. **Gaussian copula on default times**: map uniform $U_C, U_B$ to a bivariate normal with correlation $\rho_{CB}$, then invert the survival curves.
2. **Intensity correlation**: model $\lambda_C, \lambda_B$ as correlated diffusions (e.g., both loading on a common credit factor).
3. **Wrong-way adjustment**: apply a multiplier to CVA for the correlation between counterparty credit and exposure — distinct from default-default correlation.

Higher $\rho_{CB}$ *increases* bilateral XVA magnitude? No — it has an ambiguous effect: higher default correlation increases the probability that *both* default near each other, which increases CVA (counterparty default while we are alive and owed) but also increases the chance we default first (DVA). Net effect is second-order; most desks keep $\rho_{CB}$ modest and focus on wrong-way risk (exposure-credit correlation), which is first-order.

### 3.6 Regulatory Treatment

Basel III's CVA capital framework (FRTB-CVA) uses a standardized or basic approach that is effectively **unilateral**: it charges CVA risk on the counterparty's credit spread without netting DVA benefits in the same way. This creates a regulatory asymmetry — the *economic* bilateral price may show a small net XVA while the *capital* charge is on gross CVA. Desks therefore manage two numbers: the bilateral economic XVA (for pricing/P&L) and the regulatory CVA capital (for RWA). Chapter 09.09 details the capital side.

## 3.7 Summary

- **Unilateral CVA** = expected loss from counterparty default, ignoring our own default.
- **Bilateral CVA/DVA** = first-to-default allocation: CVA applies when the counterparty defaults first and we are owed; DVA when we default first and we owe.
- Bilateral CVA < unilateral CVA (truncation effect); DVA offsets further.
- Implementation: sample $\tau_C, \tau_B$ per path, apply first-default indicator, discount at OIS (or CSA rate), average.
- The competing-risks weighting $\lambda_C Q_C Q_B/(\lambda_C+\lambda_B)$ is the standard analytic shortcut.
- Regulatory capital uses a unilateral-ish CVA charge — a persistent economic-vs-regulatory gap.
