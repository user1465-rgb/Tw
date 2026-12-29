# Zusatzfaktoren für das Daytrading (Nacht vom 27. auf den 28.12.2026)

Auftrag: jeden Faktor einzeln und kombiniert gegen die bisherigen Regeln testen und nur einbauen, was messbar hilft. Coins: BTC, ETH, SOL.

**Nachtrag:** In der Nachtschicht wurden daraus 4 von 6 Punkten, Prüfung alle 5 Minuten und Ziel 1:2, siehe [`nachtschicht.md`](nachtschicht.md). Seit 29.12.2026 reichen 2 Punkte (mehr Signale), siehe [`daytrading.md`](daytrading.md). Die Zahlen hier
gelten für die erste Fassung mit 3 Punkten.

## Ergebnis

Von 85 geprüften Messgrössen hilft **keine einzelne** stark genug, um allein über einen Trade zu entscheiden. Sechs zusammen als einfaches
**Punktesystem** helfen messbar. Ein Signal braucht jetzt mindestens 3 von 6 Punkten:

| Punkt | Bedingung | Bereich |
|---|---|---|
| Sehr ruhiger Markt davor | ATR (1 Std.) höchstens das 0.81-Fache ihres 30-Tage-Medians | Volatilität |
| Viel Volumen in der ganzen Stunde | über dem 2.7-Fachen des 24-Std.-Schnitts | Volumen |
| Trend noch frisch | ADX (1 Std.) höchstens 23.5 | Marktphase |
| Bitcoin besonders stark | über 2.29 ATR in der letzten Stunde | Korrelation |
| Ethereum besonders stark | über 2.09 ATR in der letzten Stunde | Korrelation |
| Platz bis zur nächsten runden Zahl | mehr als 3.59 ATR in Zielrichtung | Struktur, Liquidität |

Backtest mit dem Code des Bots (Binance, 15-Min-Kerzen, ohne Kosten, Ziel 1:1.5, Gewinnschwelle 40 % Treffer):

| | bisherige Regeln | mit Punktesystem |
|---|---|---|
| ab 2023: Trades | 986 | 691 |
| ab 2023: Treffer | 48.2 % | 50.7 % |
| ab 2023: Gewinn pro Trade | +0.17 R | +0.24 R |
| ab 2023: Gewinn zusammen | +167 R | +166 R |
| bis 2022: Treffer, Gewinn pro Trade | 57.3 %, +0.37 R | 58.5 %, +0.42 R |
| 2026 pro Trade | +0.07 R | +0.15 R |

Gleicher Gewinn mit 30 % weniger Trades: Weggefallen sind Trades, die zusammen nichts gebracht haben.

**Gegenprobe mit den Kursen, die der Bot live benutzt (Coinbase, 2022 bis 2026, ohne Kosten):**

| | bisherige Regeln | mit Punktesystem |
|---|---|---|
| Trades | 1127 | 781 (rund 3 pro Woche) |
| Treffer | 49.2 % | 52.1 % |
| Gewinn pro Trade | +0.19 R | +0.28 R (95 %: +0.18 bis +0.38) |
| grösster Rückgang vom Konto bei 1 % Risiko | 10 % | 6 % |
| 2026, schwächstes Jahr | +0.02 R | +0.07 R |

Zufällige Einstiege in Trendrichtung liegen bei -0.02 bis +0.05 R. Bei Einstieg 15 Minuten nach der Meldung bleiben +0.18 R.

### Warum das kein Zufallsfund sein dürfte

- Die Faktoren und Grenzen hat ein fester Ablauf nur aus 2018 bis 2022 bestimmt: gleiches Vorzeichen bei BTC/ETH/SOL **und** bei 21 anderen Coins,
  beide Male mindestens 2.5 Standardfehler, und nicht stark miteinander verwandt (Korrelation unter 0.5).
- Mehr Punkte bedeuteten danach mehr Gewinn, ab 2023 bei BTC/ETH/SOL (0 oder 1 Punkt: Verlust, 5 oder 6 Punkte: rund +0.3 R) und bei den 21 anderen
  Coins (0 Punkte: -0.05 R, 6 Punkte: +0.59 R).
- Derselbe Ablauf, nur bis Ende 2021, 2023 oder 2024 gelernt, wählt etwas andere Faktoren und zeigt danach dasselbe Bild.
- Verbesserung pro Signal ab 2023: +0.06 R (95 %: +0.01 bis +0.11), andere Coins +0.04 R (+0.00 bis +0.08).
- Lässt man einen der sechs Punkte weg, bleibt das Ergebnis ähnlich (+0.23 bis +0.27 R).

**Vorsicht:** Die Grenze "3 von 6" ist als "die Hälfte" gesetzt, nicht optimiert; 2 oder 4 Punkte liefern ähnliche Werte. Die Verbesserung ist klein,
und die Zahlen ab 2023 waren aus früheren Versuchen schon bekannt. In der Praxis eher etwas weniger erwarten.

## Alle Bereiche

Zahl = Gewinnunterschied pro Trade in R zwischen hohem und tiefem Wert des Faktors, bei allen Schüben in Trendrichtung (BTC/ETH/SOL: 7'203 Fälle bis 2022,
8'153 ab 2023), "bis 2022 / ab 2023". Als Beleg zählt nur, was in beiden Zeiträumen und auch bei den 21 anderen Coins gleich ausfällt.

| Bereich | Faktor | Unterschied | Entscheid |
|---|---|---|---|
| 1 Marktstruktur | HH/HL, LH/LL auf 15 Min / 1 / 4 Std. | -0.06 bis +0.04, wechselnd | verworfen |
| | BOS | +0.01 / +0.09 (1 Std.) | verworfen, steckt fast immer schon im Ausbruch |
| | CHoCH, Trendwechsel (1 Std.) | +0.13 / -0.05 | verworfen, dreht |
| | Nächster Widerstand, Support | -0.03 / +0.01 | verworfen |
| | FVG im Schub | +0.02 / +0.02 | verworfen, zu klein |
| | Imbalance der letzten Stunde | +0.07 / +0.07, andere Coins 0.00 / +0.04 | verworfen, bei anderen Coins nicht bestätigt |
| | Retest: Einstieg erst beim Rücklauf ans Niveau | 0.00 statt +0.18 R pro Trade ab 2023 | verworfen, verpasst die besten Trades |
| | Bestätigung durch die nächste Kerze | ungefähr gleich, halb so viele Trades | verworfen |
| | Fakeout kurz davor | -0.01 / +0.06 | verworfen |
| 2 Liquidität | Sweep Gegenseite, eigene Seite | -0.06 / +0.03, +0.03 / -0.03 | verworfen |
| | Gleiche Hochs/Tiefs als Ziel | +0.02 / -0.14 | verworfen |
| | Abstand zur runden Zahl | +0.11 / +0.05 | **im Punktesystem** |
| | Liquidation Heatmaps, Stop-Cluster | keine frei verfügbaren, prüfbaren Daten | nicht möglich |
| 3 Volumen, Orderflow | Volumen der ganzen Stunde | +0.13 / +0.05 | **im Punktesystem** |
| | Volumen der Kerze (Spike) | +0.12 / +0.06 | schon Grundregel (3-fach) |
| | Abstand zum VWAP | -0.02 / 0.00 | verworfen |
| | Volume Profile: ausserhalb der Value Area | +0.10 / +0.03 | verworfen, bringt in den Regeln nur +0.01 R |
| | CVD Spot (aggressive Käufer/Verkäufer) | +0.05 / -0.01 | verworfen |
| | CVD Futures 4 Std. | +0.10 / +0.08 | verworfen, hilft in den Regeln nicht |
| | Orderbuch-Imbalance (1 %, ab 2023) | -0.03 / +0.06 | verworfen |
| 4 Marktphase | ATR gegen 30 Tage | -0.16 / -0.06 | Grundregel und **im Punktesystem** |
| | ADX (1 Std.) | -0.13 / -0.02 | **im Punktesystem** (tief ist besser) |
| | Bollinger-Breite (1 Std.) | -0.15 / -0.11 | nicht dazu, misst dasselbe wie die ATR |
| | Historische Volatilität | -0.14 / -0.06 | nicht dazu, misst dasselbe wie die ATR |
| | Überdehnt (Abstand zur EMA) | -0.03 / +0.05 | verworfen |
| 5 Korrelation | Schub bei Bitcoin | +0.15 / +0.03 | Grundregel und **im Punktesystem** |
| | Schub bei Ethereum | +0.10 / +0.05 | **im Punktesystem** |
| | Schub bei Solana, Höhe der Korrelation, relative Stärke | wechselnd | verworfen |
| | Gesamtrisiko | siehe unten | keine Änderung |
| 6 News, Makro | Tage mit CPI, Arbeitsmarkt, Fed | -0.01 / -0.05 | verworfen |
| | bis 4 Std. **vor** einem solchen Termin | -0.30 / -0.25 | Hinweis da, aber nur 9 Bot-Signale seit 2023: ohne messbare Wirkung |
| | bis 2 Std. nach dem Termin | +0.18 / -0.02 | verworfen |
| | PCE, Regulierung, Krypto-News, ETF-Flows, Exchange-Ausfälle | keine verlässliche freie Zeitreihe gefunden | nicht getestet |
| 7 Derivate | Funding (Rang 30 Tage, mit uns) | -0.14 / -0.10 | beobachten, siehe unten |
| | Long/Short-Verhältnis, Änderung 4 Std. | -0.17 / -0.10 | beobachten, siehe unten |
| | Open Interest | +0.10 / +0.06 | verworfen, hilft in den Regeln nicht |
| | Liquidationen (Ersatzgrösse aus dem OI) | -0.06 / +0.04 | verworfen |
| 8 Handelszeiten | Asien, Europa, USA, Überschneidung | -0.07 bis +0.07, wechselnd | verworfen, keine Sperrzeit |
| | Wochenende | -0.16 / -0.06 | schon Grundregel |

### Beobachten: Funding und Long/Short-Verhältnis

Fliesst das Long/Short-Verhältnis der Privatanleger gegen den Trade, lief es besser (mit den neuen Regeln +0.29 statt +0.24 R ab 2023, aber ein Drittel
weniger Signale). Der Haken: Die geprüften Daten stammen von Binance, der Bot erreicht live nur Kraken Futures. Ob die Werte dort dasselbe aussagen, ist nicht
prüfbar. Darum nicht eingebaut.

### Komplizierteres Punktesystem

Ein lineares Modell und ein lernendes Modell (LightGBM) mit allen Faktoren, jedes Jahr nur aus der Vergangenheit gelernt, waren nicht klar besser als die
sechs einfachen Punkte (ab 2023 je nach Strenge +0.13 bis +0.29 R, ohne klare Ordnung). Darum bleibt es bei der einfachen, nachvollziehbaren Lösung.

### Gesamtrisiko

BTC, ETH und SOL bewegen sich oft gemeinsam: Drei Trades in dieselbe Richtung sind fast eine einzige grosse Wette. Weniger gleichzeitige Trades (2 oder 1)
brachten pro Trade gleich viel, aber weniger Gewinn insgesamt. Es bleibt bei höchstens 3 Trades und der Pause nach 3 Verlusten an einem Tag.
Schlimmster Tag im Test: 4 R (bei 1 % Risiko pro Trade also rund 4 % vom Konto).

## Ziel 1:2 statt 1:1.5

Mit Ziel 1:2 wäre der Gewinn pro Trade in allen Zeiträumen und auch bei den anderen Coins höher (neue Regeln ab 2023: +0.33 statt +0.24 R).
Dafür weniger Treffer (48 statt 50 %), ein weiter entferntes Ziel (in der Mitte 1.9 statt 1.4 %) und längere Trades (3.2 statt 2.2 Stunden).
In der Nachtschicht geprüft und übernommen, siehe [`nachtschicht.md`](nachtschicht.md).
