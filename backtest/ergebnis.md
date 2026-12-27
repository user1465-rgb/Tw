# Backtest der aktiven Strategie

Quelle: binance, Signale 01.02.2018 bis 24.12.2026, erstellt 2026-12-27 20:17 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 1.5-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 2556 | 52.3 % | +0.261 | +668 | +66'835 | 1.59 | 4 % |
| 0.05 % | 2556 | 51.6 % | +0.213 | +543 | +54'340 | 1.46 | 6 % |
| 0.10 % | 2556 | 51.3 % | +0.166 | +424 | +42'390 | 1.34 | 8 % |
| 0.15 % | 2556 | 50.9 % | +0.119 | +304 | +30'440 | 1.23 | 12 % |
| 0.30 % | 2556 | 49.7 % | -0.021 | -54 | -5'409 | 0.96 | 84 % |
| 0.50 % | 2556 | 48.3 % | -0.208 | -532 | -53'207 | 0.69 | Konto leer |
| 1.30 % | 2556 | 34.6 % | -0.956 | -2444 | -244'401 | 0.16 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.201 bis +0.321 R, mit 0.15 % Kosten +0.059 bis +0.181 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| ADA/USD, ohne | 281 | 49.5 % | +0.199 | +56 | +5'581 | 1.43 | 8 % |
| ADA/USD, mit | 281 | 48.0 % | +0.095 | +27 | +2'657 | 1.18 | 11 % |
| BTC/USD, ohne | 946 | 53.2 % | +0.267 | +253 | +25'290 | 1.61 | 5 % |
| BTC/USD, mit | 946 | 51.6 % | +0.086 | +81 | +8'122 | 1.16 | 17 % |
| ETH/USD, ohne | 600 | 53.5 % | +0.308 | +185 | +18'494 | 1.73 | 4 % |
| ETH/USD, mit | 600 | 52.3 % | +0.166 | +100 | +9'980 | 1.34 | 10 % |
| LTC/USD, ohne | 407 | 52.1 % | +0.274 | +111 | +11'141 | 1.63 | 5 % |
| LTC/USD, mit | 407 | 50.9 % | +0.161 | +66 | +6'550 | 1.33 | 7 % |
| SOL/USD, ohne | 322 | 50.0 % | +0.197 | +63 | +6'329 | 1.42 | 5 % |
| SOL/USD, mit | 322 | 49.1 % | +0.097 | +31 | +3'131 | 1.19 | 7 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 1187 | 54.3 % | +0.312 | +370 | +36'986 | 1.73 | 5 % |
| LONG, mit | 1187 | 53.1 % | +0.157 | +187 | +18'683 | 1.31 | 16 % |
| SHORT, ohne | 1369 | 50.5 % | +0.218 | +298 | +29'849 | 1.48 | 7 % |
| SHORT, mit | 1369 | 49.1 % | +0.086 | +118 | +11'758 | 1.17 | 21 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 261 | 61.7 % | +0.470 | +123 | +12'275 | 2.35 | 4 % |
| 2018, mit | 261 | 60.9 % | +0.344 | +90 | +8'989 | 1.86 | 8 % |
| 2019, ohne | 241 | 51.9 % | +0.244 | +59 | +5'875 | 1.56 | 9 % |
| 2019, mit | 241 | 49.8 % | +0.105 | +25 | +2'538 | 1.21 | 18 % |
| 2020, ohne | 269 | 59.1 % | +0.424 | +114 | +11'403 | 2.08 | 5 % |
| 2020, mit | 269 | 57.2 % | +0.286 | +77 | +7'701 | 1.64 | 7 % |
| 2021, ohne | 237 | 57.0 % | +0.347 | +82 | +8'226 | 1.90 | 8 % |
| 2021, mit | 237 | 56.5 % | +0.255 | +60 | +6'041 | 1.60 | 9 % |
| 2022, ohne | 310 | 52.9 % | +0.300 | +93 | +9'290 | 1.71 | 9 % |
| 2022, mit | 310 | 51.9 % | +0.178 | +55 | +5'505 | 1.37 | 13 % |
| 2023, ohne | 336 | 47.6 % | +0.180 | +61 | +6'059 | 1.38 | 10 % |
| 2023, mit | 336 | 45.8 % | -0.005 | -2 | -163 | 0.99 | 27 % |
| 2024, ohne | 302 | 50.3 % | +0.214 | +65 | +6'476 | 1.45 | 7 % |
| 2024, mit | 302 | 49.0 % | +0.069 | +21 | +2'094 | 1.13 | 10 % |
| 2025, ohne | 293 | 49.5 % | +0.208 | +61 | +6'088 | 1.45 | 15 % |
| 2025, mit | 293 | 48.1 % | +0.052 | +15 | +1'525 | 1.10 | 20 % |
| 2026, ohne | 307 | 44.0 % | +0.037 | +11 | +1'142 | 1.07 | 12 % |
| 2026, mit | 307 | 42.7 % | -0.123 | -38 | -3'790 | 0.80 | 45 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 2556 | 52.3 % | +0.261 | +668 | +66'835 | 1.59 | 4 % |
| Zufall 1 | 2556 | 46.5 % | +0.086 | +219 | +21'921 | 1.19 | 14 % |
| Zufall 2 | 2555 | 45.2 % | +0.042 | +108 | +10'783 | 1.09 | 25 % |
| Zufall 3 | 2556 | 44.0 % | +0.005 | +13 | +1'275 | 1.01 | 55 % |
| Zufall 4 | 2555 | 44.9 % | +0.023 | +58 | +5'813 | 1.05 | 38 % |
| Zufall 5 | 2556 | 45.7 % | +0.041 | +105 | +10'526 | 1.09 | 27 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 2556 | 52.3 % | +0.261 | +668 | +66'835 | 1.59 | 4 % |
| Einstieg von Hand 15 Min nach Meldung | 2301 | 51.7 % | +0.200 | +461 | +46'042 | 1.46 | 7 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.72 | 1.30 |
| Sortino | 5.93 | 2.29 |
| Calmar | 4.31 | 0.63 |
| Ø Gewinn USD | +134 | +124 |
| Ø Verlust USD | -92 | -104 |
| Kosten USD | 0 | 36395 |
| Kosten in % der Brutto-Gewinne | 0 % | 20 % |
| Trades pro Tag | 0.79 | 0.79 |

Abstand zum Stop: in der Mitte 1.22 %, zum Ziel 1.82 %. Tage mit mindestens einem Trade: 30 %, höchstens 11 an einem Tag.

Ziel erreicht: 1135, Stop erreicht: 1084, Zeit abgelaufen: 337. Haltedauer: in der Hälfte der Fälle höchstens 2.8 Std., längste 12 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 6.9 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
