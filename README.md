# Tw – Trading-Signal-Bot

Der Bot sucht Long/Short-Signale für Swing-Trades (mehrere Tage) und schickt sie an Telegram (@Twoscibot).
**Er handelt nie selbst.** Du entscheidest und führst die Trades von Hand im TradingView Paper Trading aus.
Keine Anlageberatung.

## Was der Bot macht

- **Werte:** nur BTC, ETH, SOL – rund um die Uhr handelbar (US-Aktien seit 24.12.2026 ausgeschaltet,
  wieder einschaltbar in `bot/config.py` unter `STOCKS`).
- **Strategie: Ausbruch mit viel Volumen**, auf vier Plätzen je Coin: Tages-/12-/8-Std.-Kerzen, 4 Std., 2 Std. und 1 Std.
  - Long, wenn eine Kerze über dem Hoch der letzten 20 Kerzen **und** über der EMA 200 schliesst **und** ihr Volumen
    mindestens doppelt so hoch ist wie üblich. Short umgekehrt.
  - Stop-Loss 2.5 × ATR, **Take-Profit doppelt so weit weg (Chance/Risiko 1:2)**. Höchstens 45 Tage halten.
  - Je Coin und Platz höchstens 1 offener Trade, also höchstens 12 gleichzeitig. Seit 2023 im Schnitt 2.4 Signale pro Tag,
    aber ungleich verteilt: an 3 von 10 Tagen keines, an unruhigen Tagen viele.
  - Backtest ab 2023 ohne Gebühren: 39 % Treffer (Gewinnschwelle bei 1:2 ist 33 %), im Schnitt +0.16 R pro Trade, kein Jahr im Minus.
    Mit 0.15 % Kosten bleibt gut die Hälfte. Warum genau diese Regeln: [`docs/swing.md`](docs/swing.md).
- **Positionsgrösse:** 0.5 % Risiko von 10'000 USD = 50 USD pro Trade. Jede Meldung nennt den höchsten sinnvollen Hebel (isoliert, höchstens 5×):
  Die Liquidation muss mindestens doppelt so weit weg sein wie der Stop.
- Der Bot meldet Ziel, Stop und Zeitablauf.
- **Trefferliste:** jeder abgeschlossene Trade steht in `state/trades.csv`. Jeden Sonntag um 18 Uhr kommt ein Wochenbericht.
- **Tagesbremse:** nach 6 Verlusten an einem Tag bis zum nächsten Tag keine neuen Signale.
- **Kein Zwangsschluss mehr:** Trades laufen auch über Nacht weiter, bis Ziel, Stop-Loss oder die maximale Haltedauer erreicht ist.
- **22:00 Uhr:** Tageszusammenfassung mit allen heute abgeschlossenen Trades und den noch offenen Trades.
- **Ruhezeit:** 21:45–07:00 Uhr keine Meldungen. Was nachts passiert, kommt um 07:00. Auch Signale aus der Nacht kommen um 07:00, mit dem dann gültigen Kurs.
- Einstellungen kannst du in `bot/config.py` ändern.

## Backtest

Gerechnet wird die aktive Strategie mit demselben Code wie im Live-Bot.
Ergebnis: [`backtest/ergebnis.md`](backtest/ergebnis.md) (Binance ab 2018) und
[`backtest/ergebnis_coinbase.md`](backtest/ergebnis_coinbase.md) (Coinbase, 5 Jahre).
Neu rechnen: *Actions → Backtest → Run workflow*. Tests: `python3 -m unittest discover tests`.

Regeln, gefundene Fehler und Plan: [`docs/bestandsaufnahme.md`](docs/bestandsaufnahme.md).
Suche nach der Swing-Strategie: [`docs/swing.md`](docs/swing.md). Frühere Versuche: [`docs/phase3-8.md`](docs/phase3-8.md).

## Einrichten (Schritt für Schritt, geht auf iPad/iPhone im Browser)

### 1. Telegram vorbereiten
1. In Telegram **@BotFather** öffnen → `/revoke` → **@Twoscibot** wählen. Du bekommst ein **neues Token**. Das alte (das im Chat stand) ist damit ungültig.
2. Deinen Bot **@Twoscibot** öffnen und auf **Start** tippen (sonst darf er dir nicht schreiben).
3. **@userinfobot** öffnen → Start. Er zeigt deine **Id** (eine Zahl). Das ist deine Chat-ID.

Token und Chat-ID **nie** in einen Chat schreiben, nur in GitHub eintragen (Schritt 3).

### 2. (Optional) Twelve Data Key
Ohne Key holt der Bot die QQQ/SPY-Kurse von Yahoo. Mit Key (stabiler): auf twelvedata.com gratis registrieren → *API Keys* → Key kopieren.

### 3. Secrets in GitHub eintragen
1. github.com/user1465-rgb/Tw öffnen → **Settings** (Zahnrad oben; auf dem iPhone evtl. im Menü „…“).
2. Links **Secrets and variables** → **Actions** → grüner Knopf **New repository secret**.
3. Drei Secrets anlegen (Name genau so schreiben):
   - `TELEGRAM_TOKEN` → das neue Token von BotFather
   - `TELEGRAM_CHAT_ID` → deine Zahl von @userinfobot
   - `TWELVEDATA_API_KEY` → dein Twelve Data Key (optional)

### 4. Test-Signal schicken
1. Oben auf **Actions** → links **Test-Signal senden** → rechts **Run workflow** → grüner Knopf **Run workflow**.
2. Nach ca. 30 Sekunden kommt in Telegram eine Nachricht „🧪 TEST-SIGNAL“. Grüner Haken = alles ok. Rotes X = Lauf antippen, die Fehlermeldung sagt, was fehlt.

### 5. Bot einschalten
1. **Actions** → links **Signale suchen**. Falls dort „This scheduled workflow is disabled“ steht: **Enable workflow**.
2. Ab jetzt läuft er automatisch alle 15 Minuten von 07 bis 23 Uhr (GitHub startet manchmal ein paar Minuten zu spät).
3. Ausschalten: **Actions → Signale suchen → „…“ → Disable workflow**.

### 6. Paper Trading in TradingView
1. Chart öffnen (z. B. `COINBASE:BTCUSD`, `NASDAQ:QQQ`, `AMEX:SPY`), 15-Minuten-Kerzen.
2. Unten **Trading Panel** → **Paper Trading** verbinden (Startkapital 10'000 USD einstellen).
3. Bei einer Meldung: Kauf (Long) oder Verkauf (Short), Menge aus der Nachricht, **Stop-Loss und Take-Profit** gleich mit eingeben.
4. Ergebnisse notieren (die ✅/❌-Nachrichten des Bots helfen dabei).

## Kosten / GitHub-Minuten
Bei einem privaten Repo hat GitHub 2'000 Gratis-Minuten pro Monat. Der Bot braucht ca. 1'950. Werden sie knapp,
hält GitHub die Läufe bis Monatsende einfach an (es kostet nichts, solange du kein Zahlungslimit eingerichtet hast).

## Orderflow (nur Krypto, nur zur Info)

Jedes Krypto-Signal zeigt zusätzlich den Orderflow von Kraken Futures:
- Kaufdruck der letzten 1 und 4 Stunden (überwiegen Käufer oder Verkäufer?)
- Veränderung der offenen Positionen (kommt neues Geld rein?)
- Long/Short-Verhältnis der Trader

Der Bot filtert damit **nicht**: Im Backtest über 2 Jahre (nach Gebühren) hat kein Orderflow-Filter die Signale in beiden Testzeiträumen verbessert. Die Werte werden pro Trade in `state/trades.csv` (Spalte `orderflow`) gespeichert, damit man später mit echten Trades nachprüfen kann, ob es doch hilft. Ist Kraken nicht erreichbar, kommen die Signale trotzdem.
