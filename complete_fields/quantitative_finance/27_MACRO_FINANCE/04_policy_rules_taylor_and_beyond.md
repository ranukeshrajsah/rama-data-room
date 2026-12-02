---
title: "04 — Taylor Rules and Monetary Policy Reaction Functions"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/04_policy_rules_taylor_and_beyond.md
document_type: document
last_reviewed: 2026-11-30
---
# 04 — Taylor Rules and Monetary Policy Reaction Functions

## 4.1 The Original Taylor Rule

John Taylor (1993) proposed a simple feedback rule for the federal funds rate:

$$i_t = r^* + \pi_t + 0.5(\pi_t - \pi^*) + 0.5(y_t - y^*),$$

where $i_t$ is the nominal funds rate, $r^*$ the equilibrium real rate, $\pi_t$ inflation, and $y_t - y^*$ the output gap. The coefficients (0.5, 0.5) imply the Fed raises rates more than one-for-one with inflation — the **Taylor principle** ($\phi_\pi > 1$) that guarantees determinacy.

In deviation form around a steady state:

$$\hat i_t = \phi_\pi \hat \pi_t + \phi_y \hat y_t + \varepsilon_t^R.$$


## 4.2 Why $\phi_\pi > 1$ Matters: The Determinacy Condition

Consider the simplest NK model with the IS equation $y_t = \mathbb{E}_t y_{t+1} - \sigma^{-1}(i_t - \mathbb{E}_t\pi_{t+1} - r^*)$ and Phillips curve $\pi_t = \beta \mathbb{E}_t \pi_{t+1} + \kappa y_t$. With the rule $i_t = \phi_\pi \pi_t + \phi_y y_t$, the system has a unique stable equilibrium iff:

$$\phi_\pi + \frac{1-\beta}{\kappa}\phi_y > 1 \quad \text{(Taylor principle generalization)}.$$

With $\phi_y = 0$, this reduces to $\phi_\pi > 1$. If the central bank responds insufficiently to inflation ($\phi_\pi < 1$), the real rate **falls** when inflation rises, fueling further inflation — the equilibrium becomes indeterminate or explosive. This is the formal reason the Volcker disinflation (1979–82) was necessary: the Fed had been chasing output with $\phi_\pi < 1$.

## 4.3 Estimated Taylor Rules: The Empirical Record

Central-bank behavior has been estimated via regression on real-time or revised data:

$$i_t = \alpha + \phi_\pi \pi_t + \phi_y y_t + \gamma i_{t-1} + \varepsilon_t.$$

Findings (Clarida–Gali–Gertler 1999; Lubik–Schorfheide 2007):

- **Pre-1979 Fed:** $\phi_\pi \approx 0.5$–$0.8$, $\phi_y$ small — consistent with accommodation of inflation.
- **Volcker–Greenspan era (1983–2007):** $\phi_\pi \approx 1.5$–$2.0$, $\phi_y \approx 0.5$ — the "Great Moderation" reaction function.
- **Post-2008:** the ZLB binds; the rule is supplemented by QE and forward guidance (see file 12).
- **Interest-rate smoothing:** the lagged rate coefficient $\gamma \approx 0.7$–$0.9$ — central banks move gradually to avoid market disruption.

## 4.4 Beyond the Taylor Rule: Variants and Extensions

### 4.4.1 Inertial and optimal rules

The **inertial Taylor rule** includes smoothing: $i_t = \rho i_{t-1} + (1-\rho)(\phi_\pi \pi_t + \phi_y y_t)$. This reduces instrument volatility but slows response to shocks.

The **optimal policy rule** (Woodford 2003; Clarida–Galí–Gertler 1999) is derived from a central bank loss function:

$$\mathcal{L} = \mathbb{E}_0 \sum_t \beta^t \left[ \pi_t^2 + \lambda_y y_t^2 + \lambda_i (i_t - i_{t-1})^2 \right].$$

The optimal rule is history-dependent: the central bank responds to the **present value of expected future shocks**, not just current variables. This explains why actual policy often looks like a Taylor rule plus a "commitment" term — e.g., the Fed kept rates low after 2008 partly because of commitment to future stimulus (Odyssean forward guidance).

### 4.4.2 Rules with financial variables

Post-2008, many central banks adopted **lean-against-the-wind** or **lean-against-credit** rules that respond to credit growth or asset prices:

$$i_t = \phi_\pi \pi_t + \phi_y y_t + \phi_c \Delta \text{credit}_t + \phi_a \Delta \text{asset price}_t.$$

Empirical support is mixed: adding asset prices to the Taylor rule improves fit for the Fed and ECB but not always for inflation control. The debate is whether central banks *should* lean against asset bubbles (Bernanke–Gertler 1999 argued they should not "pop" bubbles but should mitigate; others argue preemptive tightening is needed).

### 4.4.3 Exchange-rate-augmented rules

For open economies, the rule includes the exchange rate or the output gap net of external demand:

$$i_t = \phi_\pi \pi_t + \phi_y y_t + \phi_e \Delta e_t.$$

Lahiri–Vegh (2003) show that for a small open economy with a currency peg or managed float, responding to the exchange rate can improve stability; for a free float, the exchange rate is a sufficient statistic for external conditions and need not be targeted separately.

## 4.5 The Zero Lower Bound and the Effective Lower Bound

When the nominal rate hits zero (or slightly negative, the effective lower bound, ELB), the Taylor rule cannot be followed. Three responses:

1. **Fiscal policy:** government spending to fill the demand gap (see file 06).
2. **QE:** balance-sheet expansion to lower long rates (see file 12).
3. **Forward guidance:** promise to keep rates low longer, lowering expected future rates (Odyssean).

The **shadow rate** (Wu–Xia 2016; Krippner 2013) extends the Taylor rule below zero by extracting the "shadow" policy rate from the yield curve — e.g., the Fed's shadow rate was deeply negative (~−3%) during 2009–2015 even though the funds rate was 0–0.25%.

## 4.6 Taylor Rules Across Central Banks

| Central Bank | Rule | Inflation target | Output measure | Notes |
|---|---|---|---|---|
| Fed | Modified Taylor (Yellen 2012 speech) | 2% PCE | Unemployment gap (Okun) | Dual mandate; symmetric-ish |
| ECB | Two-pillar (strategy 2020) | 2% HICP | Output gap + monetary analysis | Not a strict rule; judgment |
| BoE | Flexible inflation targeting | 2% CPI | Output gap | MPC votes; no fixed rule |
| BoJ | QQE + yield curve control | 2% CPI | Output gap | Negative rates + YCC since 2016 |
| RBA | Inflation targeting | 2–3% CPI | Output gap | Cash rate; quarterly SMP |

The **ECB's 2020 strategy review** explicitly adopted a symmetric 2% inflation target and emphasized that the policy rate is the primary tool, with QE only when rates are at the ELB.

## 4.7 Worked Example: Fitting a Taylor Rule to Synthetic Data

Suppose we have quarterly data on the federal funds rate, CPI inflation, and the output gap. Regression:

$$i_t = \alpha + \phi_\pi \pi_{t-1} + \phi_y y_{t-1} + \gamma i_{t-1} + \varepsilon_t.$$

**Results (illustrative, US 1983–2007):**
- $\alpha = 1.2$, $\phi_\pi = 1.6$ (se 0.3), $\phi_y = 0.4$ (se 0.15), $\gamma = 0.75$ (se 0.08), $R^2 = 0.85$.

Interpretation: the Fed responds strongly to inflation, moderately to the output gap, and smooths rates heavily. The **implied steady-state rate** is $\bar i = \alpha/(1-\gamma) + \phi_\pi \bar\pi/(1-\gamma) + ...$ — solve for the equilibrium.

**Diagnostic:** plot $\hat i_t = i_t - i_{t-1}$ against the "Taylor gap" $\phi_\pi(\pi_t - \pi^*) + \phi_y(y_t - y^*)$ — deviations indicate periods when the Fed deviated from its rule (e.g., 1998 LTCM, 2001 dot-com, 2008 crisis).

## 4.8 Policy Rules in DSGE Models

In a New Keynesian DSGE, the Taylor rule closes the model. The **Taylor principle** ($\phi_\pi > 1$) is necessary for determinacy. The **optimal rule** from the central bank's loss function is:

$$i_t = r^* + \pi_t + \frac{1-\beta}{\kappa}\pi_t + \frac{\lambda_y}{\kappa}\lambda_y y_t + \text{commitment terms},$$

which simplifies to $i_t = r^* + \phi_\pi \pi_t + \phi_y y_t$ with $\phi_\pi > 1$, $\phi_y > 0$. The **weight on output gap** depends on the relative aversion to inflation vs. output volatility in the loss function.

## 4.9 Limitations and Criticisms

1. **Real-time data problem:** output gaps and inflation are revised; rules estimated on revised data may not describe policy at the time (Orphanides 2001).
2. **Financial stability omitted:** Taylor rules ignore credit and asset-price dynamics; post-2008, macroprudential policy is separate (file 13).
3. **Time-varying parameters:** the Great Moderation, ZLB, and QE era all broke the stable-reaction-function assumption.
4. **Strategic ambiguity:** central banks may deliberately deviate from announced rules to preserve flexibility — the "opportunistic disinflation" hypothesis.

## 4.10 Practical Quant Applications

- **Fed funds futures** imply the market's expected policy path; compare to Taylor-rule prescriptions to identify **policy divergence** — a key input for rates trading.
- **Shadow rate** (Wu–Xia) for the ZLB era: extract from the yield curve to gauge the stance when the funds rate is pinned.
- **Event studies:** measure market reactions to FOMC statements relative to Taylor-rule predictions; deviations signal forward guidance or reaction-function shifts.
- **Cross-country:** compare estimated Taylor coefficients across central banks to identify **policy synchronization** for FX carry and rates relative value.

## 4.11 References

- Taylor, J. B. (1993), "Discretion Versus Policy Rules in Practice," *Carnegie-Rochester Conference Series* 39.
- Clarida, R., Galí, J., and Gertler, M. (1999), "The Science of Monetary Policy," *JME* 44(2).
- Lubik, T. A. and Schorfheide, F. (2007), "Monetary Policy and Stock Market Boom/Bust Cycles," *Review of Economic Studies* 74(1).
- Orphanides, A. (2001), "Monetary Policy Rules Based on Real-Time Data," *AER* 91(4).
- Woodford, M. (2003), *Interest and Prices*, Princeton UP.
- Wu, J. C. and Xia, F. D. (2016), "Measuring the Macroeconomic Impact of Monetary Policy at the Zero Lower Bound," *Journal of Money, Credit and Banking* 48(2).
