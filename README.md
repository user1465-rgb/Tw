# Tw – Trading-Signal-Bot

Der Bot sucht alle 15 Minuten nach Long/Short-Signalen und schickt sie an Telegram (@Twoscibot).
**Er handelt nie selbst.** Du entscheidest und führst die Trades von Hand im TradingView Paper Trading aus.
Keine Anlageberatung.

## Was der Bot macht

- **Werte:** nur BTC, ETH, SOL – rund um die Uhr handelbar (US-Aktien seit 24.12.2026 ausgeschaltet,
  wieder einschaltbar in `bot/config.py` unter `STOCKS`).
- **Strategie (seit 25.12.2026): Trend-Ausbruch mit Teilgewinn**, zweimal: auf 2-Std.- und auf 4-Std.-Kerzen.
  - Long, wenn der Schlusskurs über dem Hoch der letzten 20 Kerzen **und** über der EMA 200 liegt. Short umgekehrt.
  - Stop-Loss 2 × ATR (durchschnittliche Kerzengrösse).
  - **Ziel 1** (1.5 × ATR, nah): die **Hälfte** schliessen, danach Stop-Loss für den Rest **auf den Einstieg** ziehen.
  - **Ziel 2** (6 × ATR, weit): den Rest schliessen. Höchstens 72 Std. halten.
  - Pro Coin und Strategie höchstens 1 offener Trade. Etwa 1 bis 1.5 Signale pro Tag.
  - Backtest 2018–2026 (Binance, nach 0.1 % Gebühren): Trefferquote ~60 %, im Schnitt +0.08 R pro Trade,
    in 8 von 9 Jahren im Plus. Gegenprobe Coinbase 2025–26 und 10 andere Coins: ebenfalls leicht im Plus (~+0.02 R).
- **Abgeschaltet:** Two Pole Oscillator (15 Min): über 9 Jahre klar im Minus (Trefferquote 29 %). Trend-Ausbruch 1 Std.: Trefferquote nur ~38 %.
- **Positionsgrösse:** 1 % Risiko von 10'000 USD = 100 USD, aber höchstens so gross wie das Konto (kein Hebel).
- Der Bot meldet Ziel 1, Ziel 2, Stop und Zeitablauf.
- **Trefferliste:** jeder abgeschlossene Trade steht in `state/trades.csv`. Jeden Sonntag um 18 Uhr kommt ein Wochenbericht.
- **News-Pause:** keine Signale 30 Min vor bis 60 Min nach wichtigen US-Terminen (Zinsentscheid, Inflation, Arbeitsmarkt).
  Mit Twelve-Data-Key zusätzlich keine Signale für eine Aktie am Tag ihrer Quartalszahlen und am Tag danach.
- **Tagesbremse:** nach 3 Verlusten an einem Tag bis zum nächsten Tag keine neuen Signale.
- **Kein Zwangsschluss mehr:** Trades laufen auch über Nacht weiter, bis Ziel, Stop-Loss oder die maximale Haltedauer erreicht ist.
- **22:00 Uhr:** Tageszusammenfassung mit allen heute abgeschlossenen Trades und den noch offenen Trades.
- **Ruhezeit:** 21:45–07:00 Uhr keine neuen Signale. Was nachts passiert (Ziel/Stop erreicht), kommt am Morgen ab 07:00 gesammelt.
- Einstellungen kannst du in `bot/config.py` ändern.

## Backtest

Ergebnis: [`backtest/ergebnis.md`](backtest/ergebnis.md). Neu rechnen: *Actions → Backtest → Run workflow*.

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

## Signale im TradingView-Chart einzeichnen
`tradingview/bot_signale.pine` ist ein Indikator mit denselben Regeln wie der Bot. Er zeichnet Einstieg, Stop-Loss, Ziel 1 und Ziel 2 in den Chart
(`COINBASE:BTCUSD`, `COINBASE:ETHUSD` oder `COINBASE:SOLUSD`, 15 Minuten) und handelt nicht. Einrichten: Text in den Pine Editor kopieren, speichern, zum Chart hinzufügen.
Er kennt die News-Pause nicht. Massgebend ist die Telegram-Meldung. Werden Regeln in `bot/` geändert, muss der Indikator von Hand nachgezogen werden.

## Kosten / GitHub-Minuten
Bei einem privaten Repo hat GitHub 2'000 Gratis-Minuten pro Monat. Der Bot braucht ca. 1'950. Werden sie knapp,
hält GitHub die Läufe bis Monatsende einfach an (es kostet nichts, solange du kein Zahlungslimit eingerichtet hast).

## Orderflow (nur Krypto, nur zur Info)

Jedes Krypto-Signal zeigt zusätzlich den Orderflow von Kraken Futures:
- Kaufdruck der letzten 1 und 4 Stunden (überwiegen Käufer oder Verkäufer?)
- Veränderung der offenen Positionen (kommt neues Geld rein?)
- Long/Short-Verhältnis der Trader

Der Bot filtert damit **nicht**: Im Backtest über 2 Jahre (nach Gebühren) hat kein Orderflow-Filter die Signale in beiden Testzeiträumen verbessert. Die Werte werden pro Trade in `state/trades.csv` (Spalte `orderflow`) gespeichert, damit man später mit echten Trades nachprüfen kann, ob es doch hilft. Ist Kraken nicht erreichbar, kommen die Signale trotzdem.
