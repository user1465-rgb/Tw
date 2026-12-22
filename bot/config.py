"""Einstellungen des Signal-Bots. Hier kannst du Werte anpassen."""

# Maerkte: Name -> (Quelle, Symbol bei der Quelle)
CRYPTO = {
    "BTC/USD": "BTC-USD",
    "ETH/USD": "ETH-USD",
    "SOL/USD": "SOL-USD",
}
STOCKS = {
    "QQQ (Nasdaq 100)": "QQQ",
    "SPY (S&P 500)": "SPY",
    "DIA (Dow Jones)": "DIA",
    "IWM (Russell 2000)": "IWM",
    "NVDA (Nvidia)": "NVDA",
    "AMD": "AMD",
    "META": "META",
    "GOOGL (Google)": "GOOGL",
    "AMZN (Amazon)": "AMZN",
    "TSLA (Tesla)": "TSLA",
    "MSFT (Microsoft)": "MSFT",
    "AAPL (Apple)": "AAPL",
}
MAX_LOSSES_PER_DAY = 3       # Tagesbremse: nach so vielen Verlusten heute keine neuen Signale
MAX_CRYPTO_OPEN = 1          # BTC/ETH/SOL laufen fast gleich: hoechstens 1 Krypto-Trade gleichzeitig

# Telegram-Chat, an den die Signale gehen (wird genommen, wenn das Secret TELEGRAM_CHAT_ID leer ist)
TELEGRAM_CHAT_ID = "7875895917"

TIMEFRAME_MIN = 15           # Kerzen in Minuten

# Konto fuer Paper Trading
ACCOUNT_USD = 10_000
RISK_PCT = 1.0               # Risiko pro Trade in Prozent des Kontos
MAX_LEVERAGE = 1.0           # Position hoechstens so gross wie Konto x Hebel

# Stop-Loss / Take-Profit
ATR_LEN = 14
SL_ATR = 2.0                 # Stop-Loss = 2 x ATR vom Einstieg
RR = 2.0                     # Take-Profit Aktien = 2 x Risiko (Chance/Risiko 1:2)
RR_CRYPTO = 3.0              # Take-Profit Krypto = 3 x Risiko (im Test ueber 2 Jahre besser als 1:2)
CRYPTO_MAX_HOURS = 8         # Krypto-Trade nach 8 Stunden schliessen, falls weder Ziel noch Stop

# Strategie
TPO_LEN = 20                 # Two Pole Oscillator Glaettung
TPO_MIN = 0.0                # Signal nur, wenn Oszillator mindestens so weit von 0 entfernt ist
USE_EMA = True               # Long nur ueber EMA 200, Short nur darunter
EMA_TREND = 200
EMA_SLOW = 800               # 4-Stunden-Trend (800 x 15 Min ~ EMA 50 auf 4 Std.), 0 = aus
USE_ADX = False              # True = nur handeln, wenn ADX ueber ADX_MIN (weniger, nicht bessere Signale im Test)
ADX_LEN = 14
ADX_MIN = 20.0
USE_VWAP = False             # True = Long nur ueber VWAP, Short nur darunter

# Zweite Krypto-Strategie: Trend-Ausbruch auf 1-Std.-Kerzen
BREAKOUT = True
BO_LOOKBACK = 20             # Schlusskurs ueber dem Hoch (unter dem Tief) der letzten 20 Stunden
BO_EMA = 200                 # nur in Richtung der EMA 200 (1 Std.)
BO_SL_ATR = 2.0
BO_RR = 2.0
BO_MAX_HOURS = 48

# Ruhezeit (Zeit Zuerich): keine Signale/Nachrichten (ausser Erinnerung und Tageszusammenfassung)
QUIET_START_HOUR = 21         # ab 21:45 keine neuen Signale (Fabian schliesst um 21:45 alle Trades)
QUIET_START_MIN = 45
QUIET_END_HOUR = 7
CLOSE_ALL = (21, 45)          # Erinnerung + alle offenen Trades schliessen
DAILY_REPORT = (22, 0)        # Tageszusammenfassung
TIMEZONE = "Europe/Zurich"

# Geschaetzte Kosten pro Trade (Hin und zurueck), in Prozent vom Preis
COST_PCT = {"crypto": 0.10, "stock": 0.02}
