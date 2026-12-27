# Swing-Strategie mit Chance-Risiko 1:2

> **Überholt seit 27.12.2026:** Der Bot macht wieder Daytrading, siehe [daytrading.md](daytrading.md). Diese Seite bleibt als Nachweis.

Auftrag vom 27.12.2026: kein Daytrading mehr, Swingtrading mit Krypto und Hebel, Gewinn pro Treffer doppelt so gross wie der Verlust,
Gebühren bei der Auswahl nicht beachten.

R = Vielfaches des Risikos eines Trades. Bei 1:2 liegt die Gewinnschwelle bei 33.3 % Treffern.

## Regeln

| Teil | Regel |
|---|---|
| Märkte | BTC, ETH, SOL, je Coin höchstens ein offener Trade |
| Kerzen | 1 Tag, 12 Std., 8 Std. (bei gleichzeitigen Signalen gilt die längste) |
| Long | Schluss über dem Hoch der letzten 20 Kerzen, über der EMA 200, Volumen mindestens 2 × Durchschnitt der 20 Kerzen davor |
| Short | umgekehrt |
| Stop | 2.5 × ATR(14), im Mittel etwa 8 % vom Kurs |
| Ziel | 5 × ATR, also doppelt so weit wie der Stop |
| Zeitlimit | 45 Tage |
| Nacht | Signale aus der Ruhezeit kommen um 07:00 zum dann gültigen Kurs |

## Suche

`research/swing.py`: 20 Strategien, 2900 Varianten, 26 Coins, Kurse ab 2018. Ausgewählt auf 2018–2022, geprüft ab 2023.
Mittel **aller** Einstellungen einer Strategie, in R pro Trade ohne Kosten, BTC/ETH/SOL (nicht nur der besten):

| Strategie | 2018–22 | ab 2023 |
|---|---|---|
| **Ausbruch mit Volumen** | +0.39 | +0.21 |
| Keltner-Ausbruch | +0.34 | +0.19 |
| Donchian-Ausbruch | +0.30 | +0.17 |
| Squeeze, Tripel-EMA, ADX-Ausbruch, Ichimoku, Supertrend, Wochenspanne | +0.24 bis +0.30 | +0.11 bis +0.20 |
| EMA-Kreuz, Momentum, MACD | +0.14 bis +0.18 | +0.06 bis +0.17 |
| Rücksetzer (EMA, RSI), enge Kerze, Engulfing, Divergenz | +0.06 bis +0.18 | -0.01 bis +0.05 |
| Pinbar, Liquidity Sweep, Bollinger-Umkehr | -0.03 bis +0.05 | -0.10 bis -0.01 |

Das passt zur Literatur: Trendfolge funktioniert bei Krypto, Kaufen am Tief seit 2022 nicht mehr
([Quantpedia](https://quantpedia.com/revisiting-trend-following-and-mean-reversion-strategies-in-bitcoin/),
[Zarattini u. a.](https://concretumgroup.com/catching-crypto-trends-a-tactical-approach-for-bitcoin-and-altcoins/),
[Han u. a.](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf)).

## Ist das Zufall?

- **Viele Versuche:** Unter 2900 Varianten sieht immer eine gut aus. Durch Glück allein kämen 95 % der Bestwerte nicht über t = 3.9. Die beste hatte 5.7.
- **Jahr für Jahr blind ausgewählt** (nur mit den Jahren davor): jedes Mal gewinnt der Ausbruch mit Volumen. Ergebnis 2021–2026: +0.14 R pro Trade,
  kein Jahr im Minus, 2026 aber nur noch null. Das ist die strengste Zahl (gewählt wurden dabei 4-Std.-Kerzen mit engem Stop).
- **Andere Startzeiten der Kerzen und Nachbarwerte** (alle Verschiebungen, n 15–55, Volumen 1.5–3, Stop 2–4 ATR): auf BTC/ETH/SOL in beiden Zeiträumen immer im Plus.
- **Zufällige Einstiege auf der richtigen Seite der EMA 200** ab 2023: -0.04 R. Der Vorteil kommt also vom Ausbruch, nicht nur vom steigenden Markt.
- **Andere Coins ab 2023:** 7 weitere +0.09 R, 16 bei der Auswahl nicht benutzte (auch gescheiterte) +0.05 R. Deutlich schwächer, darum bleibt es bei BTC/ETH/SOL.

## Ergebnis der gewählten Regeln

Vollständig in [`backtest/ergebnis.md`](../backtest/ergebnis.md). Ohne Kosten: 397 Trades, 51 % Treffer, +0.48 R (95-%-Bereich +0.29 bis +0.65).
Ab 2023: +0.41 R bei 48 % Treffern. Mit 0.15 % Kosten und Funding insgesamt +0.43 R: Bei Swing-Trades spielen Gebühren kaum eine Rolle.

**Gegenprobe mit Coinbase-Kursen und -Volumen** (wie im Betrieb, März 2022 bis Dezember 2026,
[`backtest/ergebnis_coinbase.md`](../backtest/ergebnis_coinbase.md)): 260 Trades, 47 % Treffer, +0.31 R (+0.08 bis +0.53), grösster Rückgang 11 %,
kein Jahr im Minus. Zufällige Einstiege im Trend brachten dort -0.07 bis +0.11 R. Das ist die beste Schätzung für den Live-Bot.

## Was man wissen muss

- Stopweite und Zeitebenen wurden festgelegt, als die Zahlen ab 2023 schon bekannt waren. Die Zahl +0.41 R ist darum eher zu schön;
  realistisch ist etwas zwischen +0.14 und +0.4 R pro Trade.
- Shorts sind viel schwächer als Longs (+0.21 gegen +0.71 R) und ab 2023 fast bei null (+0.09 R).
- 2024 und 2025 brachten nur rund +0.2 R pro Trade, mit Coinbase-Kursen +0.1 R.
- 9 Verluste hintereinander kamen vor. BTC, ETH und SOL verlieren oft gleichzeitig.
- Hebel macht die Strategie nicht besser. Er senkt nur den Einsatz pro Trade; das Risiko bestimmt der Stop.

## Geprüft und verworfen

- Zusätzliche Filter (Tagestrend, BTC-Trend, Momentum, relative Stärke, Funding, ADX, RSI, Kaufdruck, Volatilität, Wochentag, Uhrzeit): keiner hilft in beiden Zeiträumen und bei allen Coin-Gruppen.
- 4- und 6-Std.-Kerzen dazu: mehr Signale, aber schlechter pro Trade und mehr Rückgang.
- Grösseres Ziel (1:3, 1:4): etwas mehr Gewinn pro Trade, weniger Treffer. 1:2 bleibt, wie gewünscht.
- News-Pause: bei Trades über mehrere Tage ohne Sinn und im Backtest nicht prüfbar, darum für Krypto entfernt.

## Mehr Signale: 2 bis 3 pro Tag

Auftrag vom 27.12.2026: mindestens 2 bis 3 Signale täglich. Die Regeln oben ergeben nur eines pro Woche. Verglichen ab 2023, ohne Kosten
(Stop 2.5 ATR, Ziel 1:2; Rückgang bei 0.25 % Risiko pro Trade):

| Weg | Signale/Tag | Treffer | Ø R (95-%-Bereich) | nach 0.15 % Kosten | Rückgang | offen höchstens |
|---|---|---|---|---|---|---|
| nur 24/12/8 Std., BTC/ETH/SOL (Regeln oben) | 0.15 | 48 % | +0.40 (+0.13 bis +0.66) | +0.36 | 2 % | 3 |
| **dazu 4, 2 und 1 Std., BTC/ETH/SOL** | **2.4** | **39 %** | **+0.16 (+0.07 bis +0.25)** | **+0.09** | **6 %** | **12** |
| 24 bis 4 Std., 10 Coins | 2.8 | 40 % | +0.17 (+0.02 bis +0.31) | +0.13 | 21 % | 49 |
| 24 bis 4 Std., 18 Coins | 4.9 | 39 % | +0.14 (+0.02 bis +0.27) | +0.11 | 36 % | 88 |
| 24 bis 2 Std., 18 Coins, je Coin ein Trade | 2.5 | 37 % | +0.09 (-0.01 bis +0.18) | +0.05 | 12 % | 18 |
| sieben weitere Trendstrategien daneben, 18 Coins, je Coin ein Trade | 1.6 | 38 % | +0.09 (-0.03 bis +0.19) | +0.06 | 17 % | 18 |

Mehr Coins heisst vor allem mehr gleichzeitige Trades in dieselbe Richtung, denn Krypto läuft zusammen. Kürzere Kerzen bei BTC, ETH und SOL
verteilen die Signale besser und bleiben auch mit Nachbarwerten (n 15–40, Volumen 1.5–3, Stop 1.5–4 ATR) in beiden Zeiträumen im Plus.

**Preis dafür:** Die zusätzlichen Trades sind kürzer (die Hälfte dauert höchstens einen guten Tag) und pro Stück weniger als halb so gut.
26 Verluste hintereinander kamen vor, 3 von 10 Monaten waren im Minus. Gebühren zählen hier wieder: ab etwa 0.5 % pro Trade bleibt nichts übrig.

**Verteilung ab 2023:** an 31 % der Tage kein Signal, an 19 % eines, an 23 % zwei bis drei, an 27 % vier oder mehr. Längste Pause 5 Tage.

**Risiko:** 0.5 % statt 1 % pro Trade, denn bis zu 12 Trades laufen gleichzeitig (zusammen höchstens 6 %). Die Tagesbremse greift nach 6 statt 3 Verlusten,
das ist gleich viel Geld wie vorher. Eine Grenze pro Richtung brachte weniger Signale und keinen kleineren Rückgang.

**Gegenprobe mit Coinbase-Kursen** (wie live, 2022 bis 2026, `backtest/ergebnis_coinbase.md`): 4122 Trades, 2.3 pro Tag, 38 % Treffer, +0.14 R (+0.06 bis +0.23)
ohne Kosten, jedes Jahr im Plus, Rückgang 14 %. Zufällige Einstiege bringen dort im Mittel +0.02 R. Mit 0.15 % Kosten bleiben +0.08 R, ab etwa 0.35 % nichts.
Die 1-Std.-Kerzen allein sind mit 0.15 % Kosten nur noch knapp im Plus (+0.02 R). Als Erwartung gilt diese Gegenprobe, nicht die höhere Binance-Zahl.
