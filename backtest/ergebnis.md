# Backtest der aktiven Strategie

Quelle: binance, Signale 09.01.2018 bis 25.12.2026, erstellt 2026-12-26 20:23 UTC.  
Regeln aus `bot/config.py`: BO1, BO2, BO4. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Nicht enthalten: News-Pause. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 12931 | 69.4 % | +0.045 | +579 | +57'343 | 1.15 | 16 % |
| 0.05 % | 12931 | 69.4 % | +0.018 | +239 | +24'541 | 1.06 | 23 % |
| 0.10 % | 12931 | 69.4 % | -0.005 | -60 | -4'157 | 0.99 | 84 % |
| 0.15 % | 12931 | 69.4 % | -0.028 | -359 | -32'856 | 0.92 | Konto leer |
| 0.30 % | 12931 | 68.9 % | -0.097 | -1255 | -118'951 | 0.73 | Konto leer |
| 0.50 % | 12931 | 65.7 % | -0.189 | -2449 | -233'745 | 0.51 | Konto leer |
| 1.30 % | 12931 | 32.6 % | -0.559 | -7229 | -692'922 | 0.09 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.025 bis +0.064 R, mit 0.15 % Kosten -0.048 bis -0.009 R.

## Einzeln (Kosten 0.15 %)

| Strategie | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BO1 allein | 7887 | 69.6 % | -0.040 | -314 | -28'357 | 0.89 | Konto leer |
| BO2 allein | 3906 | 69.9 % | -0.008 | -33 | -3'209 | 0.97 | 59 % |
| BO4 allein | 1865 | 68.5 % | +0.003 | +5 | +479 | 1.01 | 31 % |
| alle zusammen | 12931 | 69.4 % | -0.028 | -359 | -32'856 | 0.92 | Konto leer |

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 4671 | 69.7 % | +0.049 | +231 | +22'664 | 1.17 | 16 % |
| BTC/USD, mit | 4671 | 69.6 % | -0.044 | -204 | -17'963 | 0.88 | Konto leer |
| ETH/USD, ohne | 4712 | 70.3 % | +0.057 | +269 | +26'749 | 1.19 | 15 % |
| ETH/USD, mit | 4712 | 70.2 % | -0.012 | -57 | -5'160 | 0.96 | 77 % |
| SOL/USD, ohne | 3548 | 68.0 % | +0.022 | +79 | +7'930 | 1.07 | 27 % |
| SOL/USD, mit | 3548 | 67.9 % | -0.028 | -98 | -9'733 | 0.92 | Konto leer |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 6938 | 69.2 % | +0.041 | +284 | +28'045 | 1.13 | 15 % |
| LONG, mit | 6938 | 69.1 % | -0.038 | -266 | -24'784 | 0.89 | Konto leer |
| SHORT, ohne | 5993 | 69.7 % | +0.049 | +295 | +29'298 | 1.17 | 11 % |
| SHORT, mit | 5993 | 69.7 % | -0.016 | -93 | -8'072 | 0.96 | 93 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 1014 | 71.9 % | +0.078 | +79 | +7'872 | 1.28 | 16 % |
| 2018, mit | 1014 | 71.9 % | +0.019 | +19 | +2'113 | 1.07 | 20 % |
| 2019, ohne | 945 | 75.7 % | +0.140 | +132 | +13'112 | 1.58 | 8 % |
| 2019, mit | 945 | 75.7 % | +0.064 | +61 | +6'053 | 1.25 | 12 % |
| 2020, ohne | 1381 | 74.6 % | +0.122 | +168 | +16'911 | 1.49 | 7 % |
| 2020, mit | 1381 | 74.6 % | +0.051 | +71 | +7'321 | 1.20 | 15 % |
| 2021, ohne | 1782 | 66.5 % | +0.001 | +1 | +111 | 1.00 | 48 % |
| 2021, mit | 1782 | 66.4 % | -0.048 | -85 | -8'498 | 0.86 | 90 % |
| 2022, ohne | 1482 | 66.9 % | +0.007 | +10 | +896 | 1.02 | 42 % |
| 2022, mit | 1482 | 66.9 % | -0.055 | -81 | -7'987 | 0.84 | 96 % |
| 2023, ohne | 1346 | 68.2 % | +0.031 | +41 | +3'823 | 1.09 | 17 % |
| 2023, mit | 1346 | 68.1 % | -0.060 | -81 | -7'346 | 0.83 | 75 % |
| 2024, ohne | 1641 | 68.4 % | +0.027 | +44 | +4'213 | 1.08 | 17 % |
| 2024, mit | 1641 | 68.4 % | -0.048 | -79 | -7'830 | 0.86 | 79 % |
| 2025, ohne | 1748 | 68.4 % | +0.028 | +49 | +4'708 | 1.09 | 21 % |
| 2025, mit | 1748 | 68.2 % | -0.054 | -95 | -8'878 | 0.85 | 91 % |
| 2026, ohne | 1592 | 68.8 % | +0.034 | +54 | +5'696 | 1.12 | 30 % |
| 2026, mit | 1592 | 68.6 % | -0.056 | -89 | -7'805 | 0.85 | 84 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Gleiche Coins, Richtungen und Abstände, aber zufälliger Zeitpunkt (höchstens 30 Tage daneben).

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 12931 | 69.4 % | +0.045 | +579 | +57'343 | 1.15 | 16 % |
| Zufall 1 | 12856 | 67.5 % | +0.017 | +222 | +21'478 | 1.05 | 22 % |
| Zufall 2 | 12871 | 68.1 % | +0.025 | +321 | +32'152 | 1.08 | 15 % |
| Zufall 3 | 12866 | 68.4 % | +0.030 | +392 | +38'876 | 1.10 | 20 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 12931 | 69.4 % | +0.045 | +579 | +57'343 | 1.15 | 16 % |
| Einstieg von Hand 15 Min nach Meldung | 12066 | 67.7 % | +0.048 | +575 | +56'477 | 1.15 | 17 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 1.39 | -0.84 |
| Sortino | 2.33 | -1.20 |
| Calmar | 1.16 | -0.07 |
| Ø Gewinn USD | +49 | +42 |
| Ø Verlust USD | -98 | -104 |
| Kosten USD | 0 | 90199 |
| Kosten in % der Brutto-Gewinne | 0 % | 20 % |
| Trades pro Tag | 4.0 | 4.0 |

Gleichzeitig offen: höchstens 9 Trades, zusammen 5.8 × Kontogrösse und 9.0 % Risiko.  
Bei 5 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
