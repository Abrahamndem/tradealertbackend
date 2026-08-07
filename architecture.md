# Alarttrade Application Architecture

## Tech Stack Overview
As defined in the project scope:
- **Frontend:** Flutter (Mobile App - iOS & Android)
- **Backend:** Python (FastAPI/Django/Flask - handling indicator computation and market data)
- **Database:** PostgreSQL
- **Notifications:** Firebase Cloud Messaging (FCM) & Native Push

## Flutter App Architecture

We will use a **Feature-First (Domain-Driven)** architecture. This keeps the codebase highly scalable and easy to maintain as we add more indicators and screens.

### 1. Core Libraries
- **State Management:** `flutter_riverpod` (Modern, safe, and scalable)
- **Routing:** `go_router` (Declarative routing, great for deep linking from notifications)
- **Networking/Real-time:** `dio` (REST) & `web_socket_channel` (for real-time price updates and instant criteria trigger alerts)
- **Charts:** `candlesticks` or `k_chart` (For the TradingView-like visual representation)
- **Local Storage:** `shared_preferences` or `hive` (for saving dark/light mode preferences and alarms)

### 2. Folder Structure
```text
lib/
 ├── main.dart
 ├── core/                     # Shared utilities across the app
 │   ├── theme/                # Binance-style Dark/Light ThemeData
 │   ├── network/              # Dio clients, WebSockets setup
 │   ├── constants/            # Colors, Endpoints, Typography (Inter/Roboto)
 │   └── widgets/              # Reusable components (e.g. custom buttons, status icons)
 ├── features/
 │   ├── watchlist/            # The main dashboard
 │   │   ├── presentation/     # UI screens and widgets
 │   │   ├── providers/        # Riverpod state controllers
 │   │   └── models/           # Data models (Coin, CriteriaStatus)
 │   ├── coin_details/         # Chart and Criteria Checklist
 │   │   ├── presentation/
 │   │   ├── providers/
 │   │   └── widgets/          # TradingView chart wrapper, Criteria Checklist UI
 │   └── settings/             # Theme toggles, notification config
 │       ├── presentation/
 │       └── providers/
 └── services/
     └── notification_service.dart # Firebase Cloud Messaging setup
```

### 3. Theming (Binance Style)
- **Typography:** `Inter` or `Roboto`.
- **Dark Mode Palette:**
  - Background: `#0B0E11`
  - Surface/Cards: `#1E2329`
  - Primary Accent: `#FCD535` (Yellow)
  - Text: `#EAECEF`
  - Bearish/Red: `#F6465D`
  - Bullish/Green: `#0ECB81`

### 4. Implementation Steps
1. Initialize the Flutter app and set up the folder structure.
2. Define the Dark/Light themes in `core/theme`.
3. Build the **Watchlist Screen** (Home) with dummy data to test the layout.
4. Build the **Coin Details Screen** integrating a chart library and the criteria checklist tab.
5. Build the **Settings Screen** for theme and notification preferences.
6. Connect the state management (Riverpod) to handle live data feeds.
