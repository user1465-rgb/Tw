# Backtest Signal-Bot

Erstellt: 2026-12-20 16:51 UTC  
15-Minuten-Kerzen. Krypto: Coinbase, 180 Tage. QQQ/SPY: Yahoo, 60 Tage (mehr gibt es gratis nicht in 15 Min).  
Ruhezeit 23–07 Uhr berücksichtigt, nur ein offener Trade pro Wert, Kosten abgezogen. R = Vielfaches des Risikos (1 R = 1 % Konto = 100 USD).

## Alle Werte zusammen

| Variante | Trades | pro Tag | Treffer | TP/SL | Summe | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|
| A: nur Two Pole Oscillator | 1450 | 8.0 | 36 % | 392/844 | -305.4 R | -0.21 R | -324.8 R |
| B: + EMA 200 Trend | 685 | 3.8 | 38 % | 209/389 | -100.2 R | -0.15 R | -129.7 R |
| C: + EMA 200 + ADX>20 | 380 | 2.1 | 35 % | 104/221 | -76.5 R | -0.20 R | -95.3 R |
| D: + EMA 200 + ADX>20 + VWAP | 274 | 1.5 | 34 % | 74/162 | -59.6 R | -0.22 R | -66.9 R |
| E: wie C, SL 2 x ATR | 375 | 2.1 | 38 % | 98/188 | -24.3 R | -0.06 R | -45.9 R |
| F: wie C, Ziel 1:1.5 | 380 | 2.1 | 41 % | 137/201 | -69.9 R | -0.18 R | -81.6 R |

## Je Wert (Variante C)

| Wert | Trades | pro Tag | Treffer | TP/SL | Summe | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD | 120 | 0.7 | 30 % | 30/78 | -48.8 R | -0.41 R | -52.8 R |
| ETH/USD | 116 | 0.6 | 30 % | 32/72 | -29.4 R | -0.25 R | -43.7 R |
| SOL/USD | 116 | 0.6 | 39 % | 35/68 | -10.8 R | -0.09 R | -18.3 R |
| QQQ (Nasdaq 100) | 17 | 0.2 | 65 % | 3/2 | +6.7 R | +0.39 R | -2.3 R |
| SPY (S&P 500) | 11 | 0.1 | 55 % | 4/1 | +5.8 R | +0.53 R | -1.1 R |

## Stabilität: erste vs. zweite Hälfte (Krypto)

| Variante | Trades | pro Tag | Treffer | TP/SL | Summe | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|
| A: nur Two Pole Oscillator (1. Hälfte) | 690 | 7.6 | 37 % | 202/408 | -152.2 R | -0.22 R | -166.4 R |
| A: nur Two Pole Oscillator (2. Hälfte) | 671 | 7.4 | 34 % | 180/412 | -155.8 R | -0.23 R | -172.8 R |
| B: + EMA 200 Trend (1. Hälfte) | 331 | 3.7 | 38 % | 108/191 | -51.8 R | -0.16 R | -82.1 R |
| B: + EMA 200 Trend (2. Hälfte) | 311 | 3.4 | 33 % | 91/191 | -65.3 R | -0.21 R | -76.7 R |
| C: + EMA 200 + ADX>20 (1. Hälfte) | 176 | 1.9 | 36 % | 53/109 | -39.7 R | -0.23 R | -62.6 R |
| C: + EMA 200 + ADX>20 (2. Hälfte) | 176 | 1.9 | 30 % | 44/109 | -49.3 R | -0.28 R | -55.6 R |
| D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 128 | 1.4 | 34 % | 37/83 | -35.6 R | -0.28 R | -50.4 R |
| D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 125 | 1.4 | 30 % | 31/78 | -35.4 R | -0.28 R | -39.1 R |
| E: wie C, SL 2 x ATR (1. Hälfte) | 173 | 1.9 | 40 % | 54/90 | -3.9 R | -0.02 R | -41.5 R |
| E: wie C, SL 2 x ATR (2. Hälfte) | 174 | 1.9 | 32 % | 41/98 | -31.9 R | -0.18 R | -39.5 R |
| F: wie C, Ziel 1:1.5 (1. Hälfte) | 176 | 1.9 | 41 % | 68/101 | -40.5 R | -0.23 R | -54.9 R |
| F: wie C, Ziel 1:1.5 (2. Hälfte) | 176 | 1.9 | 38 % | 61/97 | -38.7 R | -0.22 R | -43.0 R |

## Letzte 60 Tage (alle Werte, gleicher Zeitraum)

| Variante | Trades | pro Tag | Treffer | TP/SL | Summe | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|
| A: nur Two Pole Oscillator | 511 | 8.5 | 36 % | 131/294 | -90.1 R | -0.18 R | -108.9 R |
| B: + EMA 200 Trend | 248 | 4.1 | 37 % | 73/136 | -25.9 R | -0.10 R | -39.3 R |
| C: + EMA 200 + ADX>20 | 143 | 2.4 | 34 % | 36/76 | -22.4 R | -0.16 R | -32.9 R |
| D: + EMA 200 + ADX>20 + VWAP | 102 | 1.7 | 34 % | 25/54 | -16.1 R | -0.16 R | -25.1 R |
| E: wie C, SL 2 x ATR | 141 | 2.4 | 36 % | 30/66 | -12.0 R | -0.09 R | -29.5 R |
| F: wie C, Ziel 1:1.5 | 143 | 2.4 | 41 % | 47/67 | -17.4 R | -0.12 R | -27.4 R |
