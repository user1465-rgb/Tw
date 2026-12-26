"""Einstellungen des Signal-Bots. Hier kannst du Werte anpassen."""

# Maerkte: Name -> (Quelle, Symbol bei der Quelle)
CRYPTO = {
    "BTC/USD": "BTC-USD",
    "ETH/USD": "ETH-USD",
    "SOL/USD": "SOL-USD",
}
# US-Aktien sind seit 2026-12-24 ausgeschaltet (Wunsch: nur 24/7 handelbare Maerkte).
# Zum Wiedereinschalten Werte eintragen, z. B. "QQQ (Nasdaq 100)": "QQQ", "SPY (S&P 500)": "SPY".
STOCKS = {}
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
CRYPTO_MAX_HOURS = 24         # Krypto-Trade nach 8 Stunden schliessen, falls weder Ziel noch Stop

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

# Seit 2026-12-25 (Nachmittag): Trend-Ausbruch auf 1-, 2- und 4-Std.-Kerzen mit EINEM nahen Ziel.
# Ausgelegt ohne Ruecksicht auf Gebuehren (Fabians Wunsch). Backtest 2018-2026 BTC/ETH/SOL ohne Gebuehren:
# Trefferquote ~70 %, im Schnitt +0.05 R pro Trade, ~4 Signale pro Tag, kein Jahr im Minus.
# Two Pole (15 Min) war ueber 9 Jahre klar negativ und laeuft fuer Krypto nicht mehr.
CRYPTO_STRATS = ["bo1", "bo2", "bo4"]
BOX = {                           # tp_atr = ein Ziel; tp1_atr/tp2_atr = Teilgewinn (frueher)
    "bo1": dict(hours=1, n=20, ema=200, sl_atr=2.0, tp_atr=1.0, max_h=72),
    "bo2": dict(hours=2, n=20, ema=200, sl_atr=2.0, tp_atr=1.0, max_h=72),
    "bo4": dict(hours=4, n=20, ema=200, sl_atr=2.0, tp_atr=1.0, max_h=72),
}
TP1_SHARE = 0.5                   # Anteil der Position, der bei Ziel 1 geschlossen wird

SIGNAL_MAX_ALTER_MIN = 10         # aeltere Signale nicht mehr melden: der Kurs ist dann schon ein anderer
AUSFALL_NACH = 4                  # so viele Durchlaeufe (je 15 Min) ohne frische Kurse, dann Warnung per Telegram

# Ruhezeit (Zeit Zuerich): keine Signale/Nachrichten (ausser Erinnerung und Tageszusammenfassung)
QUIET_START_HOUR = 21         # ab 21:45 bis 07:00 keine neuen Signale (offene Trades laufen weiter)
QUIET_START_MIN = 45
QUIET_END_HOUR = 7
CLOSE_ALL = None              # frueher (21, 45): Erinnerung + alles schliessen; bei Krypto nicht mehr noetig
DAILY_REPORT = (22, 0)        # Tageszusammenfassung
TIMEZONE = "Europe/Zurich"

# Geschaetzte Kosten pro Trade (Hin und zurueck), in Prozent vom Preis
COST_PCT = {"crypto": 0.10, "stock": 0.02}

# Kosten fuer Backtest und Forschung (Entscheid Fabian 2026-12-26: Futures als Messlatte, Spot als Nebenrechnung)
KOSTEN_FUTURES = 0.15             # 0.10 % Gebuehr (2 x Marktorder) + 0.05 % Spread und Slippage (Annahme); Funding kommt dazu
KOSTEN_SPOT = 1.30                # Coinbase Advanced, unterste Stufe: ca. 1.2 % Gebuehr + Spread; nur Long, kein Funding
