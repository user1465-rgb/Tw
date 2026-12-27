# Backtest der aktiven Strategie

Quelle: coinbase, Signale 31.01.2022 bis 25.12.2026, erstellt 2026-12-27 20:40 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 1.5-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 781 | 52.1 % | +0.279 | +218 | +21'754 | 1.64 | 6 % |
| 0.05 % | 781 | 52.0 % | +0.222 | +173 | +17'307 | 1.48 | 7 % |
| 0.10 % | 781 | 51.6 % | +0.166 | +129 | +12'935 | 1.34 | 9 % |
| 0.15 % | 781 | 50.7 % | +0.110 | +86 | +8'563 | 1.21 | 14 % |
| 0.30 % | 781 | 49.6 % | -0.058 | -46 | -4'553 | 0.90 | 64 % |
| 0.50 % | 781 | 48.0 % | -0.282 | -220 | -22'042 | 0.61 | Konto leer |
| 1.30 % | 781 | 29.4 % | -1.178 | -920 | -91'995 | 0.10 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.178 bis +0.380 R, mit 0.15 % Kosten +0.010 bis +0.213 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 338 | 52.1 % | +0.276 | +93 | +9'316 | 1.62 | 4 % |
| BTC/USD, mit | 338 | 50.6 % | +0.063 | +21 | +2'138 | 1.11 | 19 % |
| ETH/USD, ohne | 257 | 52.9 % | +0.309 | +79 | +7'948 | 1.74 | 9 % |
| ETH/USD, mit | 257 | 51.4 % | +0.152 | +39 | +3'903 | 1.30 | 17 % |
| SOL/USD, ohne | 186 | 51.1 % | +0.241 | +45 | +4'490 | 1.54 | 4 % |
| SOL/USD, mit | 186 | 50.0 % | +0.136 | +25 | +2'522 | 1.27 | 6 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 392 | 51.5 % | +0.264 | +104 | +10'362 | 1.58 | 6 % |
| LONG, mit | 392 | 51.0 % | +0.084 | +33 | +3'289 | 1.15 | 17 % |
| SHORT, ohne | 389 | 52.7 % | +0.293 | +114 | +11'392 | 1.70 | 5 % |
| SHORT, mit | 389 | 50.4 % | +0.136 | +53 | +5'274 | 1.27 | 12 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2022, ohne | 145 | 57.2 % | +0.384 | +56 | +5'565 | 2.01 | 6 % |
| 2022, mit | 145 | 56.6 % | +0.241 | +35 | +3'495 | 1.55 | 9 % |
| 2023, ohne | 188 | 50.0 % | +0.241 | +45 | +4'527 | 1.54 | 6 % |
| 2023, mit | 188 | 47.9 % | +0.035 | +7 | +667 | 1.06 | 12 % |
| 2024, ohne | 168 | 56.5 % | +0.401 | +67 | +6'734 | 1.97 | 4 % |
| 2024, mit | 168 | 55.4 % | +0.249 | +42 | +4'185 | 1.53 | 5 % |
| 2025, ohne | 161 | 50.9 % | +0.252 | +41 | +4'060 | 1.56 | 8 % |
| 2025, mit | 161 | 50.3 % | +0.086 | +14 | +1'377 | 1.16 | 14 % |
| 2026, ohne | 119 | 44.5 % | +0.073 | +9 | +868 | 1.14 | 12 % |
| 2026, mit | 119 | 42.0 % | -0.098 | -12 | -1'162 | 0.84 | 21 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 781 | 52.1 % | +0.279 | +218 | +21'754 | 1.64 | 6 % |
| Zufall 1 | 781 | 43.9 % | +0.021 | +17 | +1'670 | 1.05 | 20 % |
| Zufall 2 | 781 | 45.3 % | +0.052 | +41 | +4'092 | 1.11 | 16 % |
| Zufall 3 | 781 | 43.1 % | -0.022 | -17 | -1'738 | 0.95 | 52 % |
| Zufall 4 | 780 | 43.7 % | +0.018 | +14 | +1'428 | 1.04 | 19 % |
| Zufall 5 | 781 | 43.3 % | +0.004 | +3 | +334 | 1.01 | 21 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 781 | 52.1 % | +0.279 | +218 | +21'754 | 1.64 | 6 % |
| Einstieg von Hand 15 Min nach Meldung | 700 | 51.4 % | +0.176 | +123 | +12'483 | 1.41 | 11 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.28 | 0.94 |
| Sortino | 4.97 | 1.62 |
| Calmar | 3.40 | 0.61 |
| Ø Gewinn USD | +138 | +124 |
| Ø Verlust USD | -92 | -106 |
| Kosten USD | 0 | 13191 |
| Kosten in % der Brutto-Gewinne | 0 % | 24 % |
| Trades pro Tag | 0.44 | 0.44 |

Abstand zum Stop: in der Mitte 0.98 %, zum Ziel 1.47 %. Tage mit mindestens einem Trade: 19 %, höchstens 8 an einem Tag.

Ziel erreicht: 362, Stop erreicht: 330, Zeit abgelaufen: 89. Haltedauer: in der Hälfte der Fälle höchstens 2.5 Std., längste 12 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 7.6 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
