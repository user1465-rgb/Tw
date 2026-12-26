# Backtest der aktiven Strategie

Quelle: binance, Signale 09.01.2018 bis 25.12.2026, erstellt 2026-12-26 12:39 UTC.  
Regeln aus `bot/config.py`: BO1, BO2, BO4. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Nicht enthalten: News-Pause, Funding. Ein Rückgang über 100 % heisst: Das Konto wäre leer gewesen.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 13372 | 69.9 % | +0.051 | +682 | +67'662 | 1.17 | 49 % |
| 0.05 % | 13372 | 69.9 % | +0.028 | +374 | +37'990 | 1.09 | 64 % |
| 0.10 % | 13372 | 69.9 % | +0.005 | +65 | +8'317 | 1.02 | 201 % |
| 0.20 % | 13372 | 69.8 % | -0.041 | -552 | -51'028 | 0.88 | 637 % |
| 0.30 % | 13372 | 69.3 % | -0.087 | -1170 | -110'373 | 0.75 | 1122 % |
| 0.50 % | 13372 | 66.2 % | -0.180 | -2405 | -229'064 | 0.53 | 2298 % |
| 1.00 % | 13372 | 45.8 % | -0.411 | -5491 | -525'790 | 0.18 | 5258 % |

95-%-Bereich pro Trade: ohne Kosten +0.032 bis +0.070 R, mit 0.10 % Kosten -0.015 bis +0.024 R.

## Einzeln (Kosten 0.10 %)

| Strategie | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BO1 allein | 8215 | 70.3 % | -0.000 | -1 | +1'730 | 1.01 | 145 % |
| BO2 allein | 4033 | 70.1 % | +0.017 | +70 | +7'041 | 1.06 | 35 % |
| BO4 allein | 1903 | 68.8 % | +0.024 | +45 | +4'514 | 1.08 | 34 % |
| alle zusammen | 13372 | 69.9 % | +0.005 | +65 | +8'317 | 1.02 | 201 % |

## Je Coin (Kosten 0 % und 0.10 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 4832 | 70.1 % | +0.054 | +260 | +25'605 | 1.18 | 43 % |
| BTC/USD, mit | 4832 | 70.0 % | -0.006 | -29 | -1'363 | 0.99 | 128 % |
| ETH/USD, ohne | 4844 | 70.7 % | +0.064 | +308 | +30'628 | 1.22 | 24 % |
| ETH/USD, mit | 4844 | 70.7 % | +0.020 | +97 | +9'970 | 1.07 | 79 % |
| SOL/USD, ohne | 3696 | 68.5 % | +0.031 | +114 | +11'430 | 1.10 | 32 % |
| SOL/USD, mit | 3696 | 68.5 % | -0.001 | -3 | -290 | 1.00 | 54 % |

## Je Richtung (Kosten 0 % und 0.10 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 7203 | 69.7 % | +0.047 | +342 | +33'772 | 1.16 | 49 % |
| LONG, mit | 7203 | 69.7 % | -0.001 | -8 | +214 | 1.00 | 149 % |
| SHORT, ohne | 6169 | 70.1 % | +0.055 | +341 | +33'891 | 1.19 | 36 % |
| SHORT, mit | 6169 | 70.1 % | +0.012 | +73 | +8'103 | 1.04 | 74 % |

## Je Jahr (Kosten 0 % und 0.10 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 1044 | 72.4 % | +0.086 | +90 | +8'922 | 1.31 | 17 % |
| 2018, mit | 1044 | 72.4 % | +0.049 | +51 | +5'181 | 1.18 | 19 % |
| 2019, ohne | 964 | 75.1 % | +0.131 | +126 | +12'581 | 1.54 | 11 % |
| 2019, mit | 964 | 75.1 % | +0.083 | +80 | +8'019 | 1.33 | 13 % |
| 2020, ohne | 1427 | 75.2 % | +0.131 | +187 | +18'759 | 1.54 | 11 % |
| 2020, mit | 1427 | 75.2 % | +0.088 | +126 | +12'766 | 1.35 | 14 % |
| 2021, ohne | 1886 | 67.2 % | +0.011 | +22 | +2'161 | 1.04 | 49 % |
| 2021, mit | 1886 | 67.2 % | -0.016 | -30 | -3'012 | 0.95 | 72 % |
| 2022, ohne | 1522 | 67.5 % | +0.016 | +24 | +2'296 | 1.05 | 46 % |
| 2022, mit | 1522 | 67.5 % | -0.023 | -35 | -3'499 | 0.93 | 60 % |
| 2023, ohne | 1372 | 68.5 % | +0.035 | +48 | +4'528 | 1.11 | 20 % |
| 2023, mit | 1372 | 68.5 % | -0.025 | -34 | -3'014 | 0.93 | 41 % |
| 2024, ohne | 1679 | 68.4 % | +0.027 | +45 | +4'286 | 1.08 | 31 % |
| 2024, mit | 1679 | 68.4 % | -0.022 | -36 | -3'659 | 0.93 | 44 % |
| 2025, ohne | 1827 | 69.0 % | +0.038 | +69 | +6'686 | 1.12 | 39 % |
| 2025, mit | 1827 | 69.0 % | -0.016 | -30 | -2'663 | 0.95 | 60 % |
| 2026, ohne | 1651 | 69.4 % | +0.044 | +72 | +7'443 | 1.15 | 39 % |
| 2026, mit | 1651 | 69.4 % | -0.016 | -26 | -1'803 | 0.96 | 63 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Gleiche Coins, Richtungen und Abstände, aber zufälliger Zeitpunkt (höchstens 30 Tage daneben).

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 13372 | 69.9 % | +0.051 | +682 | +67'662 | 1.17 | 49 % |
| Zufall 1 | 13298 | 68.0 % | +0.023 | +306 | +30'240 | 1.07 | 40 % |
| Zufall 2 | 13309 | 68.3 % | +0.028 | +369 | +36'228 | 1.09 | 41 % |
| Zufall 3 | 13311 | 68.5 % | +0.032 | +432 | +42'917 | 1.11 | 41 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 13372 | 69.9 % | +0.051 | +682 | +67'662 | 1.17 | 49 % |
| nur verspätete Meldungen (15 bis 30 Min alt) | 561 | 80.6 % | +0.209 | +117 | +11'620 | 2.07 | 7 % |
| nur pünktliche Meldungen | 12811 | 69.4 % | +0.044 | +565 | +56'043 | 1.15 | 56 % |
| Einstieg von Hand 15 Min nach Meldung | 12335 | 67.8 % | +0.046 | +570 | +55'917 | 1.15 | 77 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.10 % |
|---|---|---|
| Sharpe | 1.58 | 0.20 |
| Sortino | 2.72 | 0.31 |
| Calmar | 1.53 | 0.05 |
| Ø Gewinn USD | +49 | +45 |
| Ø Verlust USD | -98 | -102 |
| Kosten USD | 0 | 59345 |
| Kosten in % der Brutto-Gewinne | 0 % | 13 % |
| Trades pro Tag | 4.1 | 4.1 |

Gleichzeitig offen: höchstens 9 Trades, zusammen 5.8 × Kontogrösse und 9.0 % Risiko.  
Bei 5 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
