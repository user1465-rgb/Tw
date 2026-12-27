# Backtest der aktiven Strategie

Quelle: coinbase, Signale 10.02.2022 bis 24.12.2026, erstellt 2026-12-27 21:54 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 751 | 49.1 % | +0.363 | +273 | +27'251 | 1.78 | 6 % |
| 0.05 % | 751 | 48.7 % | +0.304 | +229 | +22'859 | 1.61 | 6 % |
| 0.10 % | 751 | 48.3 % | +0.247 | +185 | +18'547 | 1.47 | 8 % |
| 0.15 % | 751 | 47.5 % | +0.190 | +142 | +14'235 | 1.34 | 10 % |
| 0.30 % | 751 | 46.9 % | +0.017 | +13 | +1'300 | 1.03 | 38 % |
| 0.50 % | 751 | 45.0 % | -0.212 | -159 | -15'948 | 0.73 | Konto leer |
| 1.30 % | 751 | 32.6 % | -1.131 | -849 | -84'938 | 0.17 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.241 bis +0.479 R, mit 0.15 % Kosten +0.067 bis +0.311 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 290 | 47.2 % | +0.320 | +93 | +9'291 | 1.65 | 5 % |
| BTC/USD, mit | 290 | 44.8 % | +0.096 | +28 | +2'779 | 1.16 | 13 % |
| ETH/USD, ohne | 259 | 50.6 % | +0.432 | +112 | +11'179 | 1.99 | 5 % |
| ETH/USD, mit | 259 | 49.4 % | +0.265 | +69 | +6'856 | 1.51 | 10 % |
| SOL/USD, ohne | 202 | 50.0 % | +0.336 | +68 | +6'781 | 1.71 | 5 % |
| SOL/USD, mit | 202 | 49.0 % | +0.228 | +46 | +4'600 | 1.43 | 8 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 391 | 47.8 % | +0.322 | +126 | +12'583 | 1.67 | 8 % |
| LONG, mit | 391 | 46.3 % | +0.139 | +54 | +5'418 | 1.24 | 16 % |
| SHORT, ohne | 360 | 50.6 % | +0.407 | +147 | +14'668 | 1.90 | 9 % |
| SHORT, mit | 360 | 48.9 % | +0.245 | +88 | +8'817 | 1.46 | 12 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2022, ohne | 134 | 53.7 % | +0.440 | +59 | +5'901 | 2.04 | 5 % |
| 2022, mit | 134 | 52.2 % | +0.292 | +39 | +3'917 | 1.59 | 7 % |
| 2023, ohne | 192 | 44.3 % | +0.283 | +54 | +5'435 | 1.56 | 9 % |
| 2023, mit | 192 | 43.2 % | +0.067 | +13 | +1'293 | 1.11 | 13 % |
| 2024, ohne | 143 | 53.8 % | +0.505 | +72 | +7'222 | 2.16 | 5 % |
| 2024, mit | 143 | 52.4 % | +0.356 | +51 | +5'084 | 1.70 | 6 % |
| 2025, ohne | 171 | 48.5 % | +0.325 | +56 | +5'565 | 1.70 | 8 % |
| 2025, mit | 171 | 46.2 % | +0.162 | +28 | +2'763 | 1.29 | 11 % |
| 2026, ohne | 111 | 46.8 % | +0.282 | +31 | +3'128 | 1.57 | 8 % |
| 2026, mit | 111 | 45.0 % | +0.106 | +12 | +1'178 | 1.18 | 11 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 751 | 49.1 % | +0.363 | +273 | +27'251 | 1.78 | 6 % |
| Zufall 1 | 751 | 41.7 % | -0.006 | -4 | -440 | 0.99 | 32 % |
| Zufall 2 | 751 | 43.8 % | +0.050 | +38 | +3'782 | 1.10 | 20 % |
| Zufall 3 | 751 | 42.3 % | +0.053 | +40 | +3'997 | 1.11 | 24 % |
| Zufall 4 | 751 | 41.0 % | -0.000 | -0 | -26 | 1.00 | 47 % |
| Zufall 5 | 751 | 43.9 % | +0.100 | +75 | +7'453 | 1.22 | 15 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 751 | 49.1 % | +0.363 | +273 | +27'251 | 1.78 | 6 % |
| Einstieg von Hand 15 Min nach Meldung | 680 | 49.0 % | +0.280 | +190 | +19'077 | 1.62 | 9 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.36 | 1.29 |
| Sortino | 5.55 | 2.38 |
| Calmar | 5.78 | 1.58 |
| Ø Gewinn USD | +169 | +158 |
| Ø Verlust USD | -92 | -107 |
| Kosten USD | 0 | 13016 |
| Kosten in % der Brutto-Gewinne | 0 % | 21 % |
| Trades pro Tag | 0.42 | 0.42 |

Abstand zum Stop: in der Mitte 0.96 %, zum Ziel 1.93 %. Tage mit mindestens einem Trade: 18 %, höchstens 12 an einem Tag.

Ziel erreicht: 285, Stop erreicht: 336, Zeit abgelaufen: 130. Haltedauer: in der Hälfte der Fälle höchstens 3.1 Std., längste 12 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 6.5 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
