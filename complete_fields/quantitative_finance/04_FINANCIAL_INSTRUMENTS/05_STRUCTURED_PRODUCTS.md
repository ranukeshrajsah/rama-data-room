---
title: "Structured Products: Principal-Protected, Reverse Convertibles, Autocallables, and Buffered Notes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/05_STRUCTURED_PRODUCTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Structured Products: Principal-Protected, Reverse Convertibles, Autocallables, and Buffered Notes

## 1. Overview

Structured products are complex securities that combine a derivative with a traditional security (bond, equity, or fund) to create customized payoff profiles. They are typically issued by banks and sold to retail and institutional investors through brokers. This file catalogs the major structured product types: principal-protected notes, reverse convertibles, autocallables, buffered notes, and other structured products. Pricing references the no-arbitrage framework of 01_NO_ARBITRAGE.md and the SDF machinery of 04_FINANCIAL_ECONOMICS.

## 2. Principal-Protected Notes (PPNs)

### 2.1 Structure

A principal-protected note is a structured product that guarantees the return of principal at maturity while offering participation in the upside of an underlying asset. The note is typically structured as a zero-coupon bond plus a call option on the underlying asset.

$$P_{PPN} = P_{bond} + P_{call},$$

where $P_{bond}$ is the present value of the principal (discounted at the risk-free rate) and $P_{call}$ is the value of a call option on the underlying asset.

### 2.2 Example

A 3-year PPN on the S&P 500 with 100% principal protection and 60% participation:

- **Principal:** $100 (guaranteed)
- **Participation:** 60% of the S&P 500's return
- **Maturity:** 3 years
- **Coupon:** 0%

The note's payoff at maturity is:

$$\text{Payoff} = 100 + 0.60 \times \max(S_T/S_0 - 1, 0) \times 100,$$

where $S_T$ is the S&P 500's value at maturity and $S_0$ is the initial value.

### 2.3 Pricing

PPNs are priced as a zero-coupon bond plus a call option. The cost of the call option reduces the yield; the investor accepts a lower yield in exchange for principal protection.

### 2.4 Risks

- **Credit risk:** the issuer may default; the principal guarantee is only as good as the issuer's credit.
- **Opportunity cost:** the investor accepts a lower yield in exchange for principal protection.
- **Liquidity risk:** PPNs are typically illiquid; they cannot be easily sold before maturity.

## 3. Reverse Convertibles

### 3.1 Structure

A reverse convertible is a structured product that pays a high coupon but exposes the investor to downside risk on the underlying asset. The note is typically structured as a high-coupon bond plus a put option sold by the investor.

$$P_{RC} = P_{bond} - P_{put},$$

where $P_{bond}$ is the present value of the high coupon payments and $P_{put}$ is the value of a put option on the underlying asset.

### 3.2 Example

A 1-year reverse convertible on a stock with a 10% coupon and a 20% barrier:

- **Coupon:** 10% per year (paid quarterly)
- **Barrier:** 20% below the initial stock price
- **Maturity:** 1 year

The note's payoff at maturity is:

$$\text{Payoff} = \begin{cases} 100 + \text{coupons} & \text{if } S_T \ge 0.80 S_0 \\ 100 \times S_T/S_0 + \text{coupons} & \text{if } S_T < 0.80 S_0 \end{cases}$$

If the stock price falls below the barrier, the investor receives the stock's return (which can be negative) plus the coupons.

### 3.3 Pricing

Reverse convertibles are priced as a high-coupon bond minus a put option. The high coupon compensates the investor for the downside risk; the put option is sold by the investor, which reduces the note's value.

### 3.4 Risks

- **Downside risk:** the investor is exposed to the underlying asset's downside risk; if the asset's price falls below the barrier, the investor loses money.
- **Credit risk:** the issuer may default; the coupon is only as good as the issuer's credit.
- **Liquidity risk:** reverse convertibles are typically illiquid; they cannot be easily sold before maturity.

## 4. Autocallables

### 4.1 Structure

An autocallable is a structured product that is automatically called (redeemed) if the underlying asset's price reaches a predetermined level on a call date. If the asset's price does not reach the call level, the note continues to the next call date.

$$\text{Payoff at call date} = \begin{cases} 100 + \text{coupon} & \text{if } S_t \ge \text{call level} \\ 100 & \text{otherwise} \end{cases}$$

### 4.2 Example

A 3-year autocallable on the S&P 500 with a 10% coupon and a 100% call level:

- **Coupon:** 10% per year (paid annually)
- **Call level:** 100% of the initial S&P 500 price
- **Call dates:** annually for 3 years

If the S&P 500 is above its initial level on any call date, the note is called and the investor receives 110% (100% principal + 10% coupon). If the S&P 500 is below its initial level on all call dates, the note matures and the investor receives 100% plus the coupons.

### 4.3 Pricing

Autocallables are priced as a series of options: each call date is a separate option that allows the issuer to redeem the note if the underlying asset's price reaches the call level. The investor receives a high coupon in exchange for giving the issuer the option to call the note.

### 4.4 Risks

- **Opportunity cost:** the investor may miss out on upside if the note is called early.
- **Credit risk:** the issuer may default; the coupon is only as good as the issuer's credit.
- **Liquidity risk:** autocallables are typically illiquid; they cannot be easily sold before maturity.

## 5. Buffered Notes

### 5.1 Structure

A buffered note is a structured product that offers downside protection up to a certain level (the "buffer") while allowing the investor to participate in the upside of the underlying asset. The buffer is typically 10–30%.

$$\text{Payoff} = 100 + \text{participation} \times \max(S_T/S_0 - 1, 0) \times 100 - \max(-(S_T/S_0 - 1 + \text{buffer}), 0) \times 100$$

If the underlying asset's price falls by less than the buffer, the investor receives 100% (no loss). If the asset's price falls by more than the buffer, the investor loses the excess.

### 5.2 Example

A 3-year buffered note on the S&P 500 with a 20% buffer and 80% participation:

- **Buffer:** 20% (investor is protected up to a 20% decline)
- **Participation:** 80% of the S&P 500's upside
- **Maturity:** 3 years

If the S&P 500 falls by 10%, the investor receives 100% (no loss). If the S&P 500 falls by 30%, the investor loses 10% (the excess over the buffer). If the S&P 500 rises by 10%, the investor receives 108% (100% + 80% of the 10% upside).

### 5.3 Pricing

Buffered notes are priced as a zero-coupon bond plus a call option minus a put option. The buffer is created by selling a put option; the participation is created by buying a call option.

### 5.4 Risks

- **Downside risk:** the investor is exposed to the underlying asset's downside risk beyond the buffer.
- **Credit risk:** the issuer may default; the buffer is only as good as the issuer's credit.
- **Liquidity risk:** buffered notes are typically illiquid; they cannot be easily sold before maturity.

## 6. Other Structured Products

### 6.1 Dual Currency Notes

Dual currency notes pay a high coupon in one currency and return principal in another currency. They are used to hedge currency risk or to speculate on currency movements.

### 6.2 Range Accrual Notes

Range accrual notes pay a high coupon if the underlying asset's price stays within a predetermined range. If the price moves outside the range, the coupon is reduced or eliminated.

### 6.3 Snowball Notes

Snowball notes are autocallable notes that pay a high coupon if the underlying asset's price stays above a certain level. If the price falls below the level, the note is called and the investor receives a reduced principal.

## 7. The Role of Structured Products

Structured products are used for three main purposes:

1. **Customization:** they allow investors to customize their risk-return profile.
2. **Hedging:** they allow investors to hedge specific risks (e.g., downside risk, currency risk).
3. **Yield enhancement:** they allow investors to earn a higher yield in exchange for accepting additional risk.

## 8. The Risks of Structured Products

- **Credit risk:** structured products are typically issued by banks; the investor is exposed to the issuer's credit risk.
- **Liquidity risk:** structured products are typically illiquid; they cannot be easily sold before maturity.
- **Complexity risk:** structured products are complex; investors may not fully understand the risks.
- **Counterparty risk:** structured products are typically OTC; the investor is exposed to the counterparty's credit risk.

## 9. Comparative Summary

| Product | Payoff | Key risk | Use |
|---|---|---|---|
| PPN | Principal + participation | Credit, opportunity cost | Principal protection, upside participation |
| Reverse convertible | High coupon + downside risk | Downside, credit | Yield enhancement, downside risk |
| Autocallable | High coupon + call option | Opportunity cost, credit | Yield enhancement, early redemption |
| Buffered note | Participation + buffer | Downside, credit | Downside protection, upside participation |
| Dual currency | High coupon + currency risk | Currency, credit | Currency hedging, speculation |
| Range accrual | High coupon + range risk | Range, credit | Yield enhancement, range protection |
| Snowball | High coupon + barrier risk | Barrier, credit | Yield enhancement, barrier protection |

## 10. Canonical References

- Hull, J. C., *Options, Futures, and Other Derivatives* (structured products).
- Black, F., & Scholes, M. (1973), "The Pricing of Options and Corporate Liabilities," *Journal of Political Economy* 81.
- Merton, R. C. (1973), "Theory of Rational Option Pricing," *Bell Journal of Economics and Management Science* 4.
- Cox, J. C., Ross, S. A., & Rubinstein, M. (1979), "Option Pricing: A Simplified Approach," *Journal of Financial Economics* 7.
- Fama, E. F., & French, K. R. (1993), "Common Risk Factors in the Returns on Stocks and Bonds," *Journal of Financial Economics* 33.
- Gorton, G. B., & Metrick, A. (2012), "Securitized Banking and the Run on Repo," *Journal of Financial Economics* 104.

## 11. Deeper Analysis of Structured Products

### 11.1 Principal-Protected Notes in Detail

A principal-protected note is a structured product that guarantees the return of principal at maturity while offering participation in the upside of an underlying asset. The note is typically structured as a zero-coupon bond plus a call option on the underlying asset.

$$P_{PPN} = P_{bond} + P_{call},$$

where $P_{bond}$ is the present value of the principal (discounted at the risk-free rate) and $P_{call}$ is the value of a call option on the underlying asset.

A 3-year PPN on the S&P 500 with 100% principal protection and 60% participation:

- **Principal:** $100 (guaranteed)
- **Participation:** 60% of the S&P 500's return
- **Maturity:** 3 years
- **Coupon:** 0%

The note's payoff at maturity is:

$$\text{Payoff} = 100 + 0.60 \times \max(S_T/S_0 - 1, 0) \times 100,$$

where $S_T$ is the S&P 500's value at maturity and $S_0$ is the initial value.

PPNs are priced as a zero-coupon bond plus a call option. The cost of the call option reduces the yield; the investor accepts a lower yield in exchange for principal protection.

### 11.2 Reverse Convertibles in Detail

A reverse convertible is a structured product that pays a high coupon but exposes the investor to downside risk on the underlying asset. The note is typically structured as a high-coupon bond plus a put option sold by the investor.

$$P_{RC} = P_{bond} - P_{put},$$

where $P_{bond}$ is the present value of the high coupon payments and $P_{put}$ is the value of a put option on the underlying asset.

A 1-year reverse convertible on a stock with a 10% coupon and a 20% barrier:

- **Coupon:** 10% per year (paid quarterly)
- **Barrier:** 20% below the initial stock price
- **Maturity:** 1 year

The note's payoff at maturity is:

$$\text{Payoff} = \begin{cases} 100 + \text{coupons} & \text{if } S_T \ge 0.80 S_0 \\ 100 \times S_T/S_0 + \text{coupons} & \text{if } S_T < 0.80 S_0 \end{cases}$$

If the stock price falls below the barrier, the investor receives the stock's return (which can be negative) plus the coupons.

Reverse convertibles are priced as a high-coupon bond minus a put option. The high coupon compensates the investor for the downside risk; the put option is sold by the investor, which reduces the note's value.

### 11.3 Autocallables in Detail

An autocallable is a structured product that is automatically called (redeemed) if the underlying asset's price reaches a predetermined level on a call date. If the asset's price does not reach the call level, the note continues to the next call date.

$$\text{Payoff at call date} = \begin{cases} 100 + \text{coupon} & \text{if } S_t \ge \text{call level} \\ 100 & \text{otherwise} \end{cases}$$

A 3-year autocallable on the S&P 500 with a 10% coupon and a 100% call level:

- **Coupon:** 10% per year (paid annually)
- **Call level:** 100% of the initial S&P 500 price
- **Call dates:** annually for 3 years

If the S&P 500 is above its initial level on any call date, the note is called and the investor receives 110% (100% principal + 10% coupon). If the S&P 500 is below its initial level on all call dates, the note matures and the investor receives 100% plus the coupons.

Autocallables are priced as a series of options: each call date is a separate option that allows the issuer to redeem the note if the underlying asset's price reaches the call level. The investor receives a high coupon in exchange for giving the issuer the option to call the note.

### 11.4 Buffered Notes in Detail

A buffered note is a structured product that offers downside protection up to a certain level (the "buffer") while allowing the investor to participate in the upside of the underlying asset. The buffer is typically 10–30%.

$$\text{Payoff} = 100 + \text{participation} \times \max(S_T/S_0 - 1, 0) \times 100 - \max(-(S_T/S_0 - 1 + \text{buffer}), 0) \times 100$$

If the underlying asset's price falls by less than the buffer, the investor receives 100% (no loss). If the asset's price falls by more than the buffer, the investor loses the excess.

A 3-year buffered note on the S&P 500 with a 20% buffer and 80% participation:

- **Buffer:** 20% (investor is protected up to a 20% decline)
- **Participation:** 80% of the S&P 500's upside
- **Maturity:** 3 years

If the S&P 500 falls by 10%, the investor receives 100% (no loss). If the S&P 500 falls by 30%, the investor loses 10% (the excess over the buffer). If the S&P 500 rises by 10%, the investor receives 108% (100% + 80% of the 10% upside).

Buffered notes are priced as a zero-coupon bond plus a call option minus a put option. The buffer is created by selling a put option; the participation is created by buying a call option.

### 11.5 Other Structured Products

- **Dual currency notes:** pay a high coupon in one currency and return principal in another currency. They are used to hedge currency risk or to speculate on currency movements.
- **Range accrual notes:** pay a high coupon if the underlying asset's price stays within a predetermined range. If the price moves outside the range, the coupon is reduced or eliminated.
- **Snowball notes:** autocallable notes that pay a high coupon if the underlying asset's price stays above a certain level. If the price falls below the level, the note is called and the investor receives a reduced principal.

### 11.6 The Role of Structured Products

Structured products are used for three main purposes:

1. **Customization:** they allow investors to customize their risk-return profile.
2. **Hedging:** they allow investors to hedge specific risks (e.g., downside risk, currency risk).
3. **Yield enhancement:** they allow investors to earn a higher yield in exchange for accepting additional risk.

### 11.7 The Risks of Structured Products

- **Credit risk:** structured products are typically issued by banks; the investor is exposed to the issuer's credit risk.
- **Liquidity risk:** structured products are typically illiquid; they cannot be easily sold before maturity.
- **Complexity risk:** structured products are complex; investors may not fully understand the risks.
- **Counterparty risk:** structured products are typically OTC; the investor is exposed to the counterparty's credit risk.
