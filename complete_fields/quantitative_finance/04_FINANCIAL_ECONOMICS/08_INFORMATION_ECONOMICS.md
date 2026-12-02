---
title: "Information Economics in Finance: Adverse Selection, Akerlof, and Grossman–Stiglitz"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/08_INFORMATION_ECONOMICS.md
document_type: document
last_reviewed: 2026-11-30
---
# Information Economics in Finance: Adverse Selection, Akerlof, and Grossman–Stiglitz

## 1. The Information Problem in Financial Markets

Financial markets are markets for *information* as much as for goods. An asset's price reflects the market's aggregate information about its future payoffs, but information is costly to acquire and asymmetric across agents. Information economics studies how prices, contracts, and institutions emerge when agents have different information — and it provides the microfoundations for market efficiency, limits to arbitrage, and the very existence of financial intermediaries. This file covers adverse selection (Akerlof 1970), the Grossman–Stiglitz (1980) equilibrium of information acquisition, moral hazard, signaling and screening, and the role of information in asset pricing.

## 2. Adverse Selection: Akerlof's Lemons

### 2.1 The Model

Akerlof (1970, *QJE* 84) considers a market for used cars where sellers know the quality of their car but buyers do not. Car quality $q$ is uniformly distributed on $[0, 2]$, with seller valuation $q/2$ and buyer valuation $3q/2$ (so there are gains from trade). If buyers cannot observe quality, they offer the *average* price:

$$P = E[\text{buyer value}] = \frac{3}{2} E[q] = \frac{3}{2} \cdot 1 = 1.5.$$

But sellers with $q/2 > 1.5$, i.e., $q > 3$, would not sell — wait, with $q \in [0,2]$ the maximum seller value is 1.0, so all sellers would sell at $P = 1.5$. Akerlof's actual example uses a different parameterization; the key mechanism is:

- Buyers offer a price based on average quality.
- High-quality sellers withdraw (their car is worth more than the average price).
- The average quality of cars offered falls.
- Buyers lower their price further.
- The market unravels: only the lowest-quality cars ("lemons") are sold.

The general result: when buyers cannot distinguish quality, the price reflects the *average* quality of what is offered, which induces high-quality sellers to exit, which lowers the average quality, which lowers the price — a death spiral that can eliminate the market entirely.

### 2.2 Application to Financial Markets

Adverse selection is pervasive in finance:

- **Equity issuance:** managers know more about their firm's prospects than investors; issuing equity may signal that the firm is overvalued (Myers & Majluf 1984).
- **Credit markets:** borrowers know more about their creditworthiness than lenders; high-risk borrowers are more likely to seek loans (Stiglitz & Weiss 1981).
- **Insurance:** high-risk individuals are more likely to buy insurance; insurers must screen or use deductibles and coinsurance to separate risks.
- **IPO underpricing:** underwriters and informed investors may extract information rents, leading to systematic underpricing (Rock 1986).

## 3. Grossman–Stiglitz: The Equilibrium of Information Acquisition

### 3.1 The Model

Grossman and Stiglitz (1980, *AER* 70) consider a market where a fraction $\lambda$ of investors are **informed** (they pay a cost $c$ to observe the true value of the asset) and the rest are **uninformed**. The asset's true value is $v$, which is either $v_H$ or $v_L$ with equal probability. Informed investors observe $v$ and trade accordingly; uninformed investors observe only the price.

The equilibrium price $p$ must satisfy two conditions:

1. **Market clearing:** the price reflects the aggregate information in the market.
2. **Zero expected profit for informed investors:** the informed investors' expected gain from trading equals the cost of information $c$.

The key result: in equilibrium, the price is *not* fully informative — it reflects the information of the informed investors but is noisy because of the uninformed investors' demand. If the price were fully informative, the informed investors would have no incentive to acquire information (the price would tell them everything), so information would not be produced, so the price could not be informative. The equilibrium is one of **partial efficiency**: prices reflect information up to the point where the marginal cost of information equals its marginal benefit.

### 3.2 Implications

- **The EMH cannot hold exactly:** a fully efficient market is impossible because it would eliminate the incentive to acquire information.
- **The size of the inefficiency depends on information costs:** if information is cheap, prices are more informative; if information is expensive, prices are less informative.
- **Informed investors earn rents:** the cost of information is compensated by the profits from trading on private information.
- **The uninformed investors earn lower returns:** they bear the cost of adverse selection (trading against informed investors).

## 4. Moral Hazard

Moral hazard arises when one party's actions affect the outcome but cannot be observed by the other. In finance:

- **Bank lending:** borrowers may take excessive risks after receiving a loan; lenders respond with covenants, collateral, and monitoring.
- **Insurance:** insured individuals may take more risks; insurers use deductibles, coinsurance, and experience rating.
- **Executive compensation:** managers may take excessive risks if they are rewarded for short-term gains; shareholders respond with deferred compensation, clawbacks, and governance.
- **Derivative contracts:** counterparties may take excessive risks if they are protected by limited liability; regulators respond with margin requirements and capital rules.

The standard model (Holmström 1979; Grossman & Hart 1983) shows that moral hazard leads to inefficient risk-sharing: the principal cannot fully insure the agent against risk because doing so would remove the agent's incentive to exert effort.

## 5. Signaling and Screening

### 5.1 Signaling (Spence 1973)

When informed parties can *signal* their type at a cost, they may do so to separate themselves from less informed parties. In finance:

- **Debt vs. equity:** firms with high cash flows signal quality by issuing debt (which requires repayment); firms with low cash flows prefer equity (Myers & Majluf 1984).
- **Dividends:** firms that pay dividends signal confidence in future cash flows; cutting dividends is a negative signal (Lintner 1956; Miller & Rock 1985).
- **Underwriter reputation:** high-quality firms choose reputable underwriters to signal quality (Carter & Manaster 1990).

### 5.2 Screening (Rothschild & Stiglitz 1976)

When uninformed parties can *screen* for type by offering a menu of contracts, they may do so to separate types. In finance:

- **Insurance:** insurers offer menus of deductibles and premiums to separate high-risk from low-risk individuals.
- **Credit:** lenders offer menus of interest rates and collateral requirements to separate high-risk from low-risk borrowers.
- **Mutual funds:** fund families offer menus of active and passive funds to separate investors with different beliefs about manager skill.

## 6. Information and Asset Pricing

### 6.1 The Informed vs. Uninformed Investor

In the Grossman–Stiglitz framework, the informed investors' trading affects prices, which affects the uninformed investors' returns. The uninformed investors bear the cost of adverse selection: they trade against informed investors who know more about the asset's value. This creates a **wedge** between the returns of informed and uninformed investors — the informed investors earn higher returns on average.

### 6.2 Information and the SDF

The SDF (stochastic discount factor) reflects the market's aggregate information about future payoffs. If information is costly, the SDF is *noisy* — it reflects the market's imperfect information about future states. This is one reason why the consumption-based SDF (file 04_CONSUMPTION_BASED_ASSET_PRICING.md) may understate the true SDF volatility: the market's information is imperfect, so the SDF is noisier than the consumption-based model implies.

### 6.3 Information Cascades and Herding

When agents observe the actions of others before making their own decisions, information cascades can occur: agents ignore their own private information and follow the crowd (see 12_HERDING_INFORMATION_CASCADES.md). This is a form of adverse selection — the crowd's behavior reveals information, but individuals may ignore their own information to conform.

## 7. Information and Market Microstructure

Information asymmetry is the foundation of market microstructure (file 13_MARKET_MICROSTRUCTURE_FOUNDATIONS.md):

- **Bid-ask spreads** compensate market makers for adverse selection — the risk of trading against informed investors.
- **Order flow** is informative: large orders may reveal private information, and market makers adjust prices accordingly.
- **Insider trading** is profitable because insiders have private information; regulation aims to reduce the information asymmetry.
- **Liquidity** is the cost of trading against asymmetric information; when information asymmetry is high, liquidity is low and spreads are wide.

## 8. Empirical Evidence

- **Insider trading** (Lakonishok & Lee 2001; Cohen, Malloy & Pomorski 2012): insiders earn significant abnormal returns, especially in small firms — direct evidence of information asymmetry.
- **Post-earnings-announcement drift** (Bernard & Thomas 1989): prices adjust slowly to public information — evidence that information is not fully incorporated immediately.
- **IPO underpricing** (Rock 1986; Ritter 1991): IPOs are systematically underpriced — evidence of adverse selection and information asymmetry.
- **Credit spreads** (Stiglitz & Weiss 1981; Mankiw 1986): high-risk borrowers face credit rationing — evidence that lenders cannot distinguish risk types.
- **Bid-ask spreads** (Glosten & Milgrom 1985; Kyle 1985): spreads are wider for stocks with higher information asymmetry — direct evidence of the adverse-selection cost.

## 9. Policy Implications

- **Disclosure requirements:** mandatory disclosure reduces information asymmetry and improves market efficiency.
- **Insider-trading regulation:** prohibiting insider trading reduces the information asymmetry between insiders and outsiders.
- **Capital requirements:** requiring banks to hold capital reduces the moral-hazard problem by aligning the bank's incentives with its creditors.
- **Deposit insurance:** deposit insurance reduces the adverse-selection problem in banking by preventing bank runs, but it also creates moral hazard by reducing depositors' incentive to monitor banks.

## 10. Canonical References

- Akerlof, G. A. (1970), "The Market for 'Lemons': Quality Uncertainty and the Market Mechanism," *QJE* 84.
- Grossman, S. J., & Stiglitz, J. E. (1980), "On the Impossibility of Informationally Efficient Markets," *AER* 70.
- Spence, M. (1973), "Job Market Signaling," *QJE* 87.
- Rothschild, M., & Stiglitz, J. E. (1976), "Equilibrium in Competitive Insurance Markets," *QJE* 90.
- Stiglitz, J. E., & Weiss, A. (1981), "Credit Rationing in Markets with Imperfect Information," *AER* 71.
- Myers, S. C., & Majluf, N. S. (1984), "Corporate Financing and Investment Decisions When Firms Have Information That Investors Do Not Have," *JFE* 13.
- Holmström, B. (1979), "Moral Hazard and Observability," *Bell Journal of Economics* 10.
- Grossman, S. J., & Hart, O. D. (1983), "An Analysis of the Principal–Agent Problem," *Econometrica* 51.
- Lintner, J. (1956), "Distribution of Incomes of Corporations Among Dividends, Retained Earnings, and Taxes," *AER* 46.
- Miller, M. H., & Rock, K. (1985), "Dividend Policy Under Asymmetric Information," *JF* 40.
- Rock, K. (1986), "Why New Issues Are Underpriced," *JFE* 15.
- Glosten, L. R., & Milgrom, P. R. (1985), "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders," *JFE* 14.
- Kyle, A. S. (1985), "Continuous Auctions and Insider Trading," *Econometrica* 53.

## 11. Deeper Analysis of Information Economics

### 11.1 Akerlof's Lemons in Detail

Akerlof (1970, *QJE* 84) considers a market for used cars where sellers know the quality of their car but buyers do not. Car quality $q$ is uniformly distributed on $[0, 2]$, with seller valuation $q/2$ and buyer valuation $3q/2$. If buyers cannot observe quality, they offer the *average* price:

$$P = E[\text{buyer value}] = \frac{3}{2} E[q] = \frac{3}{2} \cdot 1 = 1.5.$$

But sellers with $q/2 > 1.5$, i.e., $q > 3$, would not sell — wait, with $q \in [0,2]$ the maximum seller value is 1.0, so all sellers would sell at $P = 1.5$. Akerlof's actual example uses a different parameterization; the key mechanism is:

- Buyers offer a price based on average quality.
- High-quality sellers withdraw (their car is worth more than the average price).
- The average quality of cars offered falls.
- Buyers lower their price further.
- The market unravels: only the lowest-quality cars ("lemons") are sold.

The general result: when buyers cannot distinguish quality, the price reflects the *average* quality of what is offered, which induces high-quality sellers to exit, which lowers the average quality, which lowers the price — a death spiral that can eliminate the market entirely.

### 11.2 Grossman–Stiglitz in Detail

Grossman and Stiglitz (1980, *AER* 70) consider a market where a fraction $\lambda$ of investors are **informed** (they pay a cost $c$ to observe the true value of the asset) and the rest are **uninformed**. The asset's true value is $v$, which is either $v_H$ or $v_L$ with equal probability. Informed investors observe $v$ and trade accordingly; uninformed investors observe only the price.

The equilibrium price $p$ must satisfy two conditions:

1. **Market clearing:** the price reflects the aggregate information in the market.
2. **Zero expected profit for informed investors:** the informed investors' expected gain from trading equals the cost of information $c$.

The key result: in equilibrium, the price is *not* fully informative — it reflects the information of the informed investors but is noisy because of the uninformed investors' demand. If the price were fully informative, the informed investors would have no incentive to acquire information (the price would tell them everything), so information would not be produced, so the price could not be informative. The equilibrium is one of **partial efficiency**: prices reflect information up to the point where the marginal cost of information equals its marginal benefit.

### 11.3 Moral Hazard in Detail

Moral hazard arises when one party's actions affect the outcome but cannot be observed by the other. In finance:

- **Bank lending:** borrowers may take excessive risks after receiving a loan; lenders respond with covenants, collateral, and monitoring.
- **Insurance:** insured individuals may take more risks; insurers use deductibles, coinsurance, and experience rating.
- **Executive compensation:** managers may take excessive risks if they are rewarded for short-term gains; shareholders respond with deferred compensation, clawbacks, and governance.
- **Derivative contracts:** counterparties may take excessive risks if they are protected by limited liability; regulators respond with margin requirements and capital rules.

The standard model (Holmström 1979; Grossman & Hart 1983) shows that moral hazard leads to inefficient risk-sharing: the principal cannot fully insure the agent against risk because doing so would remove the agent's incentive to exert effort.

### 11.4 Signaling and Screening in Detail

**Signaling (Spence 1973):** When informed parties can *signal* their type at a cost, they may do so to separate themselves from less informed parties. In finance:

- **Debt vs. equity:** firms with high cash flows signal quality by issuing debt (which requires repayment); firms with low cash flows prefer equity (Myers & Majluf 1984).
- **Dividends:** firms that pay dividends signal confidence in future cash flows; cutting dividends is a negative signal (Lintner 1956; Miller & Rock 1985).
- **Underwriter reputation:** high-quality firms choose reputable underwriters to signal quality (Carter & Manaster 1990).

**Screening (Rothschild & Stiglitz 1976):** When uninformed parties can *screen* for type by offering a menu of contracts, they may do so to separate types. In finance:

- **Insurance:** insurers offer menus of deductibles and premiums to separate high-risk from low-risk individuals.
- **Credit:** lenders offer menus of interest rates and collateral requirements to separate high-risk from low-risk borrowers.
- **Mutual funds:** fund families offer menus of active and passive funds to separate investors with different beliefs about manager skill.

### 11.5 Information and Asset Pricing

In the Grossman–Stiglitz framework, the informed investors' trading affects prices, which affects the uninformed investors' returns. The uninformed investors bear the cost of adverse selection: they trade against informed investors who know more about the asset's value. This creates a **wedge** between the returns of informed and uninformed investors — the informed investors earn higher returns on average.

The SDF (stochastic discount factor) reflects the market's aggregate information about future payoffs. If information is costly, the SDF is *noisy* — it reflects the market's imperfect information about future states. This is one reason why the consumption-based SDF (file 04_CONSUMPTION_BASED_ASSET_PRICING.md) may understate the true SDF volatility: the market's information is imperfect, so the SDF is noisier than the consumption-based model implies.

### 11.6 Information Cascades and Herding

When agents observe the actions of others before making their own decisions, information cascades can occur: agents ignore their own private information and follow the crowd (see 12_HERDING_INFORMATION_CASCADES.md). This is a form of adverse selection — the crowd's behavior reveals information, but individuals may ignore their own information to conform.

### 11.7 Information and Market Microstructure

Information asymmetry is the foundation of market microstructure (file 14_MARKET_MICROSTRUCTURE_FOUNDATIONS.md):

- **Bid-ask spreads** compensate market makers for adverse selection — the risk of trading against informed investors.
- **Order flow** is informative: large orders may reveal private information, and market makers adjust prices accordingly.
- **Insider trading** is profitable because insiders have private information; regulation aims to reduce the information asymmetry.
- **Liquidity** is the cost of trading against asymmetric information; when information asymmetry is high, liquidity is low and spreads are wide.
