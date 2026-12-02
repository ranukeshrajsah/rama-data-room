---
title: "Commodity Instruments: Futures, Forwards, ETFs, ETCs, and Physical Commodities"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/07_COMMODITY_INSTRUMENTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Commodity Instruments: Futures, Forwards, ETFs, ETCs, and Physical Commodities

## 1. Overview

Commodity instruments provide exposure to the prices of physical commodities — energy (oil, natural gas, coal), metals (gold, silver, copper, aluminum), and agricultural products (wheat, corn, soybeans, coffee, sugar, cotton). They are used for hedging, speculation, and arbitrage. This file catalogs the major commodity instruments: futures, forwards, exchange-traded funds (ETFs), exchange-traded commodities (ETCs), and physical commodities. Pricing references the no-arbitrage framework of 01_NO_ARBITRAGE.md and the storage and convenience-yield theory of commodities.

## 2. Commodity Futures

### 2.1 Structure

Commodity futures are standardized contracts to buy or sell a commodity at a predetermined price on a future date. They are traded on exchanges (e.g., CME, ICE, NYMEX) and are cleared by a central counterparty.

- **Contract size:** each futures contract represents a specific quantity of the commodity (e.g., 1,000 barrels of oil, 5,000 bushels of corn).
- **Delivery:** most futures contracts are settled by delivery of the commodity, but many are settled in cash (especially financial futures).
- **Margining:** futures positions are marked to market daily; gains and losses are settled daily.

### 2.2 Pricing

The futures price is determined by the cost of carry:

$$F = S_0 \cdot e^{(r + c - y)T},$$

where $S_0$ is the spot price, $r$ is the risk-free rate, $c$ is the storage cost, and $y$ is the convenience yield (the benefit of holding the physical commodity).

The convenience yield is the key driver of commodity futures prices: it reflects the benefit of having the commodity available when needed (e.g., to avoid production disruptions). When convenience yields are high, futures prices are low (backwardation); when convenience yields are low, futures prices are high (contango).

### 2.3 Uses

- **Hedging:** producers and consumers use futures to lock in prices for commodities.
- **Speculation:** traders use futures to bet on commodity price movements.
- **Arbitrage:** traders use futures to exploit price discrepancies between the futures and spot markets.

## 3. Commodity Forwards

### 3.1 Structure

Commodity forwards are over-the-counter contracts to buy or sell a commodity at a predetermined price on a future date. They are customized to the needs of the parties and are not cleared by a central counterparty.

### 3.2 Uses

- **Hedging:** producers and consumers use forwards to lock in prices for commodities.
- **Speculation:** traders use forwards to bet on commodity price movements.
- **Arbitrage:** traders use forwards to exploit price discrepancies between the forwards and spot markets.

## 4. Commodity ETFs and ETCs

### 4.1 Commodity ETFs

Commodity ETFs are exchange-traded funds that provide exposure to commodity prices. They are typically structured as futures-based ETFs (the ETF holds futures contracts) or physically-backed ETFs (the ETF holds the physical commodity).

- **Futures-based ETFs:** the ETF holds futures contracts; the ETF's return is the return on the futures contracts (which may differ from the spot price return due to contango and backwardation).
- **Physically-backed ETFs:** the ETF holds the physical commodity; the ETF's return is the return on the physical commodity (which includes storage costs and convenience yields).

### 4.2 Exchange-Traded Commodities (ETCs)

ETCs are similar to ETFs but are structured as debt securities rather than funds. They are typically used for commodities that cannot be held physically (e.g., electricity, carbon credits).

### 4.3 Pricing

Commodity ETFs and ETCs are priced off the commodity's price. Futures-based ETFs are priced off the futures price; physically-backed ETFs are priced off the spot price.

## 5. Physical Commodities

### 5.1 Energy Commodities

- **Crude oil:** the most important energy commodity; it is used to produce gasoline, diesel, and other petroleum products.
- **Natural gas:** used for heating, electricity generation, and industrial processes.
- **Coal:** used for electricity generation and industrial processes.
- **Electricity:** used for electricity generation; it is typically traded in regional markets.

### 5.2 Metal Commodities

- **Gold:** used for jewelry, investment, and industrial purposes.
- **Silver:** used for jewelry, investment, and industrial purposes.
- **Copper:** used for electrical wiring, plumbing, and industrial processes.
- **Aluminum:** used for transportation, construction, and packaging.
- **Platinum and palladium:** used for catalytic converters, jewelry, and investment.

### 5.3 Agricultural Commodities

- **Wheat:** used for bread, pasta, and other food products.
- **Corn:** used for food, feed, and ethanol.
- **Soybeans:** used for food, feed, and biofuels.
- **Coffee:** used for coffee and other beverages.
- **Sugar:** used for food and beverages.
- **Cotton:** used for textiles and clothing.

## 6. The Role of Commodities in the Economy

Commodities are the foundation of the economy: they are used to produce goods and services, and their prices affect inflation, economic growth, and monetary policy. Commodity price shocks can have significant effects on the economy: oil price shocks can cause recessions, and food price shocks can cause inflation.

## 7. The Role of Commodities in Portfolio Management

Commodities are used in portfolio management for three main purposes:

1. **Diversification:** commodities have low correlation with stocks and bonds, so they can reduce portfolio risk.
2. **Inflation hedging:** commodities are a hedge against inflation because their prices rise with inflation.
3. **Speculation:** traders use commodities to bet on commodity price movements.

## 8. The Risks of Commodity Instruments

- **Price risk:** commodity prices are volatile; they can rise or fall sharply.
- **Contango and backwardation risk:** futures-based ETFs can lose money if the futures curve is in contango (futures prices are higher than spot prices).
- **Storage risk:** physically-backed ETFs are exposed to storage costs and the risk of theft or damage.
- **Credit risk:** commodity forwards and futures are exposed to counterparty risk.
- **Liquidity risk:** commodity markets can be illiquid, especially for less-traded commodities.

## 9. Comparative Summary

| Instrument | Underlying | Payoff | Use |
|---|---|---|---|
| Commodity futures | Commodity | $S_T - F$ | Hedging, speculation, arbitrage |
| Commodity forwards | Commodity | $S_T - F$ | Hedging, speculation, arbitrage |
| Commodity ETFs | Commodity | Commodity return | Diversification, inflation hedging |
| Commodity ETCs | Commodity | Commodity return | Diversification, inflation hedging |
| Physical commodities | Commodity | Commodity return | Diversification, inflation hedging |

## 10. Canonical References

- Hull, J. C., *Options, Futures, and Other Derivatives* (commodity futures).
- Gorton, G. B., & Rouwenhorst, K. G. (2006), "Facts and Fantasies about Commodity Futures," *Financial Analysts Journal* 62.
- Erb, C. B., & Harvey, C. R. (2006), "The Strategic and Tactical Value of Commodity Futures," *Financial Analysts Journal* 62.
- Fama, E. F., & French, K. R. (1993), "Common Risk Factors in the Returns on Stocks and Bonds," *Journal of Financial Economics* 33.
- Björk, T., *Arbitrage Theory in Continuous Time* (commodity pricing).

## 11. Deeper Analysis of Commodity Instruments

### 11.1 Commodity Futures Pricing in Detail

Commodity futures are standardized contracts to buy or sell a commodity at a predetermined price on a future date. They are traded on exchanges (e.g., CME, ICE, NYMEX) and are cleared by a central counterparty.

- **Contract size:** each futures contract represents a specific quantity of the commodity (e.g., 1,000 barrels of oil, 5,000 bushels of corn).
- **Delivery:** most futures contracts are settled by delivery of the commodity, but many are settled in cash (especially financial futures).
- **Margining:** futures positions are marked to market daily; gains and losses are settled daily.

The futures price is determined by the cost of carry:

$$F = S_0 \cdot e^{(r + c - y)T},$$

where $S_0$ is the spot price, $r$ is the risk-free rate, $c$ is the storage cost, and $y$ is the convenience yield (the benefit of holding the physical commodity).

The convenience yield is the key driver of commodity futures prices: it reflects the benefit of having the commodity available when needed (e.g., to avoid production disruptions). When convenience yields are high, futures prices are low (backwardation); when convenience yields are low, futures prices are high (contango).

### 11.2 Commodity Forwards in Detail

Commodity forwards are over-the-counter contracts to buy or sell a commodity at a predetermined price on a future date. They are customized to the needs of the parties and are not cleared by a central counterparty.

- **Long position:** agrees to buy the commodity at the forward price $F$.
- **Short position:** agrees to sell the commodity at the forward price $F$.
- **Payoff at maturity:** long = $S_T - F$, short = $F - S_T$, where $S_T$ is the spot price at maturity.

### 11.3 Commodity ETFs and ETCs in Detail

Commodity ETFs are exchange-traded funds that provide exposure to commodity prices. They are typically structured as futures-based ETFs (the ETF holds futures contracts) or physically-backed ETFs (the ETF holds the physical commodity).

- **Futures-based ETFs:** the ETF holds futures contracts; the ETF's return is the return on the futures contracts (which may differ from the spot price return due to contango and backwardation).
- **Physically-backed ETFs:** the ETF holds the physical commodity; the ETF's return is the return on the physical commodity (which includes storage costs and convenience yields).

ETCs are similar to ETFs but are structured as debt securities rather than funds. They are typically used for commodities that cannot be held physically (e.g., electricity, carbon credits).

Commodity ETFs and ETCs are priced off the commodity's price. Futures-based ETFs are priced off the futures price; physically-backed ETFs are priced off the spot price.

### 11.4 Physical Commodities in Detail

- **Energy commodities:** crude oil, natural gas, coal, and electricity. Crude oil is the most important energy commodity; it is used to produce gasoline, diesel, and other petroleum products. Natural gas is used for heating, electricity generation, and industrial processes. Coal is used for electricity generation and industrial processes. Electricity is typically traded in regional markets.
- **Metal commodities:** gold, silver, copper, aluminum, platinum, and palladium. Gold is used for jewelry, investment, and industrial purposes. Silver is used for jewelry, investment, and industrial purposes. Copper is used for electrical wiring, plumbing, and industrial processes. Aluminum is used for transportation, construction, and packaging. Platinum and palladium are used for catalytic converters, jewelry, and investment.
- **Agricultural commodities:** wheat, corn, soybeans, coffee, sugar, and cotton. Wheat is used for bread, pasta, and other food products. Corn is used for food, feed, and ethanol. Soybeans are used for food, feed, and biofuels. Coffee is used for coffee and other beverages. Sugar is used for food and beverages. Cotton is used for textiles and clothing.

### 11.5 The Role of Commodities in the Economy

Commodities are the foundation of the economy: they are used to produce goods and services, and their prices affect inflation, economic growth, and monetary policy. Commodity price shocks can have significant effects on the economy: oil price shocks can cause recessions, and food price shocks can cause inflation.

### 11.6 The Role of Commodities in Portfolio Management

Commodities are used in portfolio management for three main purposes:

1. **Diversification:** commodities have low correlation with stocks and bonds, so they can reduce portfolio risk.
2. **Inflation hedging:** commodities are a hedge against inflation because their prices rise with inflation.
3. **Speculation:** traders use commodities to bet on commodity price movements.

### 11.7 The Risks of Commodity Instruments

- **Price risk:** commodity prices are volatile; they can rise or fall sharply.
- **Contango and backwardation risk:** futures-based ETFs can lose money if the futures curve is in contango (futures prices are higher than spot prices).
- **Storage risk:** physically-backed ETFs are exposed to storage costs and the risk of theft or damage.
- **Credit risk:** commodity forwards and futures are exposed to counterparty risk.
- **Liquidity risk:** commodity markets can be illiquid, especially for less-traded commodities.
