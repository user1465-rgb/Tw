# Nachtschicht vom 27. auf den 28.12.2026

Auftrag: den Bot in mehreren Runden selbständig verbessern, ohne Gebühren zu rechnen. Ausgangsversion ist der Stand, der um 22:00 live ging (Commit 9dd14e1).
R = der Betrag, den man pro Trade riskiert.

## Ergebnis

| | Ausgangsversion | neue Version |
|---|---|---|
| Geprüft wird | alle 15 Minuten | alle 5 Minuten |
| Qualitätspunkte | mindestens 3 von 6 | mindestens 4 von 6 |
| Ziel | 1.5-mal so weit wie der Stop | 2-mal so weit |
| **Binance ab 2023:** Trades | 691 | 662 |
| Treffer | 50.7 % | 48.9 % |
| Gewinn pro Trade | +0.24 R | **+0.37 R** |
| Gewinn zusammen | +166 R | **+243 R** |
| Profit Factor | 1.52 | 1.77 |
| grösster Rückgang | 13 R | 13 R |
| **Coinbase 2022 bis 2026 (Kurse wie live):** Trades | 781 | 751 |
| Treffer | 52.1 % | 49.1 % |
| Gewinn pro Trade | +0.28 R | **+0.36 R** (95 %: siehe `backtest/ergebnis_coinbase.md`) |
| Gewinn zusammen | +218 R | **+273 R** |
| Profit Factor | 1.64 | 1.78 |
| grösster Rückgang vom Konto bei 1 % Risiko | 6 % | 6 % |
| schwächstes Jahr | +0.07 R (2026) | +0.28 R (2026 und 2023) |
| Einstieg von Hand 15 Minuten später | +0.18 R | +0.28 R |

Die Trefferquote sinkt leicht, weil das Ziel weiter weg ist. Dafür bringt jeder Gewinner 2 R statt 1.5 R, die Gewinnschwelle liegt bei 33 statt 40 % Treffer.
Längste Verlustserie (Binance ab 2018): 11 Trades. Längste Zeit bis zu einem neuen Höchststand: 217 Tage. Signale gab es an rund 28 % der Werktage (ab 2023).
Das Ziel liegt ab 2023 in der Mitte bei 1.4 % (BTC), 1.9 % (ETH) und 2.8 % (SOL). Ein Trade dauert in der Mitte 2.6 Stunden, es gibt rund 3 Signale pro Woche.

| Jahr (Binance) | Trades | Treffer | pro Trade |
|---|---|---|---|
| 2018 | 108 | 60 % | +0.65 R |
| 2019 | 127 | 48 % | +0.31 R |
| 2020 | 114 | 61 % | +0.64 R |
| 2021 | 62 | 58 % | +0.48 R |
| 2022 | 165 | 52 % | +0.39 R |
| 2023 | 203 | 46 % | +0.32 R |
| 2024 | 145 | 57 % | +0.58 R |
| 2025 | 172 | 51 % | +0.41 R |
| 2026 | 142 | 42 % | +0.17 R |

## Schutz vor Overfitting

- 26 Coins, die vorher nie benutzt wurden, blieben bis zum Schluss zurückgehalten. Kandidaten und Entscheidungsregel standen vorher schriftlich fest, dann wurde einmal gerechnet.
- Das Ergebnis dort (Gewinn pro Trade, bis 2022 / ab 2023):

| Version | bis 2022 | ab 2023 |
|---|---|---|
| ohne Qualitätspunkte | +0.21 R | +0.13 R |
| Ausgangsversion | +0.29 R | +0.16 R |
| A: nur Ziel 1:2 | +0.34 R | +0.22 R |
| B: alle 5 Minuten, 3 Punkte, 1:2 | +0.29 R | +0.17 R |
| **C: alle 5 Minuten, 4 Punkte, 1:2** | **+0.35 R** | **+0.23 R** |

- B gäbe mehr Signale, fiel aber wegen der tieferen Qualität durch. C gewann nach der vorher festgelegten Regel.
- Walk-Forward: Punktzahl und Ziel jedes Jahr nur aus den Jahren davor gewählt. Es kam ab 2023 +0.24 R pro Trade heraus.
- Verschiebt man alle Kerzen um 5 oder 10 Minuten, bleibt das Ergebnis erhalten (+0.31 bis +0.34 R mit Ziel 1:2).
- Insgesamt wurden in dieser Nacht rund 240 Varianten getestet. Nach so vielen Versuchen auf denselben Jahren ist der wahre Vorteil eher kleiner als die Tabelle oben.
  Die 26 fremden Coins (+0.23 R) sind die vorsichtigere Zahl.

## Runden

| Runde | Was geprüft wurde | Varianten | Ergebnis |
|---|---|---|---|
| 2 Ausstiege | Stop 1 bis 3 ATR, Ziel 1:1.5 bis 1:3, Stop auf Einstieg ziehen, Nachziehen, früh aussteigen, Haltedauer | 71 | Ziel 1:2 klar besser. Nachziehen, Stop auf Einstieg und frühes Aussteigen kosten Gewinn |
| 3 Risiko | mehr Risiko bei vielen Punkten, weniger beim zweiten Trade, Pause in schlechten Phasen, Ziel begrenzen | 15 | kein Gewinn beim Verhältnis von Ertrag zu Schwankung |
| 4 Einstiege | jede Grundregel einzeln lockern, Wochenende, unruhiger Markt, 30-Min- bis 2-Std.-Kerzen, Handel gegen Fehlausbrüche | 49 | Lockern schadet, Wochenende im Minus, Fehlausbrüche bringen nichts |
| 5 Volumen | Volumen über 15 bis 120 Minuten, andere Schwellen für den Schub | 63 | alles ähnlich, die Regeln liegen auf einem breiten Plateau |
| 6 Stabilität | verschobene Kerzen, Walk-Forward, Verzögerung, Zufallsreihenfolge der Wochen | | hält |
| 7 und 8 Takt | alle 5 statt 15 Minuten prüfen, Punktzahl, Stopweite, Wiedereinstieg | 22 | mit 4 Punkten gleich viele, aber bessere Signale |
| 9 Lernende Modelle | lineares Modell und LightGBM mit 85 Merkmalen | 20 | nicht klar besser als die sechs Punkte |
| 10 Später einsteigen | 5 bis 60 Minuten nach der Meldung, je nach Kurs | | lohnt sich noch, solange der Kurs weniger als 0.5 R gelaufen ist |
| 11 Zuverlässigkeit | verspätet gelieferte 5-Minuten-Kerzen | | werden beim nächsten Durchlauf nachgeholt, keine Regeländerung |

Ziel 1:2.5 und 1:3 brachten im Test noch mehr. Sie liegen aber bei SOL oft über 3.5 bis 4 % und damit bei den Zielen, die Fabian zu gross fand.
Darum blieb es bei 1:2.

## Geändert

- `bot/config.py`: `KRYPTO_MIN = 5`, `TAG` mit gleitendem 15-Minuten-Fenster, 4 Punkten und Ziel 1:2.
- `bot/strategy.py`, `bot/data.py`, `bot/backtest.py`, `bot/journal.py`: rechnen mit 5-Minuten-Kerzen.
- `bot/loop.py`: prüft alle 5 Minuten; speichert sofort bei neuen Trades und Meldungen, sonst einmal je Viertelstunde.
- `bot/run.py`: Die Meldung sagt neu, bis zu welchem Kurs sich ein späterer Einstieg noch lohnt.
- `tests/test_backtest.py`: angepasst und ergänzt. Der echte Bot-Code machte in drei Zeiträumen (2021, 2024, 2026) alle 81 Trades gleich wie der Backtest.

## Offen

- 2026 ist das schwächste Jahr. Ob der Vorteil abnimmt, zeigt erst der laufende Betrieb. Nach etwa 30 Trades mit dem Backtest vergleichen.
- Funding und Long/Short-Verhältnis sahen hilfreich aus, live fehlt aber dieselbe Datenquelle (siehe [`faktoren.md`](faktoren.md)).
- Gebühren sind hier bewusst nicht eingerechnet. Vor echtem Geld nochmals prüfen.
- Frei nicht verfügbar: Liquidation Heatmaps, ETF-Zuflüsse, geordnete News-Daten.

## Empfehlungen

1. Einige Wochen im Paper Trading laufen lassen und nicht weiter an den Regeln drehen. Alle Jahre sind jetzt oft angesehen worden, weitere Suche auf denselben Daten bringt kaum noch verlässliche Erkenntnisse.
2. Die eigenen Einstiege notieren, damit sich Bot und echte Ausführung vergleichen lassen.
