# Backtest der aktiven Strategie

Quelle: coinbase, Signale 31.01.2022 bis 28.12.2026, erstellt 2026-12-29 15:40 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 1341 | 46.9 % | +0.263 | +353 | +35'266 | 1.54 | 8 % |
| 0.05 % | 1341 | 46.2 % | +0.207 | +278 | +27'775 | 1.40 | 10 % |
| 0.10 % | 1341 | 45.6 % | +0.152 | +204 | +20'414 | 1.28 | 12 % |
| 0.15 % | 1341 | 44.8 % | +0.097 | +131 | +13'053 | 1.17 | 15 % |
| 0.30 % | 1341 | 43.4 % | -0.067 | -90 | -9'031 | 0.90 | 99 % |
| 0.50 % | 1341 | 41.2 % | -0.287 | -385 | -38'475 | 0.64 | Konto leer |
| 1.30 % | 1341 | 29.7 % | -1.165 | -1563 | -156'254 | 0.16 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.173 bis +0.356 R, mit 0.15 % Kosten +0.005 bis +0.189 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 557 | 46.7 % | +0.253 | +141 | +14'101 | 1.51 | 7 % |
| BTC/USD, mit | 557 | 43.8 % | +0.044 | +25 | +2'473 | 1.07 | 24 % |
| ETH/USD, ohne | 431 | 45.2 % | +0.245 | +106 | +10'562 | 1.49 | 7 % |
| ETH/USD, mit | 431 | 43.9 % | +0.086 | +37 | +3'725 | 1.15 | 16 % |
| SOL/USD, ohne | 353 | 49.3 % | +0.300 | +106 | +10'603 | 1.65 | 8 % |
| SOL/USD, mit | 353 | 47.6 % | +0.194 | +69 | +6'855 | 1.37 | 10 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 679 | 46.7 % | +0.267 | +181 | +18'136 | 1.54 | 6 % |
| LONG, mit | 679 | 44.8 % | +0.093 | +63 | +6'303 | 1.16 | 19 % |
| SHORT, ohne | 662 | 47.1 % | +0.259 | +171 | +17'130 | 1.53 | 13 % |
| SHORT, mit | 662 | 44.9 % | +0.102 | +68 | +6'750 | 1.18 | 32 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2022, ohne | 242 | 47.5 % | +0.222 | +54 | +5'371 | 1.46 | 8 % |
| 2022, mit | 242 | 45.0 % | +0.086 | +21 | +2'091 | 1.16 | 14 % |
| 2023, ohne | 307 | 47.9 % | +0.338 | +104 | +10'362 | 1.71 | 8 % |
| 2023, mit | 307 | 45.3 % | +0.135 | +41 | +4'136 | 1.23 | 12 % |
| 2024, ohne | 291 | 48.5 % | +0.297 | +86 | +8'634 | 1.60 | 8 % |
| 2024, mit | 291 | 47.4 % | +0.148 | +43 | +4'302 | 1.26 | 11 % |
| 2025, ohne | 273 | 47.3 % | +0.268 | +73 | +7'319 | 1.56 | 9 % |
| 2025, mit | 273 | 44.7 % | +0.105 | +29 | +2'880 | 1.19 | 14 % |
| 2026, ohne | 228 | 42.5 % | +0.157 | +36 | +3'580 | 1.30 | 9 % |
| 2026, mit | 228 | 40.8 % | -0.016 | -4 | -355 | 0.98 | 19 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 1341 | 46.9 % | +0.263 | +353 | +35'266 | 1.54 | 8 % |
| Zufall 1 | 1341 | 43.8 % | +0.073 | +97 | +9'764 | 1.16 | 20 % |
| Zufall 2 | 1341 | 43.2 % | +0.040 | +54 | +5'413 | 1.08 | 41 % |
| Zufall 3 | 1341 | 42.4 % | +0.048 | +64 | +6'411 | 1.10 | 12 % |
| Zufall 4 | 1341 | 41.8 % | +0.034 | +46 | +4'597 | 1.07 | 20 % |
| Zufall 5 | 1341 | 44.8 % | +0.095 | +128 | +12'764 | 1.21 | 20 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 1341 | 46.9 % | +0.263 | +353 | +35'266 | 1.54 | 8 % |
| Einstieg von Hand 15 Min nach Meldung | 1244 | 46.8 % | +0.207 | +257 | +25'689 | 1.44 | 11 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.37 | 0.92 |
| Sortino | 5.44 | 1.67 |
| Calmar | 5.96 | 0.86 |
| Ø Gewinn USD | +160 | +151 |
| Ø Verlust USD | -92 | -105 |
| Kosten USD | 0 | 22213 |
| Kosten in % der Brutto-Gewinne | 0 % | 22 % |
| Trades pro Tag | 0.75 | 0.75 |

Abstand zum Stop: in der Mitte 1.00 %, zum Ziel 2.00 %. Tage mit mindestens einem Trade: 31 %, höchstens 11 an einem Tag.

Ziel erreicht: 455, Stop erreicht: 631, Zeit abgelaufen: 255. Haltedauer: in der Hälfte der Fälle höchstens 3.3 Std., längste 12 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 7.6 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
