# Backtest der aktiven Strategie

Quelle: binance, Signale 01.02.2018 bis 28.12.2026, erstellt 2026-12-29 16:12 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 2232 | 49.5 % | +0.330 | +736 | +73'554 | 1.70 | 5 % |
| 0.05 % | 2232 | 48.5 % | +0.275 | +614 | +61'433 | 1.55 | 7 % |
| 0.10 % | 2232 | 47.9 % | +0.223 | +498 | +49'813 | 1.43 | 10 % |
| 0.15 % | 2232 | 47.5 % | +0.171 | +382 | +38'193 | 1.31 | 13 % |
| 0.30 % | 2232 | 45.8 % | +0.015 | +33 | +3'333 | 1.02 | 50 % |
| 0.50 % | 2232 | 43.7 % | -0.193 | -431 | -43'146 | 0.74 | Konto leer |
| 1.30 % | 2232 | 32.5 % | -1.026 | -2291 | -229'064 | 0.20 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.255 bis +0.403 R, mit 0.15 % Kosten +0.097 bis +0.245 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 1028 | 49.2 % | +0.308 | +317 | +31'702 | 1.65 | 6 % |
| BTC/USD, mit | 1028 | 46.6 % | +0.117 | +121 | +12'075 | 1.20 | 15 % |
| ETH/USD, ohne | 793 | 49.2 % | +0.365 | +290 | +28'977 | 1.79 | 4 % |
| ETH/USD, mit | 793 | 47.9 % | +0.219 | +174 | +17'390 | 1.41 | 6 % |
| SOL/USD, ohne | 411 | 50.6 % | +0.313 | +129 | +12'875 | 1.68 | 6 % |
| SOL/USD, mit | 411 | 49.1 % | +0.212 | +87 | +8'728 | 1.42 | 8 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 1098 | 49.0 % | +0.315 | +346 | +34'614 | 1.65 | 10 % |
| LONG, mit | 1098 | 47.1 % | +0.147 | +161 | +16'144 | 1.26 | 18 % |
| SHORT, ohne | 1134 | 49.9 % | +0.343 | +389 | +38'940 | 1.75 | 6 % |
| SHORT, mit | 1134 | 48.0 % | +0.194 | +220 | +22'049 | 1.36 | 13 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 192 | 59.4 % | +0.624 | +120 | +11'971 | 2.68 | 4 % |
| 2018, mit | 192 | 58.9 % | +0.473 | +91 | +9'090 | 2.08 | 7 % |
| 2019, ohne | 217 | 41.0 % | +0.116 | +25 | +2'516 | 1.21 | 10 % |
| 2019, mit | 217 | 38.7 % | -0.046 | -10 | -993 | 0.93 | 23 % |
| 2020, ohne | 210 | 57.1 % | +0.564 | +118 | +11'836 | 2.36 | 4 % |
| 2020, mit | 210 | 54.3 % | +0.413 | +87 | +8'681 | 1.86 | 4 % |
| 2021, ohne | 166 | 57.8 % | +0.461 | +77 | +7'656 | 2.28 | 5 % |
| 2021, mit | 166 | 56.0 % | +0.359 | +60 | +5'956 | 1.89 | 5 % |
| 2022, ohne | 280 | 48.2 % | +0.269 | +75 | +7'531 | 1.55 | 8 % |
| 2022, mit | 280 | 47.5 % | +0.139 | +39 | +3'889 | 1.25 | 14 % |
| 2023, ohne | 312 | 49.0 % | +0.351 | +109 | +10'941 | 1.74 | 9 % |
| 2023, mit | 312 | 46.2 % | +0.144 | +45 | +4'505 | 1.25 | 13 % |
| 2024, ohne | 284 | 48.6 % | +0.308 | +87 | +8'744 | 1.62 | 6 % |
| 2024, mit | 284 | 47.5 % | +0.156 | +44 | +4'440 | 1.27 | 9 % |
| 2025, ohne | 282 | 46.8 % | +0.294 | +83 | +8'288 | 1.63 | 12 % |
| 2025, mit | 282 | 45.0 % | +0.126 | +36 | +3'567 | 1.23 | 16 % |
| 2026, ohne | 289 | 43.9 % | +0.141 | +41 | +4'069 | 1.26 | 10 % |
| 2026, mit | 289 | 40.8 % | -0.033 | -9 | -942 | 0.95 | 22 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 2232 | 49.5 % | +0.330 | +736 | +73'554 | 1.70 | 5 % |
| Zufall 1 | 2232 | 43.2 % | +0.051 | +115 | +11'486 | 1.11 | 28 % |
| Zufall 2 | 2232 | 42.0 % | +0.029 | +64 | +6'518 | 1.06 | 31 % |
| Zufall 3 | 2232 | 42.7 % | +0.019 | +44 | +4'303 | 1.04 | 27 % |
| Zufall 4 | 2232 | 43.0 % | +0.045 | +100 | +10'058 | 1.09 | 19 % |
| Zufall 5 | 2232 | 41.5 % | +0.034 | +77 | +7'718 | 1.07 | 31 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 2232 | 49.5 % | +0.330 | +736 | +73'554 | 1.70 | 5 % |
| Einstieg von Hand 15 Min nach Meldung | 1982 | 49.4 % | +0.280 | +555 | +55'899 | 1.62 | 6 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.77 | 1.51 |
| Sortino | 6.81 | 2.96 |
| Calmar | 5.30 | 1.24 |
| Ø Gewinn USD | +161 | +152 |
| Ø Verlust USD | -93 | -105 |
| Kosten USD | 0 | 35361 |
| Kosten in % der Brutto-Gewinne | 0 % | 20 % |
| Trades pro Tag | 0.69 | 0.69 |

Abstand zum Stop: in der Mitte 1.07 %, zum Ziel 2.13 %. Tage mit mindestens einem Trade: 29 %, höchstens 10 an einem Tag.

Ziel erreicht: 805, Stop erreicht: 1010, Zeit abgelaufen: 417. Haltedauer: in der Hälfte der Fälle höchstens 3.2 Std., längste 17 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 7.0 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
