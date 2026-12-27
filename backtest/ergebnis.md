# Backtest der aktiven Strategie

Quelle: binance, Signale 01.02.2018 bis 24.12.2026, erstellt 2026-12-27 22:02 UTC.  
Regeln aus `bot/config.py` (TAG): starker Schub in Trendrichtung, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Risiko 1 % pro Trade.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 1238 | 51.7 % | +0.420 | +520 | +52'041 | 1.94 | 3 % |
| 0.05 % | 1238 | 51.0 % | +0.364 | +450 | +45'046 | 1.76 | 4 % |
| 0.10 % | 1238 | 50.6 % | +0.310 | +384 | +38'365 | 1.61 | 4 % |
| 0.15 % | 1238 | 49.9 % | +0.256 | +317 | +31'685 | 1.48 | 6 % |
| 0.30 % | 1238 | 48.7 % | +0.094 | +116 | +11'643 | 1.15 | 20 % |
| 0.50 % | 1238 | 46.4 % | -0.122 | -151 | -15'078 | 0.83 | Konto leer |
| 1.30 % | 1238 | 35.6 % | -0.985 | -1220 | -121'966 | 0.22 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.331 bis +0.510 R, mit 0.15 % Kosten +0.165 bis +0.346 R.

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 503 | 51.7 % | +0.397 | +200 | +19'988 | 1.87 | 4 % |
| BTC/USD, mit | 503 | 48.3 % | +0.194 | +98 | +9'764 | 1.35 | 7 % |
| ETH/USD, ohne | 485 | 52.8 % | +0.492 | +239 | +23'865 | 2.14 | 3 % |
| ETH/USD, mit | 485 | 52.6 % | +0.336 | +163 | +16'296 | 1.66 | 6 % |
| SOL/USD, ohne | 250 | 49.6 % | +0.328 | +82 | +8'188 | 1.69 | 5 % |
| SOL/USD, mit | 250 | 48.0 % | +0.225 | +56 | +5'625 | 1.43 | 6 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 618 | 53.4 % | +0.454 | +281 | +28'073 | 2.04 | 6 % |
| LONG, mit | 618 | 51.5 % | +0.280 | +173 | +17'335 | 1.54 | 11 % |
| SHORT, ohne | 620 | 50.0 % | +0.387 | +240 | +23'968 | 1.84 | 5 % |
| SHORT, mit | 620 | 48.4 % | +0.231 | +143 | +14'350 | 1.43 | 11 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 108 | 60.2 % | +0.654 | +71 | +7'065 | 2.81 | 2 % |
| 2018, mit | 108 | 60.2 % | +0.498 | +54 | +5'380 | 2.17 | 3 % |
| 2019, ohne | 127 | 48.0 % | +0.310 | +39 | +3'936 | 1.63 | 6 % |
| 2019, mit | 127 | 44.9 % | +0.143 | +18 | +1'822 | 1.25 | 9 % |
| 2020, ohne | 114 | 60.5 % | +0.637 | +73 | +7'259 | 2.68 | 3 % |
| 2020, mit | 114 | 57.0 % | +0.477 | +54 | +5'437 | 2.08 | 5 % |
| 2021, ohne | 62 | 58.1 % | +0.483 | +30 | +2'996 | 2.34 | 3 % |
| 2021, mit | 62 | 58.1 % | +0.379 | +23 | +2'347 | 1.94 | 3 % |
| 2022, ohne | 165 | 51.5 % | +0.392 | +65 | +6'461 | 1.87 | 7 % |
| 2022, mit | 165 | 49.7 % | +0.253 | +42 | +4'181 | 1.49 | 10 % |
| 2023, ohne | 203 | 46.3 % | +0.318 | +65 | +6'452 | 1.64 | 9 % |
| 2023, mit | 203 | 44.8 % | +0.105 | +21 | +2'125 | 1.17 | 15 % |
| 2024, ohne | 145 | 56.6 % | +0.578 | +84 | +8'385 | 2.40 | 6 % |
| 2024, mit | 145 | 55.2 % | +0.430 | +62 | +6'229 | 1.90 | 7 % |
| 2025, ohne | 172 | 51.2 % | +0.413 | +71 | +7'104 | 1.93 | 6 % |
| 2025, mit | 172 | 49.4 % | +0.245 | +42 | +4'206 | 1.46 | 8 % |
| 2026, ohne | 142 | 42.3 % | +0.168 | +24 | +2'384 | 1.31 | 10 % |
| 2026, mit | 142 | 40.1 % | -0.003 | -0 | -43 | 1.00 | 16 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach dem Trend auf 1 und 4 Std. Je so viele Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 1238 | 51.7 % | +0.420 | +520 | +52'041 | 1.94 | 3 % |
| Zufall 1 | 1238 | 43.9 % | +0.065 | +81 | +8'117 | 1.14 | 21 % |
| Zufall 2 | 1238 | 42.3 % | +0.040 | +49 | +4'933 | 1.08 | 26 % |
| Zufall 3 | 1238 | 43.1 % | +0.035 | +44 | +4'389 | 1.07 | 27 % |
| Zufall 4 | 1238 | 43.5 % | +0.075 | +93 | +9'290 | 1.16 | 15 % |
| Zufall 5 | 1238 | 42.2 % | +0.028 | +34 | +3'421 | 1.06 | 24 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 1238 | 51.7 % | +0.420 | +520 | +52'041 | 1.94 | 3 % |
| Einstieg von Hand 15 Min nach Meldung | 1066 | 52.3 % | +0.368 | +392 | +39'164 | 1.86 | 6 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.64 | 1.70 |
| Sortino | 6.72 | 3.40 |
| Calmar | 4.88 | 1.45 |
| Ø Gewinn USD | +168 | +158 |
| Ø Verlust USD | -93 | -106 |
| Kosten USD | 0 | 20356 |
| Kosten in % der Brutto-Gewinne | 0 % | 19 % |
| Trades pro Tag | 0.38 | 0.38 |

Abstand zum Stop: in der Mitte 1.04 %, zum Ziel 2.08 %. Tage mit mindestens einem Trade: 18 %, höchstens 11 an einem Tag.

Ziel erreicht: 493, Stop erreicht: 537, Zeit abgelaufen: 208. Haltedauer: in der Hälfte der Fälle höchstens 2.7 Std., längste 17 Std.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 6.9 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf 5 × Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
