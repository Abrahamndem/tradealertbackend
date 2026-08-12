# Alarttrade Backend (4H MA Scanner & Smart Watchlist)

## Overview
Welcome to the backend repository for the **Alarttrade** platform. This repository powers the core scanning engine, API, and notifications system for the Alarttrade mobile application. 

**📱 Mobile Application Repository:** You can view the front-end mobile application that interacts with this backend here: [Alarttrade Mobile App](https://github.com/Abrahamndem/alartmoblie.git)

## Main Purpose
The main purpose of the Alarttrade application is to act as a **4H MA Scanner & Smart Watchlist**. It is a cryptocurrency monitoring application designed to continuously monitor a manually created watchlist of coins using a predefined 4-hour trading strategy. 

**Important Note:** The application is **NOT** a trading bot. It does not execute trades, provide financial advice, or automatically buy or sell cryptocurrencies. Its sole responsibility is to monitor coins, detect predefined technical conditions (specifically Red-to-Green GCDW sequences and Bearish Parabolic SAR dot overlaps with the Ichimoku Cloud on the 4H timeframe), notify the user immediately when those conditions are met, and provide additional market-quality analysis as a decision support tool.

## Key Objectives & Features
* **Manual Watchlists:** Users can manually select and curate the list of coins they wish to monitor.
* **4-Hour Timeframe Exclusivity:** The scanner strictly operates on a 4-hour (4H) timeframe to identify reliable setups.
* **Predefined Trading Setups:** Utilizes specific sequential conditions, starting with GCDW (Red to Green transition) followed by Pivot Base 4 EMA + BB + SAR validations.
* **Real-time Notifications:** Sends instant push notifications and alarms immediately after the trading criteria are confirmed.
* **Active Setup Tracking:** Tracks and highlights active trading opportunities until they are explicitly invalidated (e.g., price breaks previous high or a new GCDW cycle starts).
* **Quality Analysis Engine:** Runs independent quality checks (like volume, liquidity depth, market cap) *after* a signal is triggered, giving users deeper insight into the asset without affecting the trigger logic itself.
* **Supported Markets:** Capable of scanning Binance Spot, Binance Alpha, and Binance Smart Chain (BSC) markets.

## System Architecture
The backend is built with **FastAPI (Python)**, utilizing an SQLite database (extensible to PostgreSQL) and background scheduled tasks to process market data and evaluate the state machine rules for each coin.

* **REST API:** Handles authentication, watchlist management, and exposes signal histories and quality reports.
* **Scanner & Indicator Engines:** Periodically fetch the latest 4H candles (via Binance / CoinGecko APIs) and calculate technical indicators like GCDW and Parabolic SAR.
* **Signal Engine (State Machine):** A strict sequential rule-based engine that transitions states (e.g., waiting for Red GCDW -> waiting for Green GCDW -> confirming PSAR overlap) and generates signals.
* **Quality Engine:** Fetches additional market-quality metrics for a newly generated signal.
* **Notification Engine:** Dispatches alerts to user devices when a valid setup is detected.

## Getting Started (Local Development)
1. **Clone the repository:**
   ```bash
   git clone https://github.com/Abrahamndem/tradealertbackend.git
   cd tradealertbackend
   ```
2. **Set up the virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or `venv\Scripts\activate` on Windows
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Configuration:**
   Copy the `.env.example` file to `.env` and fill in the required API keys (Binance, CoinGecko, Firebase credentials).
   ```bash
   cp .env.example .env
   ```
5. **Database Initialization:**
   ```bash
   python update_db.py
   # OR
   python migrate.py
   ```
6. **Run the server:**
   ```bash
   uvicorn main:app --reload
   ```

## Design Principles
* **State-Machine Architecture:** Robust handling of setup phases to ensure strict adherence to trading rules.
* **Modular Engine:** Clean separation of trading logic, quality evaluation, and notification delivery.
* **One Active Signal Per Setup:** Avoids spamming users with redundant alerts for the same cycle.

## Future Enhancements
* Multi-timeframe scanning.
* Telegram, Discord, and Email alerts integration.
* AI-assisted quality scoring.
* Web dashboard extension.
