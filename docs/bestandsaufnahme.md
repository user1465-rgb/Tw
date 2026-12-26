# Tw-Bot: Bestandsaufnahme und Umsetzungsplan

Die aktive Strategie hat ohne Kosten einen kleinen Vorteil. Schon 0,10 % Kosten pro Trade (kaufen und verkaufen zusammen) brauchen ihn auf. Seit 2023 ist sie damit im Minus. Stand: 26. Dezember 2026, am Live-Bot ist nichts geändert. Die Fortsetzung steht in [`phase3-8.md`](phase3-8.md).

## Ergebnis des neuen Backtests

Der alte Backtest rechnete nur den abgeschalteten Two Pole Oscillator. Der neue rechnet BO1, BO2 und BO4 mit demselben Code wie der Live-Bot. Zur Kontrolle lief der echte Bot-Code mit gestellter Uhr durch drei Monate (Mai 2021, November 2024, Oktober 2026): 418 von 418 Trades waren gleich.

Grundlage: 13'372 Trades mit BTC, ETH und SOL, Januar 2018 bis 25. Dezember 2026, Binance-Kurse. 1 R ist das Risiko eines Trades, normalerweise 100 USD.

| Kosten pro Trade | Treffer | Ergebnis pro Trade | Summe (Konto 10'000 USD) | grösster Rückgang |
|---|---|---|---|---|
| 0 % | 69,9 % | +0,051 R | +67'700 USD | 14 % |
| 0,05 % | 69,9 % | +0,028 R | +38'000 USD | 15 % |
| 0,10 % | 69,9 % | +0,005 R | +8'300 USD | 54 % |
| 0,20 % | 69,8 % | −0,041 R | Konto leer | |
| 1,00 % | 45,8 % | −0,411 R | Konto leer | |

- **Zum Vergleich echte Gebühren:** Kraken Futures kostet in der untersten Stufe 0,05 % pro Marktorder, also 0,10 % pro Trade ([Kraken](https://www.kraken.com/de/pro/fees)). Coinbase Advanced Spot kostet dort laut [Datawallet](https://www.datawallet.com/de/krypto/coinbase-fees) 0,60 % pro Marktorder, also 1,20 % pro Trade. Spread, Slippage und Funding kommen dazu.
- **Der Vorteil wird kleiner:** 2018 bis 2022 waren es +0,066 R pro Trade ohne Kosten, seit 2023 noch +0,036 R. Mit 0,10 % Kosten sind es seit 2023 −0,019 R, und jedes einzelne Jahr seit 2021 ist im Minus.
- **Unsicherheit:** Mit 0,10 % Kosten liegt der wahre Wert zu 95 % zwischen −0,015 und +0,024 R. Ein Gewinn ist also nicht nachgewiesen.
- **Die 70 % täuschen:** Das Ziel ist halb so weit weg wie der Stop. Darum braucht es allein für die Null 66,7 % Treffer. Einstiege zu zufälligen Zeiten in dieselbe Richtung treffen auch zu etwa 68 % und bringen rund +0,025 R. Etwa die Hälfte des Vorteils kommt also nicht vom Ausbruchssignal.
- **BO1 ist am schwächsten:** Mit 0,10 % Kosten bringt BO1 ±0,000 R, BO2 +0,017 R und BO4 +0,024 R pro Trade.

**Gegenprobe mit Coinbase-Kursen (2025 und 2026, 3'448 Trades):** +0,038 R ohne Kosten und −0,018 R mit 0,10 % Kosten. Binance zeigt für denselben Zeitraum fast dasselbe (+0,039 und −0,018 R). In diesen zwei Jahren waren die Einstiege des Bots nicht besser als zufällige (+0,029 bis +0,043 R).

## So handelt der Bot heute

| Punkt | Regel |
|---|---|
| Märkte | BTC, ETH, SOL gegen USD, Kurse von Coinbase |
| Zeitebenen | BO1 = 1 Std., BO2 = 2 Std., BO4 = 4 Std., nur fertige Kerzen, UTC-Raster |
| Long | Schlusskurs über dem Hoch der letzten 20 Kerzen und über der EMA 200 |
| Short | Schlusskurs unter dem Tief der letzten 20 Kerzen und unter der EMA 200 |
| Stop-Loss, Ziel | 2 × ATR(14), 1 × ATR(14) |
| Zeitlimit | 72 Stunden |
| Offene Trades | höchstens einer pro Coin und Zeitebene, also bis zu 9 gleichzeitig |
| Positionsgrösse | 1 % von 10'000 USD Risiko, Position höchstens so gross wie das Konto |
| Ruhezeit | 21:45 bis 07:00 keine neuen Signale, offene Trades laufen weiter |
| Tagesbremse | nach 3 Verlusten am selben Tag keine neuen Signale |
| News-Pause | 30 Min vor bis 60 Min nach wichtigen US-Terminen |
| Orderflow | Kaufdruck, Open Interest und Long/Short von Kraken Futures, nur Anzeige |

Ablauf: `loop.py` läuft dauernd auf GitHub und ruft alle 15 Minuten `run.py` auf. Dieses holt Kurse (`data.py`), sucht Signale (`strategy.py`, `indicators.py`), verfolgt offene Trades (`trade.py`), sendet an Telegram und schreibt `state/state.json` und `state/trades.csv` (`journal.py`).

Der offene ETH-Trade (4 Std.) stammt noch von den alten Regeln mit Teilgewinn. Unter den neuen Regeln ist noch kein Trade abgeschlossen. Die 20 Trades in `trades.csv` sagen darum nichts über die heutige Strategie.

## Gefundene Fehler

| Nr. | Fehler | Folge | Beleg |
|---|---|---|---|
| 1 | Backtest prüfte die falsche Strategie | Ergebnisse galten nicht für den Live-Bot | behoben, mit Test |
| 2 | Fällt Telegram mitten im Durchlauf aus, wird der Zustand nicht gespeichert | Meldungen und Einträge in der Trefferliste kommen doppelt | nachgestellt |
| 3 | Signale werden bis zu 30 Min zu spät mit dem alten Kurs gemeldet | 561 Trades stehen mit +117 R in der Rechnung, zum echten Kurs wären es +8 R; bei 110 war der Trade schon vorbei | gemessen |
| 4 | Kein Limit für das Gesamtrisiko | bis zu 9 Trades und 9 % Risiko in dieselbe Richtung; schlimmste Tage −9 R, etwa −900 USD | gemessen |
| 5 | Berichte rechnen immer 100 USD pro R und ohne Gebühren | USD-Werte zu hoch, wenn die Position begrenzt ist (5 % der Trades) | im Code |
| 6 | Fallen die Kurse aus, steht das nur im Log | Fabian erfährt nicht, dass offene Trades nicht überwacht werden | im Code |
| 7 | Das Zeitlimit zählt Kerzen statt Stunden | bei Datenlücken läuft ein Trade zu lang; im Indikator richtig | im Code |
| 8 | Chat-ID steht fest im Code, das Repo ist öffentlich | mit der ID allein kann niemand etwas senden, sie gehört aber in ein GitHub Secret | im Code |
| 9 | Die Trefferliste kennt nur theoretische Kurse | keine Spalten für echte Ausführung, Gebühren, Strategie, Zeitebene | im Code |
| 10 | README und Kommentare teils veraltet | z. B. privates Repo, Schluss nach 8 Std. | im Code |

**Indikator:** `bot_signale.pine` stimmt bei Signal, Stop, Ziel, Ruhezeit und Tagesbremse mit den Python-Regeln überein. Es fehlt nur die News-Pause, und das Zeitlimit zählt anders (Nr. 7). Die Datei liegt noch im offenen Pull Request 2, nicht im Hauptstand.

**Nicht im Backtest enthalten:** News-Pause (kein historischer Kalender) und Funding.

## Umsetzungsplan

Jede Phase endet mit Tests, einem Vergleich zur vorherigen Version und einem kurzen Bericht. Der Live-Bot ändert sich erst nach Fabians Ja.

| Phase | Was | Fertig, wenn |
|---|---|---|
| 1 | Bestandsaufnahme | erledigt |
| 2 | Backtest der aktiven Strategie | erledigt |
| 3 | Maker/Taker, Spread, Slippage, echtes Funding, Verzögerung, Funktionen für Walk-Forward; Fehler 2, 3, 5, 6, 7 | alte Strategie mit realistischen Kosten als Messlatte |
| 4 | Fünf neue Strategien einzeln, dazu Stops und Ziele (A bis E) | jede hat ein klares Behalten oder Verwerfen |
| 5 | Marktphasen, 4H/1H/15M, BTC-Filter, Relative Stärke | Nutzen gegen Phase 4 gemessen |
| 6 | Orderflow-Filter einzeln, Score 0 bis 100 | Score-Bereiche unterscheiden sich in ungesehenen Daten |
| 7 | Gesamtrisiko, Trade-Management, Trennung Spot und Futures; Fehler 4 | Rückgang kleiner bei ähnlichem Gewinn |
| 8 | Scanner mit mehr Coins | bringt nach Kosten mehr als BTC, ETH, SOL allein |
| 9 | Paper Trading, neues Journal, Auswertung; Fehler 8, 9, 10 | simulierte Trades passen zum Backtest |

### Regeln für die Tests

- **Kosten:** Messlatte ist Futures mit 0,15 % pro Trade (0,10 % Gebühr plus angenommene 0,05 % für Spread und Slippage) plus echtes Funding. Spot wird getrennt mit 1,3 % gerechnet und nur Long.
- **Zeiträume:** Entwickeln auf 2018 bis 2022, prüfen mit rollenden Fenstern ab 2023. Diese Daten wurden für frühere Versionen schon angeschaut, sind also nicht mehr unberührt. Der einzige ganz saubere Test ist darum das Paper Trading ab jetzt.
- **Behalten wird eine Strategie nur, wenn** sie nach Kosten im Prüfzeitraum im Plus ist, auch die Untergrenze des 95-%-Bereichs über null liegt, Nachbarwerte der Parameter ebenfalls funktionieren und sie nicht nur an einem Coin oder Jahr hängt.
- **Viele Versuche:** Wer viele Varianten testet, findet zufällig gute. Die Zahl der Versuche wird darum mitgezählt und die Hürde angehoben.

### Daten

| Daten | Verfügbar | Einschränkung |
|---|---|---|
| Kurse, Volumen | ab 2017, SOL ab 2020 | Binance statt Coinbase, darum Gegenprobe |
| Funding | ab 2020 | |
| Open Interest, Long/Short, Käufer-/Verkäufervolumen | ab Ende 2020 | nur Binance |
| Orderbuch-Tiefe | ab 2023 | |
| BTC-Dominanz | ab 2021 | als Binance-Index BTCDOM, nicht die übliche Marktanteil-Zahl |
| Liquidationen | keine freie Historie gefunden | nicht testbar, bleibt draussen |

### Erwartung

Es ist möglich, dass am Ende wenige oder gar keine Strategie besteht. Frühere Tests deuten an, dass längere Zeitebenen und grössere Ziele die Kosten besser tragen, weil weniger gehandelt wird. Das hiesse weniger Signale und eine tiefere Trefferquote als heute.
