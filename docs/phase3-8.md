# Ergebnisse der Phasen 3 bis 8

Stand 26. Dezember 2026. Von allen getesteten Strategien bleibt eine übrig: Trendfolge auf 4- und 6-Stunden-Kerzen mit nachgezogenem Stop. Alles andere ist nach Kosten nicht stabil genug und wird verworfen. Am Live-Bot ist nichts geändert.

Messlatte: Futures mit 0,15 % pro Trade plus echtem Funding. 1 R ist das Risiko eines Trades. Entwickelt wurde auf 2018 bis 2022, geprüft ab 2023.

## Was bleibt: Trendfolge

| Punkt | Regel |
|---|---|
| Märkte | BTC, ETH, SOL, Long und Short |
| Einstieg | Schlusskurs über dem Hoch der letzten 20 Kerzen und über der EMA 200, Short umgekehrt; wie heute, aber auf 4- und 6-Std.-Kerzen |
| Stop-Loss | 2 × ATR |
| Ausstieg | kein festes Ziel; der Stop folgt mit 4 × ATR Abstand dem besten Kurs, angepasst beim Kerzenschluss |
| Zeitlimit | 72 Kerzen (12 bzw. 18 Tage) |

| | heute, ab 2023 | Trendfolge, ab 2023 |
|---|---|---|
| Ergebnis pro Trade | −0,053 R (−0,08 bis −0,02) | +0,269 R (+0,06 bis +0,51) |
| Treffer | 68 % | 37 % |
| Ø Gewinn / Ø Verlust | +0,42 / −1,07 R | +2,24 / −0,91 R |
| Trades pro Woche | 33 | 4 |
| Grösster Rückgang bei 1 % Risiko | Konto leer | 14 % |

In Klammern steht der 95-%-Bereich.

**Dafür spricht:** Auf 2, 4, 6 und 12 Stunden sind alle 240 geprüften Einstellungen in beiden Zeiträumen im Plus. Jedes Jahr seit 2018 ist im Plus. Long und Short verdienen beide. Es funktioniert auch von Hand: 15 Minuten später einsteigen und den Stop nachts nicht nachziehen ergibt +0,288 R.

**Dagegen spricht:**

- Wird die Einstellung jedes Jahr nur aus der Vergangenheit gewählt, bleiben +0,132 R (−0,05 bis +0,32). Das ist die ehrlichere Erwartung, und sie ist nicht gesichert.
- Bei 7 anderen Coins sind es ab 2023 nur +0,063 R (−0,09 bis +0,22).
- Die besten 5 % der Trades bringen mehr als den ganzen Gewinn. Wer einen davon auslässt, verliert den Vorteil.
- Es gab 28 Verluste in Folge.
- Ein guter Teil kommt allein aus der Trendrichtung: Zufällige Einstiege auf der richtigen Seite der EMA 200 bringen auf 4 Std. +0,12 R.
- Als Spot nur Long mit 1,3 % Kosten bleiben +0,084 R (−0,23 bis +0,44), also kein nachgewiesener Vorteil.

## Was verworfen ist

| Idee | Ergebnis ab 2023 | Urteil |
|---|---|---|
| Heutige Strategie BO1, BO2, BO4 | −0,053 R | nachweisbar negativ |
| Trend Pullback | 4 Std. +0,14 R, aber nur etwa 20 Trades pro Jahr; andere Coins null | zu wenig Daten |
| Breakout mit Retest | gleich gut oder schlechter als der direkte Einstieg | kein Vorteil |
| Liquidity Sweeps | 0,00 R | kein Vorteil |
| Range Trading | 4 Std. 0,00 R, auch im Seitwärtsmarkt negativ | kein Vorteil |
| Momentum | 4 Std. bis 2022 +0,39 R, danach −0,01 R | nicht stabil |
| Ziele A, B, C und Teilgewinn E | schlechter als der nachgezogene Stop | verworfen |
| 1-Std.-Kerzen allgemein | Kosten fressen den Vorteil | verworfen |
| Aufbau 4H → 1H → 15M | beste Variante bis 2022 +0,17 R, danach +0,02 R (162 Varianten) | kein Vorteil |

## Phase 5: Marktphasen, Bitcoin, relative Stärke

Die Marktphasen A bis H sind in `research/merkmale.py` mathematisch festgelegt. A bis E und H schliessen sich aus, F und G (hohe und niedrige Volatilität) laufen daneben.

- **Marktphasen als Schalter helfen nicht.** Ein starker Aufwärtstrend brachte Longs bis 2022 +0,02 R und danach +0,70 R, der schwache +0,40 R und danach +0,05 R. Solche Sprünge sind Zufall.
- **Bitcoin-Filter:** Altcoin-Longs bei schwachem Bitcoin waren bis 2022 klar schlechter (−0,19 gegen +0,33 R), ab 2023 gab es keinen Unterschied (+0,15 gegen +0,14 R).
- **Relative Stärke und BTC-Dominanz:** kein stabiler Nutzen.
- **Hohe Volatilität** war bei BTC, ETH und SOL in beiden Zeiträumen schwächer, bei anderen Coins nicht durchgehend.

## Phase 6: Orderflow und Score

Unterschied zwischen der besseren und der schlechteren Hälfte der Trades. Ein brauchbarer Filter müsste in beiden Zeiträumen klar über null liegen. Bei Open Interest, Long/Short und Orderbuch beginnen die Daten später, darum liegt die Grenze dort bei 2024 bzw. 2025.

| Filter | erster Zeitraum | zweiter Zeitraum |
|---|---|---|
| Funding günstig | −0,11 R | +0,18 R |
| Open Interest steigt | −0,25 R | +0,35 R |
| Gegen die Long/Short-Masse | +0,07 R | −0,15 R |
| CVD Futures | +0,33 R | −0,09 R |
| CVD Spot | +0,53 R | +0,04 R |
| Orderbuch-Ungleichgewicht | −0,12 R | −0,37 R |
| Futures- gegen Spot-Volumen | −0,30 R | +0,41 R |

**Kein Orderflow-Filter besteht.** Liquidationen sind nicht testbar, weil es keine freie Historie gibt.

**Score 0 bis 100:** Die Gewichte lernt ein Modell nur aus früheren Jahren (10 Coins). Der Score ist ein Rang, keine Gewinnwahrscheinlichkeit. Ergebnis 2021 bis 2026:

| Score | BTC, ETH, SOL | Treffer | Rückgang | 7 andere Coins |
|---|---|---|---|---|
| 0 bis 25 | +0,01 R | 31 % | 48 % | −0,04 R |
| 25 bis 50 | +0,37 R | 40 % | 7 % | +0,05 R |
| 50 bis 75 | +0,10 R | 33 % | 17 % | +0,10 R |
| 75 bis 100 | +0,29 R | 39 % | 14 % | +0,27 R |

Trades unter 25 sind schwach. Als Filter für BTC, ETH und SOL verbessert der Score den Prüfzeitraum aber nicht (+0,265 statt +0,269 R). Er wird darum angezeigt und mitgeschrieben, aber er filtert nicht.

## Phase 7: Risiko für das ganze Konto

| Regel, ab 2023 | Trades pro Jahr | Ergebnis pro Trade | Rückgang bei 1 % | schlimmster Tag |
|---|---|---|---|---|
| ohne Grenze | 204 | +0,269 R | 14 % | −6,2 % |
| höchstens 4 in eine Richtung | 167 | +0,240 R | 15 % | −4,2 % |
| höchstens 2 in eine Richtung | 100 | +0,194 R | 14 % | −2,4 % |

Vorschlag: höchstens 4 Trades in eine Richtung und 0,5 % Risiko pro Trade. Das halbiert Gewinn und Verlust gegenüber heute.

`bot/risiko.py` trennt Spot und Futures: Spot nur Long und nie mehr als das Konto. Futures mit Pflicht-Stop, höchstens 5-fachem Hebel pro Position, höchstens doppeltem Konto insgesamt und einer Liquidation, die mindestens doppelt so weit weg ist wie der Stop. Das Modul ist getestet, aber noch nicht im Live-Bot aktiv.

## Phase 8: mehr Coins

Zehn Coins (dazu XRP, BNB, DOGE, LINK, AVAX, ADA, LTC) bringen ab 2023 bei höchstens 4 Trades je Richtung +0,151 R und 31 % Rückgang. BTC, ETH und SOL allein kommen auf +0,240 R und 15 %. Auch die Auswahl nach Score, Volumen oder relativer Stärke ändert das nicht. **Es bleibt bei BTC, ETH und SOL.** Spread und Orderbuch der anderen Coins wurden darum nicht mehr geprüft.

## Grenzen dieser Tests

- Es wurden über 1'200 Varianten gerechnet. Die Daten ab 2023 sind dabei angeschaut worden. Ein Teil des Vorteils kann Glück bei der Auswahl sein.
- BTC, ETH und SOL haben sich gut entwickelt. Das hilft jeder Trendfolge im Rückblick.
- Spread und Slippage sind mit 0,05 % angenommen, nicht gemessen. Mit doppelten Kosten (0,30 %) bleiben +0,226 R.
- Den sauberen Beweis kann nur Paper Trading ab jetzt liefern. Bei etwa 4 Trades pro Woche dauert es rund ein Jahr bis zu 200 Trades.

Alle Tabellen: [`research/ergebnis_phase4.md`](../research/ergebnis_phase4.md). Neu rechnen: `python research/daten.py`, dann `auswertung.py`, `bericht.py`, `mtf.py`, `phase5.py`, `score.py` und `portfolio.py`.
