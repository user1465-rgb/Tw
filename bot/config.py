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
MAX_LOSSES_PER_DAY = 6       # Tagesbremse: nach so vielen Verlusten heute keine neuen Signale

# Telegram-Chat, an den die Signale gehen (wird genommen, wenn das Secret TELEGRAM_CHAT_ID leer ist)
TELEGRAM_CHAT_ID = "7875895917"

TIMEFRAME_MIN = 15           # Kerzen in Minuten

# Konto fuer Paper Trading
ACCOUNT_USD = 10_000
RISK_PCT = 0.5               # Risiko pro Trade in Prozent des Kontos (bis zu 12 Trades gleichzeitig)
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

# Krypto seit dem Umbau auf Swingtrading: Ausbruch mit viel Volumen. Begruendung und Zahlen: docs/swing.md.
# Jeder Platz haelt je Coin einen Trade. Stehen mehrere Kerzen in einem Platz, gilt bei gleichzeitigen Signalen die laengste.
CRYPTO_STRATS = ["swing", "s4", "s2", "s1"]
PLAETZE = {"swing": (24, 12, 8), "s4": (4,), "s2": (2,), "s1": (1,)}      # Kerzen in Stunden
SWING = dict(
    n=20,                         # Schluss ueber dem Hoch (unter dem Tief) der letzten 20 Kerzen
    volumen=2.0,                  # und Volumen mindestens 2 x Durchschnitt der 20 Kerzen davor
    ema=200,                      # und auf der richtigen Seite der EMA 200
    sl_atr=2.5,                   # Stop-Loss 2.5 x ATR
    rr=2.0,                       # Ziel doppelt so weit weg wie der Stop
    max_h=45 * 24,                # spaetestens nach 45 Tagen schliessen
    spaet_h=4,                    # faellt der Kursabruf aus, wird das Signal noch so lange nachgeholt
)
TP1_SHARE = 0.5                   # nur fuer sehr alte Trades mit Teilgewinn

SIGNAL_MAX_ALTER_MIN = 10         # aeltere Meldungen gelten als verspaetet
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
