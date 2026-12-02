---
title: "03. Duration, Convexity, DV01, and Key-Rate Duration"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/03_duration_convexity_and_key_rate_risk.md
document_type: document
last_reviewed: 2026-11-30
sign_convention: "long bond positions have positive DV01; receive-fixed swaps have positive DV01 (gain when rates fall); pay-fixed swaps negative."
---
# 03. Duration, Convexity, DV01, and Key-Rate Duration

## 3.1 Introduction

Duration and convexity are the first- and second-order sensitivities of bond prices to yield changes; they are the lingua franca of fixed-income risk management, ALM, and hedging. This chapter develops Macaulay, modified, and effective duration; dollar duration and DV01; convexity and its measurement; key-rate duration as a curve-shape sensitivity; portfolio immunization theory (detailed further in Chapter 07.08); and the practical issues—pull to par, coupon effects, key-rate bucketing—that separate textbook formulas from production risk systems.

**Canonical references.** Fabozzi, *Bond Markets, Analysis, and Strategies*; Tuckman & Serrat, Ch. 3; Hull, Ch. 4; Brigo & Mercurio, Ch. 2; de Smith et al., *ADIA Laboratory* notes on duration.

## 3.2 Macaulay and Modified Duration

Consider a bond with cash flows $CF_i$ at times $t_i$ and yield $y$ (continuously compounded for exposition). Price

$$P(y) = \sum_i CF_i\, e^{-y t_i}.$$

Macaulay duration is the yield-weighted average time of cash flows:

$$D_{Mac} = \frac{\sum_i t_i\, CF_i\, e^{-y t_i}}{P} = -\frac{1}{P}\frac{\partial P}{\partial y}\cdot\frac{1}{1}.$$

Modified duration is the elasticity of price with respect to yield:

$$D_{mod} = -\frac{1}{P}\frac{\partial P}{\partial y} = D_{Mac}$$

under continuous compounding; under periodic compounding with frequency $m$,

$$D_{mod} = \frac{D_{Mac}}{1 + y/m}.$$

For a zero-coupon bond, $D_{Mac} = T$ exactly; for a coupon bond, $D_{Mac}$ is a weighted average of cash-flow times strictly less than maturity. For a perpetuity, $D_{mod} = 1/y$ (continuous).

**Interpretation.** Modified duration approximates the percentage price change per unit change in yield:

$$\frac{\Delta P}{P} \approx -D_{mod}\,\Delta y.$$

A 10-year Treasury with $D_{mod}\approx 8.5$ loses ~0.85% of value per 100 bp yield rise.

## 3.3 Dollar Duration, DV01, and DVBP

Absolute (dollar) duration is

$$DV_{\$} = -\frac{\partial P}{\partial y} = D_{mod}\cdot P,$$

the change in price (per 1.00 yield, i.e., 10,000 bp) per unit yield. In market practice, **DV01** (dollar value of a basis point) is

$$DV01 = -\frac{\partial P}{\partial y}\times 10^{-4} = \frac{D_{mod} P}{10{,}000} \quad\text{(for }P\text{ per unit notional).}$$

Conventions: DV01 quoted per $1 million notional is $100\times DV01_{per\,unit}$; "PVBP" (price value of a basis point) is the bond-market synonym. For a 10y 4% semi-annual bond at par, $D_{mod}\approx 8.4$, $P=100$ → DV01 $\approx 0.084$ per 100 face, i.e., $840 per $1mm notional per bp.

**Sign convention:** long bond positions have positive DV01; receive-fixed swaps have positive DV01 (gain when rates fall); pay-fixed swaps negative.

## 3.4 Convexity

The second-order term:

$$C = \frac{1}{P}\frac{\partial^2 P}{\partial y^2} = \frac{\sum_i t_i^2 CF_i e^{-y t_i}}{P} \quad\text{(continuous compounding).}$$

Under periodic compounding with frequency $m$:

$$C = \frac{1}{P(1+y/m)^2}\sum_i t_i(t_i + 1/m) CF_i (1+y/m)^{-m t_i}.$$

The price-change approximation:

$$\Delta P \approx -D_{mod} P\,\Delta y + \tfrac12 C P\,(\Delta y)^2.$$

Convexity is always positive for vanilla bonds and increases with maturity and decreases with coupon (zero-coupon bonds have maximal convexity for given duration). The practical use: for large yield moves, duration alone misprices; adding convexity corrects. A 30y zero has $C\approx T^2$ — enormous convexity, which is why long-end receivers outperform in rallies.

**Worked example.** Bond: $P=100$, $D_{mod}=7$, $C=80$ (in units of $1/y^2$). Yield rises 200 bp:

- Duration-only: $\Delta P \approx -7\times100\times0.02 = -14.00$
- With convexity: $-14.00 + 0.5\times80\times100\times0.0004 = -14.00 + 1.60 = -12.40$.

The bond loses less than duration predicts—positive convexity cushions losses in selloffs and amplifies gains in rallies. A callable bond can have *negative* convexity at low rates (option dominates), which Chapter 07.06 develops.

## 3.5 Effective Duration and Convexity

For bonds with embedded options, cash flows depend on rates, so analytic duration fails. **Effective duration** uses bumped prices:

$$D_{eff} = \frac{P(y_{down}) - P(y_{up})}{2\,P_0\,\Delta y}, \qquad C_{eff} = \frac{P(y_{down}) + P(y_{up}) - 2P_0}{P_0\,(\Delta y)^2},$$

with $y_{up/down} = y_0 \pm \Delta y$ (typically ±25 or ±100 bp) or, better, parallel shifts of the whole curve with full repricing (bumping each market rate and re-bootstrapping). Effective duration captures both cash-flow and discount-rate sensitivity and is the standard for MBS and callable bonds.

## 3.6 Key-Rate Duration (KRD)

A parallel shift is a crude risk measure: real curves move non-uniformly (steepeners, butterflies). Key-rate duration decomposes price sensitivity by vertex:

$$\Delta P \approx -\sum_{k=1}^{K} KRD_k\, P\, \Delta y_k,$$

where $\Delta y_k$ is a shift of the zero rate at key maturity $T_k$ (e.g., 2Y, 5Y, 10Y, 30Y), localized by interpolation. Two implementation choices:

1. **Bump-and-revalue on the zero curve**: shift $r(T_k)$ by $\pm1$bp, hold other zero rates fixed, re-interpolate, reprice. This creates localized forward-rate disturbances between adjacent key rates.
2. **Bump market quotes and re-bootstrap**: shift the swap rate or bond yield at vertex $k$, rebuild the entire curve. More realistic but slower and mixes effects.

Standard key-rate tenors for USD: 3M, 6M, 1Y, 2Y, 3Y, 5Y, 7Y, 10Y, 20Y, 30Y (10 buckets). Sum of KRDs ≈ modified duration (not exactly, due to interpolation overlap).

**Hedge construction:** to immunize a portfolio against a specific curve move (e.g., 10Y rally), compute KRD vector and hold offsetting positions (futures, swaps) whose KRDs cancel the exposure. KRD bucketing is the backbone of desk-level IR risk management and of LDI (liability-driven investment) for pension funds.

## 3.7 Portfolio Duration and Convexity

For a portfolio of positions $j$ with values $V_j$ and durations $D_j$:

$$D_{port} = \frac{\sum_j V_j D_j}{\sum_j V_j}, \qquad C_{port} = \frac{\sum_j V_j C_j}{\sum_j V_j}.$$

Cash positions (duration 0) dilute duration; derivatives contribute duration via DV01. A receive-fixed swap's duration is its PVBP-equivalent: the swap's DV01 divided by notional. Portfolio KRD is the weighted sum of position KRDs—this is what risk systems aggregate daily.

**Worked example.** Portfolio: $\$50$mm 10Y Treasury ($D_{mod}=8.5$, DV01 $=42{,}500$/bp... check: DV01 per $1mm $ = $8.5\times10^{-4}\times1{,}000{,}000/100$? Let's compute cleanly: per $100 face, DV01 $= D_{mod}\times P \times 10^{-4} = 8.5\times100\times10^{-4}=0.085$. For $\$50$mm face = 500,000 units of $100 → DV01 $= 500{,}000\times0.085 = \$42{,}500$ per bp. Plus pay-fixed 10Y swap DV01 $-\$38{,}000$/bp. Net DV01 $+\$4{,}500$/bp, net duration ≈ $0.53$yr on the bond leg. A 25bp rally gains ≈ $\$4{,}500\times25 = \$112{,}500$ (plus convexity corrections).

## 3.8 Pull to Par and the Coupon Effect

As a bond approaches maturity, its duration declines toward zero and its price converges to par (assuming no default): duration falls roughly linearly with time for a ZCB ($D_{mod}=T$) and faster for coupon bonds because cash-flow weights shift toward principal. This "pull to par" means:

- Rolled-down positions earn rolldown return: if curve is upward sloping, a bond's yield falls as it ages into lower-duration buckets.
- Duration matching for immunization must be rebalanced periodically (Chapter 07.08).
- Convexity of coupon bonds is lower than ZCBs of same maturity because cash flows are earlier.

## 3.9 Duration of Other Instruments

- **FRN**: duration ≈ time to next reset (days); price ≈ par at reset.
- **Interest-rate swap**: fixed leg is a bond; floating leg duration ≈ reset frequency. Par swap duration $\approx$ duration of fixed leg minus floating leg ≈ several years for 10Y swap (~7.5).
- **Futures**: CTD-based DV01 (Chapter 07.08 covers bond futures briefly); conversion-factor adjusted.
- **Swaptions**: delta-equivalent duration via effective duration bumping.

## 3.10 Limitations and Second-Order Issues

1. **Non-parallel moves**: addressed by KRD.
2. **Volatility risk**: effective duration assumes a fixed bump size; for large moves or near option boundaries, reprice at multiple bumps.
3. **Curve reshaping**: real yield moves correlate across vertices; KRD buckets assume independence—use scenario-based risk (PCA factors) for tails.
4. **Negative rates**: duration formulas remain valid; convexity interpretation unchanged. Negative yields make some formulas (e.g., perpetuity $1/y$) singular—use modified duration directly.
5. **Credit risk**: risky duration differs from risk-free duration; spread duration (sensitivity to credit spread) is a separate Greek (Chapter 08).

## 3.11 Immunization Preview

Classical immunization (Redington, Chapter 07.08): choose portfolio duration equal to liability duration and match dollar convexity so that $\Delta V \approx 0$ for small parallel yield changes:

$$D_{assets} = D_{liab}, \qquad C_{assets} \ge C_{liab}.$$

Convexity inequality ensures surplus protection for large moves—positive convexity assets vs. (typically lower-convexity) liabilities. With non-parallel moves, multi-bucket immunization via KRDs or full scenario matching is required. LDI practice extends this with surplus-at-risk optimization and hedge-ratio estimation via regression (hedge ratio $h = \mathrm{Cov}(\Delta L, \Delta A)/\mathrm{Var}(\Delta A)$).

## 3.12 Worked Examples

**Example 1 (Macaulay duration).** 3Y annual 5% bond at $y=5\%$ trades at par. Cash flows 5,5,105 at $t=1,2,3$; all discounted at 5%:

$$D_{Mac} = \frac{5e^{-0.05}+10e^{-0.10}+315e^{-0.15}}{100}.$$

Numerator: $4.756+9.048+271.030=284.834$; $D_{Mac}=2.848$yr. $D_{mod}=D_{Mac}$ under continuous comp (or $/1.025=2.779$ under annual comp). Check via formula: for par bond, $D_{Mac} = \frac{1}{y}\left[1 - \frac{1}{(1+y)^n}\right] + \frac{n}{(1+y)^n}\cdot\frac{?}{}$—verify numerically as above.

**Example 2 (convexity check).** Same bond, $C = \frac{1}{P}\sum t_i^2 CF_i e^{-yt_i} = \frac{5+20+945\times e^{-0.15}\cdot(105/105)}{}$: numerator $= 5(1) + 20e^{-0.10} + 945 e^{-0.15}\cdot$ — carefully: $t_i^2 CF_i$: $1\times5=5$, $4\times5=20$, $9\times105=945$. Discounted: $5(0.9512)+20(0.9048)+945(0.8607)=4.756+18.097+813.36=836.21$. $C=8.36$yr². For 100bp rise: $\Delta P \approx -2.779\times1 + 0.5\times8.36\times0.0001 = -2.779+0.0004=-2.779\%$ ≈ -2.78 price points. Actual repricing gives ≈ -2.77 — convexity correction matters at >200bp.

**Example 3 (KRD hedge).** Desk is long $\$100$mm 10Y UST (KRD10y $=7.2$, others small). To hedge a 10Y-specific rally, sell $\$100$mm DV01-equivalent of 10Y swaption or pay-fixed swaption... simpler: buy 10Y payer swaptions or sell 10Y bond futures. If KRD10y exposure is $\$720k$/bp... precise: DV01 $= 100{,}000\times0.072=\$7{,}200$/bp per $100$mm? Recompute: DV01 per unit notional $=D_{mod}\times10^{-4}=7.2\times10^{-4}$; per $\$100$mm $= \$7{,}200$/bp. Sell $\$100$mm face of 10Y futures (DV01 similar) neutralizes.

## 3.13 Summary

Duration measures first-order rate sensitivity; convexity the second-order correction that makes large-move risk symmetric-aware. DV01 translates these into currency P&L per basis point; key-rate duration localizes exposure along the curve. Effective-duration bumping extends the framework to optionality. Together they form the daily risk language of every fixed-income desk, and the immunization conditions $D_A=D_L$, $C_A\ge C_L$ are the classical solution to liability hedging—Chapter 07.08 develops the full theory including non-parallel moves, cash-flow matching, and LDI practice.
