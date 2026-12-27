# Backtest der aktiven Strategie

Quelle: coinbase, Signale 31.01.2022 bis 25.12.2026, erstellt 2026-12-27 20:30 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 1.5-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 1127 | 49.2 % | +0.190 | +214 | +21'372 | 1.40 | 10 % |
| 0.05 % | 1127 | 48.8 % | +0.134 | +151 | +15'124 | 1.27 | 11 % |
| 0.10 % | 1127 | 48.4 % | +0.080 | +90 | +8'969 | 1.15 | 18 % |
| 0.15 % | 1127 | 47.6 % | +0.025 | +28 | +2'814 | 1.04 | 30 % |
| 0.30 % | 1127 | 46.4 % | -0.139 | -157 | -15'651 | 0.78 | Konto leer |
| 0.50 % | 1127 | 44.5 % | -0.357 | -403 | -40'271 | 0.53 | Konto leer |
| 1.30 % | 1127 | 26.9 % | -1.231 | -1388 | -138'750 | 0.09 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.108 bis +0.269 R, mit 0.15 % Kosten -0.055 bis +0.107 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 520 | 48.7 % | +0.168 | +87 | +8'747 | 1.35 | 7 % |
| BTC/USD, mit | 520 | 46.7 % | -0.035 | -18 | -1'825 | 0.94 | 40 % |
| ETH/USD, ohne | 331 | 48.3 % | +0.188 | +62 | +6'219 | 1.40 | 11 % |
| ETH/USD, mit | 331 | 46.8 % | +0.033 | +11 | +1'092 | 1.06 | 22 % |
| SOL/USD, ohne | 276 | 51.4 % | +0.232 | +64 | +6'406 | 1.53 | 5 % |
| SOL/USD, mit | 276 | 50.4 % | +0.129 | +35 | +3'547 | 1.26 | 7 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 562 | 49.6 % | +0.204 | +115 | +11'451 | 1.43 | 6 % |
| LONG, mit | 562 | 48.8 % | +0.028 | +16 | +1'585 | 1.05 | 28 % |
| SHORT, ohne | 565 | 48.8 % | +0.176 | +99 | +9'921 | 1.38 | 9 % |
| SHORT, mit | 565 | 46.5 % | +0.022 | +12 | +1'228 | 1.04 | 25 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2022, ohne | 207 | 52.7 % | +0.253 | +52 | +5'240 | 1.59 | 10 % |
| 2022, mit | 207 | 51.7 % | +0.118 | +24 | +2'439 | 1.24 | 13 % |
| 2023, ohne | 244 | 49.2 % | +0.225 | +55 | +5'481 | 1.49 | 7 % |
| 2023, mit | 244 | 47.1 % | +0.024 | +6 | +575 | 1.04 | 21 % |
| 2024, ohne | 244 | 52.0 % | +0.254 | +62 | +6'206 | 1.55 | 5 % |
| 2024, mit | 244 | 50.8 % | +0.103 | +25 | +2'522 | 1.19 | 8 % |
| 2025, ohne | 222 | 49.5 % | +0.181 | +40 | +4'020 | 1.39 | 12 % |
| 2025, mit | 222 | 47.7 % | +0.018 | +4 | +389 | 1.03 | 21 % |
| 2026, ohne | 210 | 42.4 % | +0.020 | +4 | +424 | 1.04 | 16 % |
| 2026, mit | 210 | 40.5 % | -0.148 | -31 | -3'111 | 0.77 | 42 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 1127 | 49.2 % | +0.190 | +214 | +21'372 | 1.40 | 10 % |
| Zufall 1 | 1127 | 44.8 % | +0.052 | +58 | +5'818 | 1.11 | 11 % |
| Zufall 2 | 1127 | 42.9 % | +0.036 | +41 | +4'083 | 1.08 | 24 % |
| Zufall 3 | 1126 | 44.3 % | +0.004 | +4 | +404 | 1.01 | 56 % |
| Zufall 4 | 1127 | 44.3 % | +0.023 | +26 | +2'639 | 1.05 | 26 % |
| Zufall 5 | 1127 | 43.7 % | +0.000 | +0 | +19 | 1.00 | 26 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 1127 | 49.2 % | +0.190 | +214 | +21'372 | 1.40 | 10 % |
| Einstieg von Hand 15 Min nach Meldung | 1030 | 48.0 % | +0.104 | +107 | +10'870 | 1.22 | 13 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 1.91 | 0.26 |
| Sortino | 3.85 | 0.42 |
| Calmar | 2.49 | 0.11 |
| Ø Gewinn USD | +134 | +122 |
| Ø Verlust USD | -92 | -106 |
| Kosten USD | 0 | 18558 |
| Kosten in % der Brutto-Gewinne | 0 % | 25 % |
| Trades pro Tag | 0.63 | 0.63 |

Abstand zum Stop: in der Mitte 1.00 %, zum Ziel 1.49 %. Tage mit mindestens einem Trade: 27 %, höchstens 10 an einem Tag.

Ziel erreicht: 472, Stop erreicht: 512, Zeit abgelaufen: 143. Haltedauer: in der Hälfte der Fälle höchstens 2.5 Std., längste 12 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 7.6 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
