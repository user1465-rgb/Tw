# Backtest der aktiven Strategie

Quelle: binance, Signale 18.03.2018 bis 03.12.2026, erstellt 2026-12-27 14:23 UTC.  
Regeln aus `bot/config.py` (SWING): Ausbruch mit viel Volumen, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 397 | 50.9 % | +0.479 | +190 | +19'019 | 1.99 | 5 % |
| 0.05 % | 397 | 50.6 % | +0.441 | +175 | +17'518 | 1.89 | 6 % |
| 0.10 % | 397 | 50.6 % | +0.434 | +172 | +17'249 | 1.87 | 6 % |
| 0.15 % | 397 | 50.4 % | +0.428 | +170 | +16'981 | 1.85 | 6 % |
| 0.30 % | 397 | 50.4 % | +0.407 | +162 | +16'175 | 1.80 | 6 % |
| 0.50 % | 397 | 50.4 % | +0.380 | +151 | +15'102 | 1.72 | 7 % |
| 1.30 % | 397 | 50.4 % | +0.272 | +108 | +10'807 | 1.47 | 10 % |

95-%-Bereich pro Trade: ohne Kosten +0.292 bis +0.650 R, mit 0.15 % Kosten +0.245 bis +0.598 R.

## Einzeln (Kosten 0.15 %)

| Zeitebene | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 24-Std.-Kerzen allein | 125 | 52.8 % | +0.406 | +51 | +5'076 | 1.93 | 6 % |
| 12-Std.-Kerzen allein | 264 | 46.6 % | +0.274 | +72 | +7'240 | 1.50 | 9 % |
| 8-Std.-Kerzen allein | 404 | 48.0 % | +0.361 | +146 | +14'601 | 1.67 | 8 % |
| alle zusammen | 397 | 50.4 % | +0.428 | +170 | +16'981 | 1.85 | 6 % |

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 146 | 52.7 % | +0.516 | +75 | +7'537 | 2.10 | 4 % |
| BTC/USD, mit | 146 | 52.1 % | +0.459 | +67 | +6'708 | 1.93 | 5 % |
| ETH/USD, ohne | 152 | 48.7 % | +0.424 | +64 | +6'445 | 1.84 | 3 % |
| ETH/USD, mit | 152 | 48.0 % | +0.374 | +57 | +5'690 | 1.72 | 4 % |
| SOL/USD, ohne | 99 | 51.5 % | +0.509 | +50 | +5'038 | 2.10 | 6 % |
| SOL/USD, mit | 99 | 51.5 % | +0.463 | +46 | +4'583 | 1.96 | 6 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 215 | 57.7 % | +0.710 | +153 | +15'271 | 2.69 | 5 % |
| LONG, mit | 215 | 57.2 % | +0.635 | +137 | +13'662 | 2.42 | 5 % |
| SHORT, ohne | 182 | 42.9 % | +0.206 | +37 | +3'749 | 1.37 | 17 % |
| SHORT, mit | 182 | 42.3 % | +0.182 | +33 | +3'319 | 1.32 | 17 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 20 | 45.0 % | +0.314 | +6 | +628 | 1.57 | 5 % |
| 2018, mit | 20 | 45.0 % | +0.246 | +5 | +492 | 1.42 | 5 % |
| 2019, ohne | 40 | 47.5 % | +0.413 | +17 | +1'651 | 1.79 | 6 % |
| 2019, mit | 40 | 47.5 % | +0.366 | +15 | +1'464 | 1.67 | 6 % |
| 2020, ohne | 42 | 64.3 % | +0.887 | +37 | +3'726 | 3.48 | 5 % |
| 2020, mit | 42 | 64.3 % | +0.782 | +33 | +3'286 | 2.99 | 5 % |
| 2021, ohne | 46 | 52.2 % | +0.540 | +25 | +2'484 | 2.19 | 5 % |
| 2021, mit | 46 | 52.2 % | +0.480 | +22 | +2'208 | 2.01 | 5 % |
| 2022, ohne | 32 | 56.2 % | +0.484 | +15 | +1'549 | 2.20 | 5 % |
| 2022, mit | 32 | 53.1 % | +0.438 | +14 | +1'402 | 2.06 | 5 % |
| 2023, ohne | 55 | 56.4 % | +0.672 | +37 | +3'698 | 2.59 | 8 % |
| 2023, mit | 55 | 54.5 % | +0.624 | +34 | +3'434 | 2.42 | 8 % |
| 2024, ohne | 57 | 38.6 % | +0.158 | +9 | +900 | 1.26 | 10 % |
| 2024, mit | 57 | 38.6 % | +0.111 | +6 | +633 | 1.18 | 10 % |
| 2025, ohne | 55 | 43.6 % | +0.224 | +12 | +1'234 | 1.40 | 7 % |
| 2025, mit | 55 | 43.6 % | +0.194 | +11 | +1'065 | 1.33 | 7 % |
| 2026, ohne | 50 | 56.0 % | +0.630 | +32 | +3'150 | 2.48 | 5 % |
| 2026, mit | 50 | 56.0 % | +0.599 | +30 | +2'997 | 2.37 | 5 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach der EMA 200. Mittel aus je so vielen Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 397 | 50.9 % | +0.479 | +190 | +19'019 | 1.99 | 5 % |
| Zufall 1 | 396 | 40.9 % | +0.177 | +70 | +7'023 | 1.31 | 22 % |
| Zufall 2 | 394 | 37.8 % | +0.094 | +37 | +3'723 | 1.15 | 32 % |
| Zufall 3 | 394 | 40.1 % | +0.154 | +61 | +6'055 | 1.26 | 17 % |
| Zufall 4 | 393 | 39.7 % | +0.151 | +59 | +5'920 | 1.26 | 24 % |
| Zufall 5 | 394 | 34.3 % | +0.002 | +1 | +89 | 1.00 | 38 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 397 | 50.9 % | +0.479 | +190 | +19'019 | 1.99 | 5 % |
| Einstieg von Hand 15 Min nach Meldung | 396 | 51.0 % | +0.460 | +182 | +18'224 | 1.96 | 5 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 1.90 | 1.72 |
| Sortino | 4.32 | 3.69 |
| Calmar | 1.98 | 1.66 |
| Ø Gewinn USD | +189 | +185 |
| Ø Verlust USD | -98 | -101 |
| Kosten USD | 0 | 2038 |
| Kosten in % der Brutto-Gewinne | 0 % | 5 % |
| Trades pro Tag | 0.12 | 0.12 |

Ziel erreicht: 185, Stop erreicht: 188, Zeit abgelaufen: 24. Haltedauer: in der Hälfte der Fälle höchstens 6 Tage, längste 45 Tage.  
Gleichzeitig offen: höchstens 3 Trades, zusammen 0.8 × Kontogrösse und 3.0 % Risiko.  
Bei 0 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 100 USD.
