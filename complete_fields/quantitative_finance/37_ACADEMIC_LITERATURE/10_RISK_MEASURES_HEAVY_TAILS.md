---
title: "Annotated Bibliography — Risk Measures, Heavy Tails, and Coherent Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/37_ACADEMIC_LITERATURE/10_RISK_MEASURES_HEAVY_TAILS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "The mathematical and empirical literature on risk measurement, tail risk, coherent and convex risk measures, expected shortfall, heavy-tailed distributions, extreme value theory, and regulatory risk metrics. The annotations emphasize the axiomatic foundations and practical implementation of risk measures."
---
# Annotated Bibliography — Risk Measures, Heavy Tails, and Coherent Risk

**Status:** Deep  
**Scope:** The mathematical and empirical literature on risk measurement, tail risk, coherent and convex risk measures, expected shortfall, heavy-tailed distributions, extreme value theory, and regulatory risk metrics. The annotations emphasize the axiomatic foundations and practical implementation of risk measures.

---

## 1. Markowitz (1959) — Portfolio Selection: Efficient Diversification of Investments

**Citation:** Markowitz, H. (1959). *Portfolio Selection: Efficient Diversification of Investments*. Wiley.

### 1.1 Core contribution

Markowitz’s book expanded his 1952 paper into a comprehensive treatment of portfolio theory. It introduced mean–variance optimization as a practical framework for portfolio construction.

### 1.2 Methodology

The book covers mean–variance optimization, efficient frontier construction, and practical implementation. It also discusses estimation risk and the impact of constraints.

### 1.3 Key findings

- Mean–variance optimization is a practical framework.
- Diversification reduces risk.
- Estimation error is a major challenge.
- Constraints affect portfolio choice.

### 1.4 Influence and follow-up work

The book became the standard reference for portfolio theory. It influenced modern portfolio theory, risk management, and asset allocation. Later work addressed estimation risk, transaction costs, and constraints.

**Corpus links:** portfolio theory, mean–variance optimization, and risk management.

---

## 2. Artzner, Delbaen, Eber, and Heath (1999) — Coherent Measures of Risk

**Citation:** Artzner, P., Delbaen, F., Eber, J.-M., and Heath, D. (1999). “Coherent Measures of Risk.” *Mathematical Finance* 9(3), 203–228.

### 2.1 Core contribution

The paper defines coherent risk measures—risk measures that satisfy four axioms: monotonicity, subadditivity, positive homogeneity, and translation invariance. Value at Risk (VaR) is not coherent; Expected Shortfall (ES) is.

### 2.2 Methodology

They define risk measures as functions on random variables and derive the axioms. They show that coherent risk measures can be represented as suprema of expected losses under a set of probability measures.

### 2.3 Key findings

- VaR is not coherent because it violates subadditivity.
- Expected Shortfall is coherent.
- Coherent risk measures are robust and conservative.
- The axioms provide a foundation for risk measurement.

### 2.4 Influence and follow-up work

The paper became foundational for risk measurement. It influenced regulatory standards (Basel, FRTB), risk management, and academic research. Later work extended it to convex risk measures, spectral risk measures, and robust risk measures.

**Corpus links:** coherent risk measures, expected shortfall, VaR, and regulatory risk metrics.

---

## 3. Acerbi and Tasche (2002) — Expected Shortfall: A Natural Coherent Alternative to Value at Risk

**Citation:** Acerbi, C. and Tasche, D. (2002). “Expected Shortfall: A Natural Coherent Alternative to Value at Risk.” *Economic Notes* 31(2), 379–388.

### 3.1 Core contribution

Acerbi and Tasche formalized Expected Shortfall (ES) as a coherent alternative to VaR. ES measures the expected loss in the tail beyond the VaR threshold.

### 3.2 Methodology

They define ES as the expected loss conditional on exceeding VaR. They prove that ES is coherent and show how to compute it for common distributions.

### 3.3 Key findings

- ES is coherent and satisfies all four axioms.
- ES is more informative than VaR because it captures tail severity.
- ES can be computed for common distributions.
- ES is suitable for regulatory capital requirements.

### 3.4 Influence and follow-up work

The paper influenced regulatory standards (Basel III, FRTB) and risk management practice. It also motivated research on spectral risk measures, which generalize ES.

**Corpus links:** expected shortfall, coherent risk measures, VaR, and regulatory capital.

---

## 4. Acerbi (2002) — Spectral Measures of Risk: A Coherent Representation of Subjective Risk Aversion

**Citation:** Acerbi, C. (2002). “Spectral Measures of Risk: A Coherent Representation of Subjective Risk Aversion.” *Journal of Banking & Finance* 26(7), 1505–1518.

### 4.1 Core contribution

Acerbi introduced spectral risk measures, which generalize ES by weighting tail losses according to a risk-aversion function. Spectral measures are coherent and allow for more flexible risk assessment.

### 4.2 Methodology

He defines spectral risk measures as weighted averages of expected shortfalls at different confidence levels. The weights are determined by a risk-aversion function.

### 4.3 Key findings

- Spectral measures are coherent.
- They generalize ES and allow for more flexible risk assessment.
- The risk-aversion function determines the weights.
- Spectral measures are suitable for regulatory capital requirements.

### 4.4 Influence and follow-up work

The paper influenced regulatory standards and risk management practice. It also motivated research on robust risk measures and model uncertainty.

**Corpus links:** spectral risk measures, coherent risk measures, and regulatory capital.

---

## 5. Föllmer and Schied (2002) — Convex Measures of Risk and Trading Constraints

**Citation:** Föllmer, H. and Schied, A. (2002). “Convex Measures of Risk and Trading Constraints.” *Finance and Stochastics* 6(4), 429–447.

### 5.1 Core contribution

Föllmer and Schied extended coherent risk measures to convex risk measures, which relax positive homogeneity. Convex risk measures are suitable for markets with transaction costs and constraints.

### 5.2 Methodology

They define convex risk measures as functions on random variables that satisfy monotonicity, convexity, and translation invariance. They show that convex risk measures can be represented as suprema of expected losses under a set of probability measures.

### 5.3 Key findings

- Convex risk measures are more general than coherent risk measures.
- They are suitable for markets with transaction costs and constraints.
- They provide a foundation for risk measurement in incomplete markets.
- They can be used for regulatory capital requirements.

### 5.4 Influence and follow-up work

The paper influenced risk measurement theory and practice. It also motivated research on robust risk measures, model uncertainty, and transaction costs.

**Corpus links:** convex risk measures, coherent risk measures, and transaction costs.

---

## 6. Embrechts, Klüppelberg, and Mikosch (1997) — Modelling Extremal Events for Insurance and Finance

**Citation:** Embrechts, P., Klüppelberg, C., and Mikosch, T. (1997). *Modelling Extremal Events for Insurance and Finance*. Springer.

### 6.1 Core contribution

The book provides a comprehensive treatment of extreme value theory (EVT) and its applications to insurance and finance. It covers heavy-tailed distributions, extreme events, and risk measurement.

### 6.2 Methodology

The book covers theoretical models and empirical methods. It discusses heavy-tailed distributions, extreme value theory, and applications to risk management.

### 6.3 Key findings

- Financial returns are heavy-tailed.
- Extreme value theory is essential for risk measurement.
- Heavy-tailed distributions require specialized models.
- EVT can be used for stress testing and scenario analysis.

### 6.4 Influence and follow-up work

The book became a standard reference for EVT and risk management. It influenced research on heavy tails, extreme events, and risk measurement. It also motivated empirical work on tail risk and stress testing.

**Corpus links:** extreme value theory, heavy tails, risk management, and stress testing.

---

## 7. McNeil, Frey, and Embrechts (2015) — Quantitative Risk Management

**Citation:** McNeil, A. J., Frey, R., and Embrechts, P. (2015). *Quantitative Risk Management: Concepts, Techniques and Tools*. Princeton University Press.

### 7.1 Core contribution

The book provides a comprehensive treatment of quantitative risk management, covering market risk, credit risk, operational risk, and insurance risk. It is a standard reference for risk management practice.

### 7.2 Methodology

The book covers theoretical models and empirical methods. It discusses risk measures, stress testing, scenario analysis, and regulatory capital requirements.

### 7.3 Key findings

- Risk management requires quantitative models.
- Risk measures should be coherent and robust.
- Stress testing and scenario analysis are essential.
- Regulatory capital requirements are complex.

### 7.4 Influence and follow-up work

The book became a standard reference for risk management practice. It influenced research on risk measures, stress testing, and regulatory capital. It also motivated empirical work on tail risk and extreme events.

**Corpus links:** quantitative risk management, risk measures, stress testing, and regulatory capital.

---

## 8. Cont (2001) — Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues

**Citation:** Cont, R. (2001). “Empirical Properties of Asset Returns: Stylized Facts and Statistical Issues.” *Quantitative Finance* 1(2), 223–236.

### 8.1 Core contribution

The paper documents the stylized facts of asset returns, including heavy tails, volatility clustering, and long memory. It provides a foundation for empirical risk modeling.

### 8.2 Methodology

The authors analyze high-frequency and daily returns. They document the distributional properties of returns and test for stylized facts.

### 8.3 Key findings

- Asset returns are heavy-tailed.
- Volatility is clustered.
- Returns exhibit long memory.
- Standard models may be inadequate.

### 8.4 Influence and follow-up work

The paper became a standard reference for empirical asset-return modeling. It influenced research on heavy tails, volatility clustering, and long memory. It also motivated the development of new models.

**Corpus links:** asset returns, heavy tails, volatility clustering, and stylized facts.

---

## 9. Cross-cutting themes

Risk-measure research has evolved from simple VaR to coherent, convex, and spectral risk measures. Key themes include:

| Theme | Description | Models |
|---|---|---|
| Coherent risk measures | Axiomatic foundation | Artzner et al., Acerbi–Tasche |
| Expected shortfall | Tail risk measure | ES, spectral risk measures |
| Heavy tails | Extreme events | EVT, heavy-tailed distributions |
| Volatility clustering | Time-varying risk | GARCH, stochastic vol |
| Stress testing | Scenario analysis | Historical simulation, Monte Carlo |
| Regulatory capital | Basel, FRTB | VaR, ES, stressed VaR |

The corpus should treat risk measures as both theoretical constructs and practical tools. Modern risk research increasingly uses high-frequency data, machine learning, and robust methods.

---

## 10. Supplementary risk-measure references

The risk-measure literature is broader than the core papers above. The following references are essential for understanding tail risk, extreme value theory, stress testing, and regulatory capital.

### 10.1 Yaari (1987) — The Dual Theory of Choice under Risk

**Citation:** Yaari, M. E. (1987). “The Dual Theory of Choice under Risk.” *Econometrica* 55(1), 95–115.

**Contribution:** Yaari introduced dual theory, a precursor to coherent and distortion risk measures. The theory represents risk by a distortion of probabilities.

**Methodology and findings:** He used a dual representation of choice under risk and showed that risk attitudes can be captured by probability distortions. The result anticipates later work on spectral and distortion risk measures.

### 10.2 Mikosch (2004) — Non-Life Insurance Mathematics: An Introduction with the Poisson Process

**Citation:** Mikosch, T. (2004). *Non-Life Insurance Mathematics: An Introduction with the Poisson Process* (2nd ed.). Springer.

**Contribution:** Mikosch’s book provides a rigorous treatment of heavy-tailed distributions, extreme value theory, and ruin theory. It is a standard reference for tail-risk modeling.

**Methodology and findings:** The book covers theoretical models and empirical methods. It discusses heavy-tailed distributions, extreme events, and applications to risk management.

### 10.3 Gneiting (2011) — Making and Evaluating Point Forecasts

**Citation:** Gneiting, T. (2011). “Making and Evaluating Point Forecasts.” *Journal of the American Statistical Association* 106(494), 746–762.

**Contribution:** Gneiting reviews proper scoring rules for evaluating probabilistic forecasts. The paper is essential for understanding how to evaluate risk forecasts.

**Methodology and findings:** He discusses scoring rules such as the Brier score and logarithmic score. The result is important for backtesting and model validation.

### 10.4 Gneiting and Raftery (2007) — Strictly Proper Scoring Rules, Prediction, and Estimation

**Citation:** Gneiting, T. and Raftery, A. E. (2007). “Strictly Proper Scoring Rules, Prediction, and Estimation.” *Journal of the American Statistical Association* 102(477), 359–378.

**Contribution:** The paper develops strictly proper scoring rules for probabilistic forecasts. It is essential for evaluating risk forecasts and calibration.

**Methodology and findings:** They show that proper scoring rules incentivize truthful probabilistic forecasts. The result is important for backtesting and model validation.

### 10.5 Kupiec (1995) — Techniques for Verifying the Accuracy of Risk Measurement Models

**Citation:** Kupiec, P. H. (1995). “Techniques for Verifying the Accuracy of Risk Measurement Models.” *Journal of Derivatives* 3(2), 73–84.

**Contribution:** Kupiec introduced the Kupiec test, a statistical test for validating VaR models. The test is widely used in regulatory capital.

**Methodology and findings:** The Kupiec test checks whether the number of VaR exceptions is consistent with the confidence level. It is a standard tool for backtesting.

### 10.6 Christoffersen (1998) — Evaluating Interval Forecasts

**Citation:** Christoffersen, P. F. (1998). “Evaluating Interval Forecasts.” *International Economic Review* 39(4), 841–862.

**Contribution:** Christoffersen developed a test for independence in VaR exceptions. The test checks whether exceptions are clustered.

**Methodology and findings:** The Christoffersen test is a standard tool for backtesting and model validation.

### 10.7 Berkowitz (2001) — Testing Density Forecasts, with Applications to Risk Management

**Citation:** Berkowitz, J. (2001). “Testing Density Forecasts, with Applications to Risk Management.” *Journal of Business & Economic Statistics* 19(4), 465–474.

**Contribution:** Berkowitz developed a test for density forecasts. The test is used to validate risk models.

**Methodology and findings:** The Berkowitz test checks whether the density forecast is consistent with realized outcomes. It is a standard tool for model validation.

### 10.8 Jorion (2007) — Value at Risk: The New Benchmark for Managing Financial Risk

**Citation:** Jorion, P. (2007). *Value at Risk: The New Benchmark for Managing Financial Risk* (3rd ed.). McGraw-Hill.

**Contribution:** Jorion’s book is the standard practical reference for VaR. It covers parametric, historical-simulation, and Monte Carlo methods, as well as backtesting and regulatory capital.

**Methodology and findings:** The book explains how VaR is calculated, how it is used in risk management, and how it can fail. It emphasizes that VaR is a threshold measure and should be complemented by expected shortfall and stress testing.

### 10.9 Hull (2018) — Risk Management and Financial Institutions

**Citation:** Hull, J. C. (2018). *Risk Management and Financial Institutions* (5th ed.). Wiley.

**Contribution:** Hull’s book provides a comprehensive treatment of risk management, covering market risk, credit risk, operational risk, and liquidity risk.

**Methodology and findings:** The book covers theoretical models and practical implementation. It discusses VaR, expected shortfall, stress testing, and regulatory capital.

### 10.10 Wang (1997) — Premium Calculation by Transforming the Layer-Cake Distribution

**Citation:** Wang, S. (1997). “Premium Calculation by Transforming the Layer-Cake Distribution.” *ASTIN Bulletin* 27(1), 71–92.

**Contribution:** Wang introduced distortion risk measures, which transform the layer-cake representation of losses. The framework generalizes expected shortfall and spectral measures.

**Methodology and findings:** He showed that risk measures can be represented as distorted expectations. The result is important for regulatory capital and insurance pricing.

### 10.11 Reading implications

Risk-measure research teaches several practical lessons. First, risk measures should be coherent and robust. Second, tail risk is important and should be modeled explicitly. Third, backtesting is essential for model validation. Fourth, regulatory capital depends on accurate risk estimates. A robust risk strategy should therefore combine theoretical rigor, empirical validation, and practical implementation.

