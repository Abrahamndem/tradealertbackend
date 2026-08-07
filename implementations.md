# Alarttrade — Implementation Plan

## 📋 Project Summary

**4H MA Scanner & Smart Watchlist** — A cryptocurrency monitoring app that watches user-selected coins on the 4-hour timeframe, detects sequential trading setups (GCDW → Pivot Base 4 SAR + Ichimoku overlap), and notifies users when conditions are met. It is NOT a trading bot.

---

## Architecture Overview

```mermaid
graph TD
    A["Flutter Mobile App<br/>(iOS & Android)"] -->|REST API + WebSocket| B["Python FastAPI Backend"]
    B --> C["Scanner Engine<br/>(4H Candle Loop)"]
    C --> D["Indicator Engine<br/>(GCDW + Pivot Base 4)"]
    D --> E["Signal Engine<br/>(State Machine)"]
    E --> F["Quality Engine<br/>(Post-Signal Analysis)"]
    B --> G["PostgreSQL Database"]
    B --> H["Firebase Cloud Messaging"]
    H --> A
```

---

## Phase 1 — Flutter App Foundation

> [!IMPORTANT]
> Start here. Get a polished UI shell running with mock data before touching the backend.

### Tasks
- [ ] Initialize Flutter project with `flutter create`
- [ ] Set up folder structure (Feature-First / Domain-Driven)
- [ ] Install core dependencies: `flutter_riverpod`, `go_router`, `dio`, `web_socket_channel`
- [ ] Build **Binance-style dark theme** (`#0B0E11` bg, `#FCD535` accent, `#0ECB81` green, `#F6465D` red)
- [ ] Build **Watchlist Screen** (home) — coin list with color-coded signal status
- [ ] Build **Coin Details Screen** — signal info, quality score, passed/failed checks
- [ ] Build **Settings Screen** — theme toggle, notification preferences
- [ ] Build **Add Coin** flow — search + add to watchlist
- [ ] Wire up GoRouter navigation

### Folder Structure
```
lib/
 ├── main.dart
 ├── core/
 │   ├── theme/          # Dark/Light ThemeData
 │   ├── network/        # Dio client, WebSocket setup
 │   ├── constants/      # Colors, endpoints, typography
 │   └── widgets/        # Reusable buttons, icons, cards
 ├── features/
 │   ├── watchlist/
 │   │   ├── presentation/
 │   │   ├── providers/
 │   │   └── models/
 │   ├── coin_details/
 │   │   ├── presentation/
 │   │   ├── providers/
 │   │   └── widgets/
 │   └── settings/
 │       ├── presentation/
 │       └── providers/
 └── services/
     └── notification_service.dart
```

---

## Phase 2 — Python Backend Foundation

### Tasks
- [ ] Initialize FastAPI project with `uvicorn`
- [ ] Set up PostgreSQL with SQLAlchemy/Alembic migrations
- [ ] Define database models: `User`, `Watchlist`, `WatchlistCoin`, `Signal`, `QualityReport`
- [ ] Build REST API endpoints:
  - `POST /watchlist/coins` — Add coin
  - `DELETE /watchlist/coins/{symbol}` — Remove coin
  - `GET /watchlist` — Get watchlist with current states
  - `GET /coins/{symbol}/details` — Signal + quality report
  - `GET /coins/{symbol}/quality` — Quality analysis only
- [ ] Integrate Binance API for 4H kline (candlestick) data
- [ ] Set up background scheduler (APScheduler or Celery) for 4H scan loop

---

## Phase 3 — Indicator & Signal Engine (Critical Path)

> [!CAUTION]
> This is the core logic. The sequential state machine must be implemented exactly as specified in `critaria.md`. No shortcuts.

### State Machine

```mermaid
stateDiagram-v2
    [*] --> IDLE: Coin Added
    IDLE --> WAITING_RED: Start Monitoring
    WAITING_RED --> RED_DETECTED: Red GCDW Appears
    RED_DETECTED --> SETUP_PHASE: Green GCDW Follows Red
    SETUP_PHASE --> SIGNAL_ACTIVE: SAR dot ∩ Ichimoku Cloud
    SIGNAL_ACTIVE --> IDLE: Price > Previous High (Invalidated)
    SIGNAL_ACTIVE --> WAITING_RED: New GCDW Cycle (Expired)
    
    note right of IDLE: Coins already green with\nno preceding red = stay IDLE
    note right of SETUP_PHASE: No notification yet.\nWaiting for SAR+Cloud overlap
    note right of SIGNAL_ACTIVE: Color change + alarm +\npush notification sent
```

### Indicator Implementation
- [ ] **GCDW Calculator** — Compute Red/Green state from 4H candle data
- [ ] **Pivot Base 4 SAR + Ichimoku** — Compute:
  - Bearish Parabolic SAR dots
  - Ichimoku Cloud (Senkou Span A & B)
  - Detect overlap condition
- [ ] **Signal State Machine** — Enforce sequential logic:
  1. `IDLE` → Waiting for Red GCDW
  2. `RED_DETECTED` → Monitoring for Red→Green transition
  3. `SETUP_PHASE` → Monitoring for SAR + Cloud overlap
  4. `SIGNAL_ACTIVE` → Signal generated, monitoring for invalidation

### Invalidation Logic
- [ ] **Condition 1**: Price breaks above previous higher high → Remove signal, reset to IDLE
- [ ] **Condition 2**: New GCDW cycle forms → Expire signal, restart monitoring

---

## Phase 4 — Quality Analysis Module

> [!NOTE]
> Quality analysis is COMPLETELY INDEPENDENT of signal generation. It runs AFTER a signal is triggered and is for informational purposes only.

### Tasks
- [ ] Build quality analysis engine with pluggable check modules
- [ ] Implement initial checks:
  - Whale accumulation (on-chain data)
  - Liquidity depth (order book analysis)
  - Trading volume (24h volume vs average)
  - Holder distribution
  - Funding rate (perpetual futures)
  - Open interest
- [ ] Compute aggregate quality score
- [ ] Store results in `QualityReport` table
- [ ] Expose via API for Coin Details screen

---

## Phase 5 — Notifications & Alarms

### Tasks
- [ ] Set up Firebase Cloud Messaging (FCM) in Flutter
- [ ] Implement push notification sending from backend
- [ ] Format notification: "Trading Setup Detected — Coin: {SYMBOL} — Timeframe: 4H"
- [ ] Implement local alarm sound playback in Flutter
- [ ] Add notification preferences in Settings screen

---

## Phase 6 — Integration, Polish & Deploy

### Tasks
- [ ] Connect Flutter app to live backend API
- [ ] Implement WebSocket for real-time watchlist updates
- [ ] Add pull-to-refresh on watchlist
- [ ] Add loading skeletons and error states
- [ ] Test full signal flow end-to-end
- [ ] Performance optimization (caching, debouncing)
- [ ] Build APK / App Bundle for release

---

## Supported Markets (V1)

| Exchange | Type |
|----------|------|
| Binance Spot | CEX |
| Binance Alpha | CEX |
| Binance Smart Chain (BSC) | DEX |

---

## Key Design Decisions

1. **Sequential state machine** — Not parallel indicator checks. GCDW must go Red→Green first.
2. **Quality ≠ Signal** — Quality score never influences whether a signal fires.
3. **One signal per setup** — Only one active signal per coin at a time.
4. **Auto-invalidation** — Signals self-expire on price breakout or new GCDW cycle.
5. **4H only** — No multi-timeframe scanning in V1.
