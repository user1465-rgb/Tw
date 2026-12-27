# Backtest der aktiven Strategie

Quelle: coinbase, Signale 24.03.2022 bis 16.12.2026, erstellt 2026-12-27 17:15 UTC.  
Regeln aus `bot/config.py` (SWING): Ausbruch mit viel Volumen, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 260 | 46.5 % | +0.311 | +81 | +8'084 | 1.59 | 11 % |
| 0.05 % | 260 | 45.8 % | +0.285 | +74 | +7'412 | 1.53 | 11 % |
| 0.10 % | 260 | 45.8 % | +0.278 | +72 | +7'222 | 1.52 | 11 % |
| 0.15 % | 260 | 45.8 % | +0.270 | +70 | +7'032 | 1.50 | 12 % |
| 0.30 % | 260 | 45.8 % | +0.249 | +65 | +6'462 | 1.45 | 12 % |
| 0.50 % | 260 | 45.8 % | +0.219 | +57 | +5'702 | 1.38 | 13 % |
| 1.30 % | 260 | 45.4 % | +0.102 | +27 | +2'661 | 1.16 | 20 % |

95-%-Bereich pro Trade: ohne Kosten +0.084 bis +0.532 R, mit 0.15 % Kosten +0.044 bis +0.484 R.

## Einzeln (Kosten 0.15 %)

| Zeitebene | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 24-Std.-Kerzen allein | 75 | 48.0 % | +0.255 | +19 | +1'913 | 1.59 | 8 % |
| 12-Std.-Kerzen allein | 192 | 43.8 % | +0.224 | +43 | +4'293 | 1.40 | 10 % |
| 8-Std.-Kerzen allein | 275 | 43.3 % | +0.222 | +61 | +6'102 | 1.38 | 18 % |
| alle zusammen | 260 | 45.8 % | +0.270 | +70 | +7'032 | 1.50 | 12 % |

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 91 | 48.4 % | +0.349 | +32 | +3'172 | 1.69 | 5 % |
| BTC/USD, mit | 91 | 47.3 % | +0.307 | +28 | +2'790 | 1.58 | 6 % |
| ETH/USD, ohne | 87 | 41.4 % | +0.168 | +15 | +1'465 | 1.29 | 9 % |
| ETH/USD, mit | 87 | 40.2 % | +0.133 | +12 | +1'158 | 1.22 | 10 % |
| SOL/USD, ohne | 82 | 50.0 % | +0.420 | +34 | +3'446 | 1.86 | 5 % |
| SOL/USD, mit | 82 | 50.0 % | +0.376 | +31 | +3'084 | 1.75 | 5 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 134 | 49.3 % | +0.420 | +56 | +5'635 | 1.84 | 7 % |
| LONG, mit | 134 | 47.8 % | +0.362 | +48 | +4'849 | 1.69 | 7 % |
| SHORT, ohne | 126 | 43.7 % | +0.194 | +24 | +2'449 | 1.35 | 22 % |
| SHORT, mit | 126 | 43.7 % | +0.173 | +22 | +2'183 | 1.31 | 23 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2022, ohne | 33 | 57.6 % | +0.498 | +16 | +1'645 | 2.17 | 3 % |
| 2022, mit | 33 | 57.6 % | +0.443 | +15 | +1'460 | 2.01 | 3 % |
| 2023, ohne | 63 | 47.6 % | +0.347 | +22 | +2'185 | 1.67 | 8 % |
| 2023, mit | 63 | 44.4 % | +0.300 | +19 | +1'889 | 1.56 | 10 % |
| 2024, ohne | 60 | 36.7 % | +0.079 | +5 | +476 | 1.13 | 14 % |
| 2024, mit | 60 | 36.7 % | +0.032 | +2 | +193 | 1.05 | 15 % |
| 2025, ohne | 57 | 40.4 % | +0.138 | +8 | +786 | 1.24 | 10 % |
| 2025, mit | 57 | 40.4 % | +0.112 | +6 | +636 | 1.19 | 10 % |
| 2026, ohne | 47 | 57.4 % | +0.637 | +30 | +2'992 | 2.55 | 3 % |
| 2026, mit | 47 | 57.4 % | +0.607 | +29 | +2'854 | 2.44 | 3 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach der EMA 200. Mittel aus je so vielen Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 260 | 46.5 % | +0.311 | +81 | +8'084 | 1.59 | 11 % |
| Zufall 1 | 258 | 32.6 % | -0.073 | -19 | -1'893 | 0.89 | 39 % |
| Zufall 2 | 256 | 36.3 % | +0.052 | +13 | +1'344 | 1.09 | 29 % |
| Zufall 3 | 256 | 35.2 % | -0.005 | -1 | -126 | 0.99 | 29 % |
| Zufall 4 | 258 | 35.7 % | +0.006 | +2 | +158 | 1.01 | 34 % |
| Zufall 5 | 257 | 38.9 % | +0.116 | +30 | +2'982 | 1.19 | 23 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 260 | 46.5 % | +0.311 | +81 | +8'084 | 1.59 | 11 % |
| Einstieg von Hand 15 Min nach Meldung | 259 | 46.7 % | +0.304 | +79 | +7'874 | 1.58 | 11 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 1.36 | 1.20 |
| Sortino | 2.82 | 2.37 |
| Calmar | 1.07 | 0.89 |
| Ø Gewinn USD | +180 | +178 |
| Ø Verlust USD | -98 | -100 |
| Kosten USD | 0 | 1051 |
| Kosten in % der Brutto-Gewinne | 0 % | 5 % |
| Trades pro Tag | 0.15 | 0.15 |

Ziel erreicht: 105, Stop erreicht: 135, Zeit abgelaufen: 20. Haltedauer: in der Hälfte der Fälle höchstens 6 Tage, längste 45 Tage.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 0.9 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
