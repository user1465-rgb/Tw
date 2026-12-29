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

# Telegram-Chat, an den die Signale gehen (wird genommen, wenn das Secret TELEGRAM_CHAT_ID leer ist)
TELEGRAM_CHAT_ID = "7875895917"

TIMEFRAME_MIN = 15           # Kerzen in Minuten (Aktien und alte Strategien)
KRYPTO_MIN = 5               # Kerzen fuer Krypto und Takt des Dauerlaufs

# Konto fuer Paper Trading
ACCOUNT_USD = 10_000
RISK_PCT = 1.0               # Risiko pro Trade in Prozent des Kontos
MAX_LEVERAGE = 5.0           # Position hoechstens so gross wie Konto x Hebel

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

# Krypto-Daytrading: starker Schub in Trendrichtung. Begruendung und Zahlen: docs/daytrading.md.
CRYPTO_STRATS = ["tag"]
MAX_OFFEN = 3                     # hoechstens so viele Trades gleichzeitig, ueber alle Coins
TAG = dict(
    n=60,                         # Kurs schliesst ueber dem Hoch (unter dem Tief) der 60 Kerzen (5 Std.) vor dem Schub
    fenster=3,                    # Schub = die letzten 3 Kerzen (15 Min), geprueft alle 5 Min
    volumen=3.0,                  # im Schub mindestens 3 x so viel Volumen wie im Schnitt der letzten 24 Std.
    schub=1.5,                    # Kurs in der letzten Stunde um mindestens 1.5 x ATR (1 Std.) gelaufen
    btc_schub=1.5,                # und Bitcoin gleichzeitig in dieselbe Richtung
    ema=50,                       # auf der richtigen Seite der EMA 50, auf 1 Std. UND auf 4 Std.
    ruhe_tage=30,                 # ATR (1 Std.) kleiner als im Mittel (Median) der letzten 30 Tage
    wochenende=False,             # Samstag und Sonntag (UTC) keine Signale
    punkte_min=2,                 # mindestens 2 der 6 Qualitaetspunkte (docs/faktoren.md); Grenzen = Mittelwerte 2018 bis 2022:
    punkte=dict(
        ruhe=0.81,                # ATR (1 Std.) unter dem 0.81-Fachen ihres 30-Tage-Medians
        volumen_stunde=2.70,      # Volumen der letzten Stunde ueber dem 2.70-Fachen des 24-Std.-Schnitts
        adx=23.5,                 # ADX (1 Std.) darunter: der Trend ist noch frisch
        btc_schub=2.29,           # Bitcoin laeuft besonders kraeftig mit (in ATR)
        eth_schub=2.09,           # Ethereum ebenso
        runde_zahl=3.59,          # Abstand zur naechsten runden Zahl in Zielrichtung (in ATR)
    ),
    sl_atr=1.5,                   # Stop-Loss 1.5 x ATR (1 Std.)
    rr=2.0,                       # Ziel doppelt so weit weg wie der Stop
    max_h=12,                     # spaetestens nach 12 Stunden schliessen
)
TP1_SHARE = 0.5                   # nur fuer sehr alte Trades mit Teilgewinn

SIGNAL_MAX_ALTER_MIN = 10         # aeltere Meldungen gelten als verspaetet
AUSFALL_NACH = 12                 # so viele Durchlaeufe (je 5 Min) ohne frische Kurse, dann Warnung per Telegram

# Ruhezeit (Zeit Zuerich): keine Signale/Nachrichten (ausser Erinnerung und Tageszusammenfassung)
RUHEZEIT = False              # False = rund um die Uhr (Paper Trading). Bei echtem Geld auf True stellen.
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
