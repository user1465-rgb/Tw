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
RR = 2.0                     # Take-Profit = 2 x Risiko (Chance/Risiko 1:2)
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

# Ruhezeit (Zeit Zuerich): keine Nachrichten
QUIET_START_HOUR = 23
QUIET_END_HOUR = 7
TIMEZONE = "Europe/Zurich"

# Geschaetzte Kosten pro Trade (Hin und zurueck), in Prozent vom Preis
COST_PCT = {"crypto": 0.10, "stock": 0.02}
