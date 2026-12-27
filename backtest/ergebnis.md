# Backtest der aktiven Strategie

Quelle: binance, Signale 01.02.2018 bis 24.12.2026, erstellt 2026-12-27 20:36 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 1.5-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 1914 | 52.7 % | +0.268 | +514 | +51'383 | 1.61 | 5 % |
| 0.05 % | 1914 | 51.9 % | +0.216 | +413 | +41'304 | 1.46 | 6 % |
| 0.10 % | 1914 | 51.7 % | +0.165 | +316 | +31'608 | 1.34 | 7 % |
| 0.15 % | 1914 | 51.4 % | +0.114 | +219 | +21'911 | 1.22 | 12 % |
| 0.30 % | 1914 | 49.9 % | -0.038 | -72 | -7'178 | 0.94 | 90 % |
| 0.50 % | 1914 | 48.3 % | -0.240 | -460 | -45'964 | 0.65 | Konto leer |
| 1.30 % | 1914 | 32.1 % | -1.051 | -2011 | -201'109 | 0.12 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.200 bis +0.332 R, mit 0.15 % Kosten +0.044 bis +0.179 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 963 | 53.2 % | +0.268 | +258 | +25'840 | 1.61 | 5 % |
| BTC/USD, mit | 963 | 51.6 % | +0.087 | +84 | +8'386 | 1.17 | 18 % |
| ETH/USD, ohne | 612 | 53.8 % | +0.316 | +194 | +19'358 | 1.75 | 3 % |
| ETH/USD, mit | 612 | 52.6 % | +0.175 | +107 | +10'707 | 1.36 | 10 % |
| SOL/USD, ohne | 339 | 49.3 % | +0.182 | +62 | +6'185 | 1.39 | 6 % |
| SOL/USD, mit | 339 | 48.4 % | +0.083 | +28 | +2'818 | 1.16 | 9 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 936 | 53.8 % | +0.299 | +280 | +27'967 | 1.69 | 4 % |
| LONG, mit | 936 | 52.7 % | +0.135 | +126 | +12'599 | 1.26 | 16 % |
| SHORT, ohne | 978 | 51.5 % | +0.239 | +234 | +23'416 | 1.54 | 5 % |
| SHORT, mit | 978 | 50.1 % | +0.095 | +93 | +9'312 | 1.18 | 22 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 183 | 61.2 % | +0.448 | +82 | +8'192 | 2.26 | 5 % |
| 2018, mit | 183 | 60.1 % | +0.308 | +56 | +5'635 | 1.74 | 9 % |
| 2019, ohne | 149 | 55.7 % | +0.327 | +49 | +4'879 | 1.80 | 6 % |
| 2019, mit | 149 | 54.4 % | +0.169 | +25 | +2'520 | 1.35 | 10 % |
| 2020, ohne | 190 | 61.1 % | +0.488 | +93 | +9'266 | 2.31 | 4 % |
| 2020, mit | 190 | 59.5 % | +0.343 | +65 | +6'513 | 1.80 | 5 % |
| 2021, ohne | 165 | 60.6 % | +0.420 | +69 | +6'937 | 2.24 | 7 % |
| 2021, mit | 165 | 60.0 % | +0.324 | +53 | +5'346 | 1.86 | 8 % |
| 2022, ohne | 241 | 50.6 % | +0.226 | +54 | +5'441 | 1.49 | 8 % |
| 2022, mit | 241 | 49.4 % | +0.097 | +23 | +2'330 | 1.19 | 13 % |
| 2023, ohne | 247 | 47.0 % | +0.173 | +43 | +4'276 | 1.36 | 8 % |
| 2023, mit | 247 | 45.3 % | -0.029 | -7 | -722 | 0.95 | 24 % |
| 2024, ohne | 250 | 50.8 % | +0.224 | +56 | +5'589 | 1.47 | 6 % |
| 2024, mit | 250 | 49.6 % | +0.071 | +18 | +1'770 | 1.13 | 11 % |
| 2025, ohne | 240 | 49.6 % | +0.207 | +50 | +4'979 | 1.45 | 9 % |
| 2025, mit | 240 | 47.9 % | +0.039 | +9 | +930 | 1.07 | 19 % |
| 2026, ohne | 249 | 45.4 % | +0.073 | +18 | +1'826 | 1.14 | 10 % |
| 2026, mit | 249 | 44.2 % | -0.097 | -24 | -2'411 | 0.84 | 33 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 1914 | 52.7 % | +0.268 | +514 | +51'383 | 1.61 | 5 % |
| Zufall 1 | 1913 | 47.4 % | +0.097 | +186 | +18'663 | 1.22 | 19 % |
| Zufall 2 | 1914 | 44.9 % | +0.052 | +100 | +9'963 | 1.11 | 17 % |
| Zufall 3 | 1914 | 45.6 % | +0.049 | +95 | +9'476 | 1.11 | 23 % |
| Zufall 4 | 1913 | 44.4 % | +0.012 | +23 | +2'292 | 1.03 | 50 % |
| Zufall 5 | 1913 | 43.7 % | -0.002 | -4 | -386 | 1.00 | 53 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 1914 | 52.7 % | +0.268 | +514 | +51'383 | 1.61 | 5 % |
| Einstieg von Hand 15 Min nach Meldung | 1723 | 51.7 % | +0.201 | +346 | +34'517 | 1.46 | 6 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.57 | 1.15 |
| Sortino | 5.46 | 1.96 |
| Calmar | 4.65 | 0.56 |
| Ø Gewinn USD | +134 | +122 |
| Ø Verlust USD | -93 | -106 |
| Kosten USD | 0 | 29471 |
| Kosten in % der Brutto-Gewinne | 0 % | 22 % |
| Trades pro Tag | 0.59 | 0.59 |

Abstand zum Stop: in der Mitte 1.09 %, zum Ziel 1.63 %. Tage mit mindestens einem Trade: 27 %, höchstens 8 an einem Tag.

Ziel erreicht: 856, Stop erreicht: 810, Zeit abgelaufen: 248. Haltedauer: in der Hälfte der Fälle höchstens 2.8 Std., längste 12 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 6.9 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
