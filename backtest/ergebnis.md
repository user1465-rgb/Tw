# Backtest der aktiven Strategie

Quelle: binance, Signale 01.02.2018 bis 24.12.2026, erstellt 2026-12-27 20:45 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 1.5-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 1291 | 54.5 % | +0.326 | +421 | +42'071 | 1.78 | 4 % |
| 0.05 % | 1291 | 54.1 % | +0.271 | +350 | +35'026 | 1.61 | 4 % |
| 0.10 % | 1291 | 53.9 % | +0.219 | +282 | +28'215 | 1.47 | 5 % |
| 0.15 % | 1291 | 53.3 % | +0.166 | +214 | +21'403 | 1.34 | 9 % |
| 0.30 % | 1291 | 51.8 % | +0.008 | +10 | +970 | 1.01 | 52 % |
| 0.50 % | 1291 | 50.3 % | -0.204 | -263 | -26'275 | 0.70 | Konto leer |
| 1.30 % | 1291 | 32.8 % | -1.048 | -1353 | -135'254 | 0.12 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.248 bis +0.401 R, mit 0.15 % Kosten +0.086 bis +0.242 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 581 | 54.9 % | +0.334 | +194 | +19'383 | 1.79 | 4 % |
| BTC/USD, mit | 581 | 54.0 % | +0.139 | +81 | +8'077 | 1.27 | 10 % |
| ETH/USD, ohne | 472 | 56.6 % | +0.387 | +183 | +18'264 | 1.99 | 5 % |
| ETH/USD, mit | 472 | 55.1 % | +0.240 | +113 | +11'313 | 1.52 | 11 % |
| SOL/USD, ohne | 238 | 49.2 % | +0.186 | +44 | +4'425 | 1.40 | 5 % |
| SOL/USD, mit | 238 | 47.9 % | +0.085 | +20 | +2'013 | 1.16 | 7 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 636 | 56.3 % | +0.369 | +235 | +23'462 | 1.91 | 3 % |
| LONG, mit | 636 | 55.3 % | +0.199 | +127 | +12'663 | 1.41 | 10 % |
| SHORT, ohne | 655 | 52.7 % | +0.284 | +186 | +18'610 | 1.66 | 4 % |
| SHORT, mit | 655 | 51.3 % | +0.133 | +87 | +8'741 | 1.27 | 10 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 117 | 60.7 % | +0.477 | +56 | +5'576 | 2.34 | 4 % |
| 2018, mit | 117 | 60.7 % | +0.326 | +38 | +3'818 | 1.78 | 7 % |
| 2019, ohne | 103 | 54.4 % | +0.317 | +33 | +3'262 | 1.77 | 5 % |
| 2019, mit | 103 | 53.4 % | +0.158 | +16 | +1'623 | 1.33 | 7 % |
| 2020, ohne | 127 | 64.6 % | +0.554 | +70 | +7'034 | 2.64 | 4 % |
| 2020, mit | 127 | 62.2 % | +0.401 | +51 | +5'094 | 2.03 | 5 % |
| 2021, ohne | 83 | 60.2 % | +0.463 | +38 | +3'843 | 2.45 | 2 % |
| 2021, mit | 83 | 60.2 % | +0.364 | +30 | +3'017 | 2.02 | 3 % |
| 2022, ohne | 170 | 55.3 % | +0.336 | +57 | +5'720 | 1.83 | 7 % |
| 2022, mit | 170 | 52.9 % | +0.202 | +34 | +3'434 | 1.43 | 10 % |
| 2023, ohne | 203 | 48.8 % | +0.218 | +44 | +4'432 | 1.48 | 8 % |
| 2023, mit | 203 | 47.3 % | +0.010 | +2 | +211 | 1.02 | 16 % |
| 2024, ohne | 168 | 54.2 % | +0.311 | +52 | +5'228 | 1.69 | 4 % |
| 2024, mit | 168 | 52.4 % | +0.159 | +27 | +2'674 | 1.31 | 6 % |
| 2025, ohne | 178 | 51.1 % | +0.276 | +49 | +4'906 | 1.62 | 7 % |
| 2025, mit | 178 | 51.1 % | +0.107 | +19 | +1'911 | 1.20 | 11 % |
| 2026, ohne | 142 | 48.6 % | +0.146 | +21 | +2'069 | 1.29 | 8 % |
| 2026, mit | 142 | 47.9 % | -0.027 | -4 | -378 | 0.96 | 19 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 1291 | 54.5 % | +0.326 | +421 | +42'071 | 1.78 | 4 % |
| Zufall 1 | 1291 | 45.2 % | +0.045 | +58 | +5'770 | 1.10 | 19 % |
| Zufall 2 | 1290 | 45.0 % | +0.048 | +62 | +6'237 | 1.10 | 20 % |
| Zufall 3 | 1291 | 46.1 % | +0.036 | +47 | +4'681 | 1.08 | 22 % |
| Zufall 4 | 1290 | 44.6 % | +0.011 | +14 | +1'358 | 1.02 | 29 % |
| Zufall 5 | 1291 | 44.6 % | +0.015 | +20 | +1'990 | 1.03 | 31 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 1291 | 54.5 % | +0.326 | +421 | +42'071 | 1.78 | 4 % |
| Einstieg von Hand 15 Min nach Meldung | 1136 | 54.3 % | +0.256 | +290 | +29'171 | 1.62 | 5 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.54 | 1.37 |
| Sortino | 5.74 | 2.44 |
| Calmar | 3.64 | 0.82 |
| Ø Gewinn USD | +137 | +124 |
| Ø Verlust USD | -92 | -106 |
| Kosten USD | 0 | 20668 |
| Kosten in % der Brutto-Gewinne | 0 % | 21 % |
| Trades pro Tag | 0.40 | 0.40 |

Abstand zum Stop: in der Mitte 1.04 %, zum Ziel 1.57 %. Tage mit mindestens einem Trade: 19 %, höchstens 8 an einem Tag.

Ziel erreicht: 617, Stop erreicht: 519, Zeit abgelaufen: 155. Haltedauer: in der Hälfte der Fälle höchstens 2.5 Std., längste 12 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 6.9 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
