# Backtest der aktiven Strategie

Quelle: coinbase, Signale 02.01.2025 bis 25.12.2026, erstellt 2026-12-26 12:48 UTC.  
Regeln aus `bot/config.py`: BO1, BO2, BO4. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Nicht enthalten: News-Pause, Funding. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 3448 | 69.0 % | +0.038 | +130 | +12'980 | 1.13 | 21 % |
| 0.05 % | 3448 | 69.0 % | +0.010 | +34 | +3'845 | 1.04 | 34 % |
| 0.10 % | 3448 | 68.9 % | -0.018 | -62 | -5'291 | 0.95 | 68 % |
| 0.20 % | 3448 | 68.7 % | -0.074 | -255 | -23'562 | 0.80 | Konto leer |
| 0.30 % | 3448 | 68.2 % | -0.130 | -447 | -41'834 | 0.65 | Konto leer |
| 0.50 % | 3448 | 63.1 % | -0.241 | -831 | -78'377 | 0.42 | Konto leer |
| 1.00 % | 3448 | 36.6 % | -0.520 | -1791 | -169'734 | 0.11 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten -0.011 bis +0.081 R, mit 0.10 % Kosten -0.067 bis +0.026 R.

## Einzeln (Kosten 0.10 %)

| Strategie | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BO1 allein | 2201 | 69.6 % | -0.022 | -48 | -3'793 | 0.94 | 53 % |
| BO2 allein | 1062 | 68.7 % | -0.010 | -10 | -1'035 | 0.97 | 24 % |
| BO4 allein | 452 | 66.8 % | -0.007 | -3 | -300 | 0.98 | 20 % |
| alle zusammen | 3448 | 68.9 % | -0.018 | -62 | -5'291 | 0.95 | 68 % |

## Je Coin (Kosten 0 % und 0.10 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 1221 | 67.0 % | +0.008 | +10 | +1'061 | 1.03 | 18 % |
| BTC/USD, mit | 1221 | 66.9 % | -0.067 | -82 | -7'294 | 0.82 | 75 % |
| ETH/USD, ohne | 1052 | 69.0 % | +0.038 | +39 | +3'866 | 1.12 | 14 % |
| ETH/USD, mit | 1052 | 69.0 % | -0.011 | -12 | -1'136 | 0.97 | 26 % |
| SOL/USD, ohne | 1175 | 71.1 % | +0.069 | +80 | +8'054 | 1.24 | 16 % |
| SOL/USD, mit | 1175 | 71.0 % | +0.027 | +31 | +3'139 | 1.09 | 21 % |

## Je Richtung (Kosten 0 % und 0.10 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 1631 | 67.1 % | +0.009 | +15 | +1'355 | 1.03 | 33 % |
| LONG, mit | 1631 | 67.1 % | -0.053 | -87 | -8'110 | 0.85 | 83 % |
| SHORT, ohne | 1817 | 70.7 % | +0.063 | +115 | +11'625 | 1.22 | 19 % |
| SHORT, mit | 1817 | 70.6 % | +0.013 | +24 | +2'819 | 1.05 | 26 % |

## Je Jahr (Kosten 0 % und 0.10 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2025, ohne | 1771 | 69.3 % | +0.041 | +73 | +7'184 | 1.14 | 18 % |
| 2025, mit | 1771 | 69.2 % | -0.012 | -21 | -1'809 | 0.97 | 39 % |
| 2026, ohne | 1677 | 68.7 % | +0.034 | +56 | +5'796 | 1.11 | 27 % |
| 2026, mit | 1677 | 68.6 % | -0.025 | -42 | -3'481 | 0.94 | 54 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Gleiche Coins, Richtungen und Abstände, aber zufälliger Zeitpunkt (höchstens 30 Tage daneben).

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 3448 | 69.0 % | +0.038 | +130 | +12'980 | 1.13 | 21 % |
| Zufall 1 | 3381 | 68.3 % | +0.029 | +99 | +9'801 | 1.10 | 15 % |
| Zufall 2 | 3392 | 68.8 % | +0.035 | +120 | +11'695 | 1.11 | 12 % |
| Zufall 3 | 3381 | 69.3 % | +0.043 | +145 | +14'419 | 1.14 | 13 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 3448 | 69.0 % | +0.038 | +130 | +12'980 | 1.13 | 21 % |
| nur verspätete Meldungen (15 bis 30 Min alt) | 165 | 82.4 % | +0.236 | +39 | +3'836 | 2.34 | 3 % |
| nur pünktliche Meldungen | 3283 | 68.3 % | +0.028 | +91 | +9'145 | 1.09 | 22 % |
| Einstieg von Hand 15 Min nach Meldung | 3232 | 67.4 % | +0.036 | +118 | +11'727 | 1.12 | 23 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.10 % |
|---|---|---|
| Sharpe | 1.13 | -0.48 |
| Sortino | 1.95 | -0.74 |
| Calmar | 1.50 | -0.29 |
| Ø Gewinn USD | +49 | +44 |
| Ø Verlust USD | -97 | -102 |
| Kosten USD | 0 | 18271 |
| Kosten in % der Brutto-Gewinne | 0 % | 16 % |
| Trades pro Tag | 4.8 | 4.8 |

Gleichzeitig offen: höchstens 9 Trades, zusammen 5.6 × Kontogrösse und 9.0 % Risiko.  
Bei 9 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
