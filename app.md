```md
# 4H MA Scanner & Smart Watchlist
## Software Requirements Specification (SRS)
### Version 1.0

---

# Introduction

## Purpose

The 4H MA Scanner & Smart Watchlist is a cryptocurrency monitoring application designed to continuously monitor a manually created watchlist of coins using a predefined 4-hour trading strategy.

The application is **NOT** a trading bot.

It does not execute trades, provide financial advice, or automatically buy or sell cryptocurrencies.

Its sole responsibility is to monitor coins, detect predefined technical conditions, notify the user when those conditions are met, and optionally provide additional market-quality analysis.

---

# Objectives

The application shall:

- Allow users to manually create watchlists.
- Monitor only user-selected coins.
- Scan exclusively on the 4-hour timeframe.
- Detect predefined trading setups.
- Send notifications immediately after confirmation.
- Highlight active trading opportunities.
- Remove expired opportunities automatically.
- Provide optional quality analysis.

---

# Version 1 Scope

## Included

- Manual watchlists
- 4H timeframe
- GCDW indicator
- Pivot Base 4 EMA + BB + SAR indicator
- Notification system
- Alarm
- Active signal highlighting
- Quality analysis
- Automatic signal invalidation

## Not Included

- Automated trading
- Portfolio management
- AI predictions
- Profit tracking
- Position sizing

---

# Supported Markets

Version 1 supports:

- Binance Spot
- Binance Alpha
- Binance Smart Chain (BSC)

Future versions may support additional exchanges.

---

# Watchlist

Users manually add coin tickers.

Example:

- BTC
- ETH
- PEPE
- BONK
- DOGE

The application never recommends coins.

---

# Timeframe

The scanner only works on:

- 4 Hour (4H)

No additional timeframe is considered.

---

# Indicators

## Indicator One

### GCDW

States

- Red
- Green

Purpose

Determines where the coin is in the setup sequence.

---

## Indicator Two

### Pivot Base 4 EMA + BB + SAR

Enabled

- Bearish Parabolic SAR Dots
- Ichimoku Cloud

Disabled

- T-Line EMA
- Short EMA
- Medium EMA
- Long EMA
- Moving Average
- High Band
- Low Band
- Tenkan
- Kijun
- Chikou
- Senkou
- Plot Background

---

# 4H Trading Criteria

The 4-hour trading criteria shall operate as a sequential rule-based process and not as an independent indicator check. Every coin added to the watchlist must first be monitored exclusively on the 4-hour timeframe. The scanner shall initially observe the GCDW indicator and only begin tracking a coin once a valid Red GCDW signal has appeared. A coin that is already showing Green without a preceding Red signal must not be considered eligible and should remain inactive until a new Red GCDW is detected. After the Red GCDW has been identified, the scanner shall continue monitoring the coin until the GCDW changes from Red to Green, with the Green signal being valid only if it directly follows the monitored Red signal. Once this Red-to-Green transition has occurred, the coin enters the setup phase, but no notification or color change shall occur at this stage. The scanner must then evaluate the second indicator, Pivot Base 4 EMA + BB + SAR, with all unnecessary components disabled, leaving only the Bearish Parabolic SAR dots and the Ichimoku Cloud enabled. The trading setup is considered valid only when a Bearish Parabolic SAR dot overlaps or coincides with the Ichimoku Cloud after the confirmed Red-to-Green GCDW transition. If the Green signal occurs without this overlap, or if the Parabolic SAR dots appear without the Ichimoku Cloud, or the Ichimoku Cloud appears without the Parabolic SAR dots, the setup remains incomplete and no signal shall be generated. Only when all required conditions occur in the correct sequence—Red GCDW, followed by Green GCDW, followed by the overlap of the Bearish Parabolic SAR dots and the Ichimoku Cloud—shall the application trigger the trading signal by changing the coin's color, displaying the signal icon, playing the configured alarm, and sending a notification to the user. The color change represents only that the trading criteria have been satisfied and does not indicate the quality of the opportunity. After the notification has been generated, the highlighted signal shall remain active until one of the defined invalidation conditions occurs. The first invalidation condition is when price breaks above the previous higher high that existed before or at the time of the setup, indicating that the trading opportunity has been missed, at which point the signal shall be removed and the coin reset. The second invalidation condition is when a completely new GCDW cycle forms after the active setup, meaning the previous signal has expired and should no longer be monitored. Throughout this entire process, the quality analysis module—including metrics such as whale accumulation, liquidity depth, future token unlocks, volume, holder distribution, funding, or any other market-quality metrics—shall not influence the generation of the trading signal. These quality metrics are evaluated only after the trading criteria have been satisfied and are presented to the user when the highlighted coin is selected, serving purely as additional decision-support information while remaining completely independent of the core 4-hour trading criteria.

---

# Signal Generation

When all trading criteria are satisfied:

The application shall:

- Change the coin color
- Display a signal icon
- Play an alarm
- Send a push notification
- Save the signal timestamp

Only one active signal shall exist for a setup.

---

# Quality Analysis

Quality analysis is completely independent of trading signals.

Possible checks include:

- Whale accumulation
- Liquidity depth
- Future token unlock
- Trading volume
- Holder distribution
- Funding rate
- Open interest
- Exchange concentration
- Volatility
- Additional metrics

The quality score never determines whether a signal is generated.

---

# Signal Removal

The active signal remains visible until one of the following occurs.

## Condition One

Price breaks above the previous higher high.

Result

- Remove highlight
- Remove active signal
- Reset monitoring

## Condition Two

A completely new GCDW cycle replaces the existing setup.

Result

- Expire previous signal
- Restart monitoring

---

# User Interface

## Home Screen

Displays

- Watchlist
- Coin Symbol
- Active Signal Color
- Search
- Add Coin Button

Example

🟢 PEPE

⚪ DOGE

⚪ BTC

🔴 BONK

---

## Coin Details

Displays

- Signal Time
- Quality Score
- Passed Checks
- Failed Checks

Charts are optional.

---

# Notifications

When a valid setup occurs

Notification

Trading Setup Detected

Coin: PEPE

Timeframe: 4H

Tap to View Quality Analysis

The application shall also play an alarm.

---

# System Architecture

Android App

↓

REST API

↓

Watchlist Service

↓

Scanner Engine

↓

Indicator Engine

↓

Signal Engine

↓

Quality Engine

↓

Database

---

# Scanner Workflow

1. Load Watchlist
2. Retrieve latest 4H candle
3. Calculate GCDW
4. Calculate Pivot Base 4 EMA + BB + SAR
5. Evaluate trading criteria
6. Trigger signal if valid
7. Save signal
8. Run quality analysis
9. Update active watchlist
10. Remove invalid signals

---

# Database Design

## User

- id
- name
- email

## Watchlist

- id
- user_id

## WatchlistCoin

- symbol
- exchange
- state
- color
- signal_time

## Signal

- id
- coin
- created_at
- expired_at
- status

## QualityReport

- signal_id
- score
- passed_checks
- failed_checks

---

# Future Enhancements

- Multiple watchlists
- Multiple strategies
- Multi-timeframe scanning
- Telegram notifications
- Discord notifications
- Email alerts
- Web dashboard
- Signal history
- AI-assisted quality scoring
- Analytics
- Cloud synchronization

---

# Design Principles

- Manual coin selection.
- Strategy-based signal generation.
- Independent quality analysis.
- State-machine architecture.
- One active signal per setup.
- Modular and extensible rule engine.
- Separation of trading logic from quality evaluation.
```
