# Backtest der aktiven Strategie

Quelle: coinbase, Signale 03.01.2025 bis 25.12.2026, erstellt 2026-12-26 20:30 UTC.  
Regeln aus `bot/config.py`: BO1, BO2, BO4. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Nicht enthalten: News-Pause. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 3307 | 68.4 % | +0.029 | +95 | +9'535 | 1.09 | 22 % |
| 0.05 % | 3307 | 68.3 % | +0.000 | +0 | +506 | 1.00 | 42 % |
| 0.10 % | 3307 | 68.3 % | -0.028 | -92 | -8'239 | 0.92 | 87 % |
| 0.15 % | 3307 | 68.3 % | -0.056 | -184 | -16'984 | 0.85 | Konto leer |
| 0.30 % | 3307 | 67.5 % | -0.139 | -460 | -43'219 | 0.63 | Konto leer |
| 0.50 % | 3307 | 62.5 % | -0.250 | -828 | -78'198 | 0.40 | Konto leer |
| 1.30 % | 3307 | 22.4 % | -0.696 | -2301 | -218'116 | 0.04 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten -0.019 bis +0.072 R, mit 0.15 % Kosten -0.105 bis -0.011 R.

## Einzeln (Kosten 0.15 %)

| Strategie | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BO1 allein | 2088 | 68.8 % | -0.068 | -143 | -12'842 | 0.81 | Konto leer |
| BO2 allein | 1035 | 68.6 % | -0.035 | -36 | -3'626 | 0.89 | 43 % |
| BO4 allein | 443 | 66.4 % | -0.025 | -11 | -1'123 | 0.92 | 24 % |
| alle zusammen | 3307 | 68.3 % | -0.056 | -184 | -16'984 | 0.85 | Konto leer |

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 1167 | 66.7 % | +0.003 | +4 | +454 | 1.01 | 21 % |
| BTC/USD, mit | 1167 | 66.5 % | -0.109 | -128 | -11'484 | 0.72 | Konto leer |
| ETH/USD, ohne | 1023 | 68.4 % | +0.029 | +29 | +2'878 | 1.09 | 15 % |
| ETH/USD, mit | 1023 | 68.4 % | -0.045 | -46 | -4'496 | 0.87 | 51 % |
| SOL/USD, ohne | 1117 | 70.2 % | +0.056 | +62 | +6'204 | 1.19 | 17 % |
| SOL/USD, mit | 1117 | 70.1 % | -0.009 | -10 | -1'004 | 0.97 | 38 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 1554 | 66.5 % | -0.001 | -1 | -264 | 0.99 | 36 % |
| LONG, mit | 1554 | 66.4 % | -0.097 | -151 | -14'159 | 0.74 | Konto leer |
| SHORT, ohne | 1753 | 70.1 % | +0.055 | +97 | +9'799 | 1.19 | 20 % |
| SHORT, mit | 1753 | 70.0 % | -0.019 | -33 | -2'825 | 0.95 | 52 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2025, ohne | 1691 | 68.8 % | +0.035 | +59 | +5'756 | 1.11 | 19 % |
| 2025, mit | 1691 | 68.7 % | -0.046 | -77 | -7'233 | 0.87 | 78 % |
| 2026, ohne | 1616 | 67.9 % | +0.023 | +36 | +3'780 | 1.08 | 32 % |
| 2026, mit | 1616 | 67.9 % | -0.066 | -107 | -9'751 | 0.82 | 98 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Gleiche Coins, Richtungen und Abstände, aber zufälliger Zeitpunkt (höchstens 30 Tage daneben).

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 3307 | 68.4 % | +0.029 | +95 | +9'535 | 1.09 | 22 % |
| Zufall 1 | 3247 | 69.8 % | +0.048 | +156 | +14'883 | 1.16 | 9 % |
| Zufall 2 | 3257 | 67.4 % | +0.013 | +44 | +4'589 | 1.04 | 28 % |
| Zufall 3 | 3252 | 67.9 % | +0.022 | +71 | +7'026 | 1.07 | 29 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 3307 | 68.4 % | +0.029 | +95 | +9'535 | 1.09 | 22 % |
| Einstieg von Hand 15 Min nach Meldung | 3140 | 67.2 % | +0.038 | +118 | +11'775 | 1.12 | 22 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 0.86 | -1.62 |
| Sortino | 1.44 | -2.29 |
| Calmar | 1.09 | -0.44 |
| Ø Gewinn USD | +49 | +41 |
| Ø Verlust USD | -97 | -105 |
| Kosten USD | 0 | 26520 |
| Kosten in % der Brutto-Gewinne | 0 % | 24 % |
| Trades pro Tag | 4.6 | 4.6 |

Gleichzeitig offen: höchstens 9 Trades, zusammen 5.6 × Kontogrösse und 9.0 % Risiko.  
Bei 8 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
