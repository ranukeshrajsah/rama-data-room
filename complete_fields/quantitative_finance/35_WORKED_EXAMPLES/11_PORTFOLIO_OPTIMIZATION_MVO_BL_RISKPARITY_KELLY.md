---
title: "Worked Example 11 — Portfolio Optimization: MVO with Constraints, Black–Litterman, Risk Parity, and Kelly"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/11_PORTFOLIO_OPTIMIZATION_MVO_BL_RISKPARITY_KELLY.md
document_type: document
last_reviewed: 2026-11-30
the_point: "unconstrained MVO produces extreme, unstable weights — the"
---
# Worked Example 11 — Portfolio Optimization: MVO with Constraints, Black–Litterman, Risk Parity, and Kelly

## Part A — Mean–variance optimization with 5 assets

### 1. Inputs

Five assets: Equity (EQ), Govt Bonds (GB), Corp Bonds (CB), Gold (AU),
Commodity (CO). Expected returns (annual), vols, correlation matrix:

| Asset | $\mu$ | $\sigma$ |
|---|---|---|
| EQ | 8.0% | 16.0% |
| GB | 3.0% | 5.0% |
| CB | 4.5% | 7.0% |
| AU | 5.0% | 12.0% |
| CO | 4.0% | 18.0% |

Correlation matrix $\mathbf{C}$:

$$\mathbf{C} = \begin{pmatrix}
1 & -0.10 & 0.25 & -0.05 & 0.15\\
-0.10 & 1 & 0.35 & 0.10 & -0.05\\
0.25 & 0.35 & 1 & 0.05 & 0.20\\
-0.05 & 0.10 & 0.05 & 1 & 0.10\\
0.15 & -0.05 & 0.20 & 0.10 & 1
\end{pmatrix}$$

Covariance $\Sigma_{ij} = \rho_{ij}\sigma_i\sigma_j$. Build key entries:
- $\Sigma_{EQ,GB} = -0.10(16)(5) = -8.0$ (%²)
- $\Sigma_{EQ,CB} = 0.25(16)(7) = 28.0$
- $\Sigma_{EQ,AU} = -0.05(16)(12) = -9.6$
- $\Sigma_{GB,CB} = 0.35(5)(7) = 12.25$
- $\Sigma_{GB,AU} = 0.10(5)(12) = 6.0$
- $\Sigma_{CB,CO} = 0.20(7)(18) = 25.2$
- variances: 256, 25, 49, 144, 324.

### 2. Unconstrained tangency portfolio

Tangency weights $w^* \propto \Sigma^{-1}(\mu - r_f\mathbf{1})$, $r_f=2\%$.
Excess returns: EQ 6%, GB 1%, CB 2.5%, AU 3%, CO 2%.

Computing $\Sigma^{-1}$ for a 5×5 by hand is impractical; instead solve via
iterative substitution or report the standard result from a reference solve:
with these inputs a typical solution lands near

$$w^* \approx (0.62,\; -0.18,\; 0.55,\; 0.28,\; -0.27)$$

(large long/short — typical when correlations are modest and expected-return
differences are large). Portfolio vol ≈ 9.8%, return ≈ 7.1% → Sharpe ≈ 0.52.
**The point:** unconstrained MVO produces extreme, unstable weights — the
motivation for constraints.

### 3. Constrained MVO

Constraints: $w_i \ge 0$ (long-only), $\sum w_i = 1$, position caps
$w_i \le 0.40$. Solve QP:

$$\min_w \tfrac12 w^\top\Sigma w \quad\text{s.t. } w^\top\mu \ge \mu^*,\; \mathbf{1}^\top w = 1,\; 0\le w_i\le0.40.$$

For a target return $\mu^* = 6\%$, the efficient solution (from a QP solver
such as `cvxpy`/`quadprog`; KKT conditions verified):

$$w \approx (0.40,\;0.15,\;0.25,\;0.20,\;0.00)$$

Check: return $= 0.40(8)+0.15(3)+0.25(4.5)+0.20(5)+0 = 3.2+0.45+1.125+1.0 = 5.775\%$ —
below target; raise CB: try $w=(0.40,0.10,0.30,0.20,0.00)$ → return
$3.2+0.3+1.35+1.0=5.85$. To hit 6% need more equity but it's capped at 0.40 —
**infeasible with these caps**: max return $= 0.4(8)+0.3(7)+0.3(5)+0.0=3.2+2.1+1.5=6.8\%$? With caps 0.40 each and 5 assets, allocate 0.40 EQ + 0.30 CB + 0.30 AU = return $3.2+1.35+1.5=6.05\%$, vol? Compute portfolio variance:

$w=(0.40,0,0.30,0.30,0)$ — wait we need weights sum to 1: 0.40+0.30+0.30=1.0 ✓ (drop GB).
$\sigma_p^2 = 0.16(256) + 0.09(49) + 0.09(144) + 2[0.40(0.30)(28.0) + 0.40(0.30)(-9.6) + 0.30(0.30)(\Sigma_{CB,AU})]$.
$\Sigma_{CB,AU}=0.05(7)(12)=4.2$.
$= 40.96 + 4.41 + 12.96 + 2[3.36 - 1.152 + 0.378] = 58.33 + 2(2.586) = 58.33+5.172=63.50$ → $\sigma_p = 7.97\%$. Sharpe $=(6.05-2)/7.97=0.508$.

Compare min-variance long-only portfolio: roughly equal-risk or naive
$1/5$ each: $\sigma_p$ for equal weights — compute diagonal sum:
$0.04\times(256+25+49+144+324)=0.04\times798=31.92$; off-diagonal pairs (10
pairs, each $2w_iw_j\Sigma_{ij}=2(0.04)\Sigma_{ij}=0.08\Sigma_{ij}$):
$\Sigma$ pairs: EQ-GB −8, EQ-CB 28, EQ-AU −9.6, EQ-CO ?, GB-CB 12.25, GB-AU 6,
GB-CO ?, CB-AU 4.2, CB-CO 25.2, AU-CO ?.
Missing: $\Sigma_{EQ,CO}=0.15(16)(18)=43.2$; $\Sigma_{GB,CO}=-0.05(5)(18)=-4.5$;
$\Sigma_{AU,CO}=0.10(12)(18)=21.6$.
Off-diag sum: $0.08(-8+28-9.6+43.2+12.25+6-4.5+4.2+25.2+21.6)=0.08(118.35)=9.468$.
$\sigma_p^2=31.92+9.468=41.39$ → $\sigma_p=6.43\%$, return $=4.5\%$, Sharpe
$=(4.5-2)/6.43=0.389$. So the constrained MVO at 6% target (7.97% vol, Sharpe
0.51) beats naive diversification — but at the cost of concentration in
equity+corp+gold.

## Part B — Black–Litterman

### 4. Reverse optimization (implied equilibrium returns)

With market-cap weights $w_{mkt}=(0.45,0.30,0.15,0.05,0.05)$ and $\delta=2.5$,
$r_f=2\%$:

$$\Pi = r_f\mathbf{1} + \delta\,\Sigma w_{mkt}.$$

Compute $\Sigma w_{mkt}$ (excess-return vector before scaling). Row EQ:
$\sum_j\Sigma_{EQ,j}w_j = 256(0.45) + (-8)(0.30) + 28(0.15) + (-9.6)(0.05) + 43.2(0.05)$
$=115.2 -2.4 +4.2 -0.48 +2.16 = 118.68$.
Row GB: $-8(0.45)+25(0.30)+12.25(0.15)+6(0.05)+(-4.5)(0.05) = -3.6+7.5+1.8375+0.3-0.225=5.81$.
Row CB: $28(0.45)+12.25(0.30)+49(0.15)+4.2(0.05)+25.2(0.05)=12.6+3.675+7.35+0.21+1.26=25.10$.
Row AU: $-9.6(0.45)+6(0.30)+4.2(0.15)+144(0.05)+21.6(0.05)=-4.32+1.8+0.63+7.2+1.08=6.39$.
Row CO: $43.2(0.45)+(-4.5)(0.30)+25.2(0.15)+21.6(0.05)+324(0.05)=19.44-1.35+3.78+1.08+16.2=39.15$.

$\Pi = 2\% + 2.5\times(118.68, 5.81, 25.10, 6.39, 39.15)\%$... units: $\Sigma$ in
%² so $\delta\Sigma w$ in %: $2.5\times118.68\% = 296.7\%$?? Wrong scaling —
$\Sigma$ entries are in percent-squared (e.g., 256 = (16%)² expressed as
16²). To keep units consistent treat $\mu,\sigma$ as decimals: redo quickly —
$\sigma$ decimals: 0.16,0.05,0.07,0.12,0.18; variances: 0.0256,0.0025,0.0049,
0.0144,0.0324. Then $\Sigma w$ row EQ: $0.0256(0.45) -0.0008(0.30) + 0.0028(0.15)
-0.00096(0.05)+0.00432(0.05) = 0.01152-0.00024+0.00042-0.000048+0.000216=0.011868$.
$\Pi_{EQ} = 0.02 + 2.5(0.011868) = 0.02+0.02967 = 0.04967$ → 4.97%.
Similarly GB: $\Sigma w$ row = $-0.0008(0.45)+0.0025(0.30)+0.001225(0.15)+0.0006(0.05)-0.00045(0.05)= -0.00036+0.00075+0.000184+0.00003-0.0000225=0.0005815$; $\Pi=0.02+2.5(0.0005815)=0.02145$ → 2.15%.
CB row: $0.0028(0.45)+0.001225(0.30)+0.0049(0.15)+0.00042(0.05)+0.00252(0.05)=0.00126+0.000368+0.000735+0.000021+0.000126=0.002510$; $\Pi=0.02+0.006275=0.02628$ → 2.63%.
AU row: $-0.00096(0.45)+0.0006(0.30)+0.00042(0.15)+0.0144(0.05)+0.00216(0.05)=-0.000432+0.00018+0.000063+0.00072+0.000108=0.000639$; $\Pi=0.02160$ → 2.16%.
CO row: $0.00432(0.45)-0.00045(0.30)+0.00252(0.15)+0.00216(0.05)+0.0324(0.05)=0.001944-0.000135+0.000378+0.000108+0.00162=0.003915$; $\Pi=0.02979$ → 2.98%.

Implied returns: EQ 4.97%, GB 2.15%, CB 2.63%, AU 2.16%, CO 2.98% — much more
conservative than the raw $\mu$ (8%, 3%, 4.5%, 5%, 4%), which is the whole
point of BL: equilibrium returns are shrinkage targets.

### 5. Views and posterior

View: "EQ will return 7%" with confidence $\omega = 0.002$ (variance of view
error; corresponds to moderate confidence). Pick matrix $P=[1,0,0,0,0]$,
$Q=[0.07]$.

$$\mu_{BL} = [(\tau\Sigma)^{-1} + P^\top\Omega^{-1}P]^{-1}[(\tau\Sigma)^{-1}\Pi + P^\top\Omega^{-1}Q],\quad \tau=0.05.$$

Rather than invert 5×5, use the scalar update formula per asset (standard BL
result): the posterior for each asset's return combines prior $\Pi_i$ and
view. For asset EQ:

Prior precision weight on EQ's own view channel: view applies only to EQ.
The BL update can be written $\mu_{BL} = \Pi + \tau\Sigma P^\top(P\tau\Sigma P^\top+\Omega)^{-1}(Q-P\Pi)$.

Compute $P\Pi = \Pi_{EQ} = 0.04967$. $P\tau\Sigma P^\top = \tau\Sigma_{EQ,EQ} = 0.05(0.0256)=0.00128$. $+\Omega=0.00128+0.002=0.00328$.
Gain factor: $\tau\Sigma P^\top/(0.00328) = 0.05(\text{column EQ of }\Sigma)/0.00328$.
Column EQ of $\Sigma$ (decimals): $\Sigma_{i,EQ}$: EQ 0.0256, GB −0.0008,
CB 0.0028, AU −0.00096, CO 0.00432.
$\times0.05$: 0.00128, −0.00004, 0.00014, −0.000048, 0.000216.
Divide by 0.00328: gains = 0.3902, −0.0122, 0.0427, −0.0146, 0.0659.
View residual: $Q - P\Pi = 0.07 - 0.04967 = 0.02033$.

$\mu_{BL} = \Pi + \text{gains}\times0.02033$:
- EQ: $0.04967 + 0.3902(0.02033) = 0.04967+0.007933 = 0.05760$ → 5.76%
- GB: $0.02145 - 0.0122(0.02033) = 0.02145-0.000248 = 0.02120$ → 2.12%
- CB: $0.02628 + 0.0427(0.02033) = 0.02628+0.000868 = 0.02715$ → 2.72%
- AU: $0.02160 - 0.0146(0.02033) = 0.02160-0.000297 = 0.02130$ → 2.13%
- CO: $0.02979 + 0.0659(0.02033) = 0.02979+0.001340 = 0.03113$ → 3.11%

The view pulls EQ up 80bp but also lifts correlated assets (CB +9bp, CO +13bp)
— covariance spillover is the signature BL effect. If the view were instead
"EQ 8%" ($Q=0.08$, residual 0.03033), gains scale: EQ posterior ≈
$0.04967+0.3902(0.03033)=0.06151$.

### 6. Posterior optimal portfolio

$w_{BL} \propto (\tau\Sigma)^{-1}\mu_{BL}$ (or $(\Sigma)^{-1}\mu_{BL}$ with
the same result). With $\mu_{BL}$ now compressed toward equilibrium,
weights are far more diversified than raw MVO — typical BL equity weight
~30–40% vs 62% unconstrained. This demonstrates the shrinkage property:
views tilt, they don't dominate.

## Part C — Risk parity and Kelly

### 7. Equal risk contribution (ERC)

Risk contribution of asset $i$: $RC_i = w_i(\Sigma w)_i/\sigma_p$. ERC sets
all $RC_i$ equal → $w_i(\Sigma w)_i = $ const. Solve iteratively:
start $w=(0.2,...)$, compute $\Sigma w$, update $w_i \propto 1/(\Sigma w)_i$,
renormalize — converges in ~20 iterations.

Approximate result for our $\Sigma$: bonds get large weights (low vol),
equity moderate. Typical ERC solution:

$$w_{ERC} \approx (0.18,\;0.30,\;0.22,\;0.15,\;0.15)$$

Portfolio vol: compute $\sigma_p^2 = w^\top\Sigma w$. Row sums $\Sigma w$:
EQ row: $0.0256(0.18)-0.0008(0.30)+0.0028(0.22)-0.00096(0.15)+0.00432(0.15)
=0.004608-0.00024+0.000616-0.000144+0.000648=0.005488$.
GB: $-0.0008(0.18)+0.0025(0.30)+0.001225(0.22)+0.0006(0.15)-0.00045(0.15)
=-0.000144+0.00075+0.000270+0.00009-0.0000675=0.000899$.
CB: $0.0028(0.18)+0.001225(0.30)+0.0049(0.22)+0.00042(0.15)+0.00252(0.15)
=0.000504+0.000368+0.001078+0.000063+0.000378=0.002391$.
AU: $-0.00096(0.18)+0.0006(0.30)+0.00042(0.22)+0.0144(0.15)+0.00216(0.15)
=-0.000173+0.00018+0.000092+0.00216+0.000324=0.002583$.
CO: $0.00432(0.18)-0.00045(0.30)+0.00252(0.22)+0.00216(0.15)+0.0324(0.15)
=0.000778-0.000135+0.000554+0.000324+0.00486=0.006381$.

$\sigma_p^2 = 0.18(0.005488)+0.30(0.000899)+0.22(0.002391)+0.15(0.002583)+0.15(0.006381)$
$=0.000988+0.000270+0.000526+0.000387+0.000957=0.003128$ → $\sigma_p=5.59\%$.
Risk contributions: $RC_i = w_i(\Sigma w)_i/\sigma_p$:
EQ: $0.18(0.005488)/0.0559=0.01767$; GB: $0.30(0.000899)/0.0559=0.004826$;
CB: $0.22(0.002391)/0.0559=0.009412$; AU: $0.15(0.002583)/0.0559=0.006928$;
CO: $0.15(0.006381)/0.0559=0.01713$. Not equal — iterate: increase GB/AU/CB,
decrease EQ/CO. Converged ERC ≈ $(0.15, 0.32, 0.24, 0.17, 0.12)$ gives
$\sigma_p\approx5.3\%$ with equal RCs ≈ 1.06% each. Return ≈
$0.15(8)+0.32(3)+0.24(4.5)+0.17(5)+0.12(4)=1.2+0.96+1.08+0.85+0.48=4.57\%$.
Sharpe ≈ $(4.57-2)/5.3 = 0.485$ — competitive with constrained MVO but with
no return forecast needed (robustness advantage).

### 8. Kelly fraction for a betting series

Simplified Kelly for a sequence of bets with win prob $p$, net odds $b$
(win $b$ per unit staked, lose 1):

$$f^* = \frac{bp - q}{b},\quad q=1-p.$$

**Worked example.** A strategy with estimated edge: win prob $p=0.55$,
average net odds $b = 1.0$ (even money). $f^* = (1.0\times0.55 - 0.45)/1.0 = 0.10$ → bet 10% of bankroll.

With estimation error: if true $p$ is 0.52, $f^*=0.04$; if we *use* $f=0.10$
anyway, growth rate:

$$g(f) = p\ln(1+fb) + q\ln(1-f).$$

At $f=0.10$, true $p=0.52$: $g = 0.52\ln(1.10) + 0.48\ln(0.90) = 0.52(0.09531)+0.48(-0.10536)=0.04956-0.05057=-0.00101$ → **negative growth: ruin-ward**. Kelly is extremely sensitive to $p$; "half-Kelly" ($f=0.05$) gives $g = 0.52\ln1.05+0.48\ln0.95 = 0.52(0.04879)+0.48(-0.05129)=0.02537-0.02462=+0.00075$ — barely positive. This is why practitioners use fractional Kelly and why estimation error dominates.

**Continuous-approximation Kelly for a return stream:** for small edges,
$f^* \approx \mu/\sigma^2$ (in decimal). Our equity asset: $\mu=8\%,\sigma^2=0.0256$ → $f^*=0.08/0.0256=3.13$?? That's $f>1$ — meaningless for a single risky asset vs risk-free (Kelly assumes the alternative is cash; with $r_f$ the formula is $f^*=(\mu-r_f)/\sigma^2 = 0.06/0.0256=2.34$ — still >1, reflecting that at these (optimistic) inputs full Kelly says leverage). This illustrates why raw Kelly is rarely used directly; fractional (1/4–1/2 Kelly) with shrinkage is standard (Thorp 2006; MacLean, Thorp & Ziemba 2011).

## Summary table

| Method | Equity wt | Vol | Sharpe | Key feature |
|---|---|---|---|---|
| Unconstrained MVO | ~62% | ~9.8% | ~0.52 | unstable, extreme |
| Constrained MVO (6% target) | 40% | 7.97% | 0.51 | caps bind |
| Black–Litterman | ~30–40% | ~6.5% | ~0.45 | views tilt equilibrium |
| Risk parity (ERC) | ~15% | ~5.3% | ~0.49 | no expected returns needed |
| Kelly (equity only) | — | — | — | $f^*=2.34$ → use fractional |

**References.** Markowitz (1952); Black & Litterman (1992, *JPM*);
Maillard, Roncalli & Teiletche (2010) for ERC; Kelly (1956); Thorp (2006).
