# Backtest Signal-Bot

Erstellt: 2026-12-25 01:09 UTC  
15-Minuten-Kerzen. Krypto: Coinbase, 180 Tage. QQQ/SPY: Yahoo, 60 Tage (mehr gibt es gratis nicht in 15 Min).  
Ruhezeit 23–07 Uhr berücksichtigt, nur ein offener Trade pro Wert, Kosten abgezogen. R = Vielfaches des Risikos (1 R = 1 % Konto = 100 USD).

## Alle Werte zusammen

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 579 | 3.2 | 34 % | 165/375 | +157.1 R | +58.0 R | +0.10 R | -52.4 R |
| 15 Min B: + EMA 200 Trend | 427 | 2.4 | 35 % | 128/270 | +141.4 R | +68.4 R | +0.16 R | -33.2 R |
| 15 Min C: + EMA 200 + ADX>20 | 253 | 1.4 | 35 % | 70/159 | +73.7 R | +31.9 R | +0.13 R | -29.7 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 176 | 1.0 | 38 % | 58/107 | +75.6 R | +47.3 R | +0.27 R | -22.8 R |
| 15 Min E: wie C, SL 2 x ATR | 253 | 1.4 | 35 % | 70/159 | +73.7 R | +31.9 R | +0.13 R | -29.7 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 127 | 0.7 | 32 % | 32/84 | +22.7 R | +1.7 R | +0.01 R | -16.9 R |
| 60 Min A: nur Two Pole Oscillator | 161 | 0.9 | 40 % | 19/84 | +2.4 R | -10.9 R | -0.07 R | -21.5 R |
| 60 Min B: + EMA 200 Trend | 128 | 0.7 | 40 % | 18/68 | +6.5 R | -4.0 R | -0.03 R | -19.3 R |
| 60 Min C: + EMA 200 + ADX>20 | 70 | 0.4 | 37 % | 12/40 | +3.7 R | -1.8 R | -0.03 R | -20.1 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 55 | 0.3 | 36 % | 10/31 | +3.1 R | -1.2 R | -0.02 R | -13.7 R |
| 60 Min E: wie C, SL 2 x ATR | 70 | 0.4 | 37 % | 12/40 | +3.7 R | -1.8 R | -0.03 R | -20.1 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 39 | 0.2 | 38 % | 8/20 | +9.1 R | +5.9 R | +0.15 R | -9.2 R |

## Je Wert (15 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 87 | 0.5 | 29 % | 16/60 | -2.1 R | -21.5 R | -0.25 R | -22.0 R |
| ETH/USD | 78 | 0.4 | 37 % | 24/48 | +31.0 R | +20.2 R | +0.26 R | -10.2 R |
| SOL/USD | 88 | 0.5 | 40 % | 30/51 | +44.8 R | +33.3 R | +0.38 R | -7.6 R |

## Je Wert (15 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 87 | 0.5 | 29 % | 16/60 | -2.1 R | -21.5 R | -0.25 R | -22.0 R |
| ETH/USD | 78 | 0.4 | 37 % | 24/48 | +31.0 R | +20.2 R | +0.26 R | -10.2 R |
| SOL/USD | 88 | 0.5 | 40 % | 30/51 | +44.8 R | +33.3 R | +0.38 R | -7.6 R |

## Je Wert (60 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 26 | 0.1 | 31 % | 4/16 | -3.3 R | -5.7 R | -0.22 R | -12.1 R |
| ETH/USD | 26 | 0.1 | 42 % | 3/14 | +1.6 R | -0.4 R | -0.02 R | -7.6 R |
| SOL/USD | 18 | 0.1 | 39 % | 5/10 | +5.4 R | +4.3 R | +0.24 R | -4.2 R |

## Je Wert (60 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 26 | 0.1 | 31 % | 4/16 | -3.3 R | -5.7 R | -0.22 R | -12.1 R |
| ETH/USD | 26 | 0.1 | 42 % | 3/14 | +1.6 R | -0.4 R | -0.02 R | -7.6 R |
| SOL/USD | 18 | 0.1 | 39 % | 5/10 | +5.4 R | +4.3 R | +0.24 R | -4.2 R |

## Stabilität: erste vs. zweite Hälfte (Krypto)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator (1. Hälfte) | 292 | 3.2 | 35 % | 85/186 | +91.0 R | +35.1 R | +0.12 R | -52.4 R |
| 15 Min A: nur Two Pole Oscillator (2. Hälfte) | 287 | 3.2 | 33 % | 80/189 | +66.1 R | +22.8 R | +0.08 R | -18.3 R |
| 15 Min B: + EMA 200 Trend (1. Hälfte) | 212 | 2.3 | 37 % | 67/131 | +84.6 R | +43.0 R | +0.20 R | -33.2 R |
| 15 Min B: + EMA 200 Trend (2. Hälfte) | 215 | 2.4 | 33 % | 61/139 | +56.9 R | +25.3 R | +0.12 R | -21.6 R |
| 15 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 124 | 1.4 | 37 % | 35/76 | +42.3 R | +18.6 R | +0.15 R | -29.7 R |
| 15 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 129 | 1.4 | 33 % | 35/83 | +31.4 R | +13.4 R | +0.10 R | -17.2 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 87 | 1.0 | 39 % | 29/52 | +40.7 R | +24.7 R | +0.28 R | -22.8 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 89 | 1.0 | 36 % | 29/55 | +35.0 R | +22.6 R | +0.25 R | -10.3 R |
| 15 Min E: wie C, SL 2 x ATR (1. Hälfte) | 124 | 1.4 | 37 % | 35/76 | +42.3 R | +18.6 R | +0.15 R | -29.7 R |
| 15 Min E: wie C, SL 2 x ATR (2. Hälfte) | 129 | 1.4 | 33 % | 35/83 | +31.4 R | +13.4 R | +0.10 R | -17.2 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 62 | 0.7 | 32 % | 15/42 | +9.8 R | -2.7 R | -0.04 R | -16.9 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 65 | 0.7 | 32 % | 17/42 | +12.9 R | +4.4 R | +0.07 R | -16.7 R |
| 60 Min A: nur Two Pole Oscillator (1. Hälfte) | 77 | 0.8 | 47 % | 11/37 | +13.2 R | +6.0 R | +0.08 R | -20.6 R |
| 60 Min A: nur Two Pole Oscillator (2. Hälfte) | 84 | 0.9 | 35 % | 8/47 | -10.8 R | -16.8 R | -0.20 R | -21.5 R |
| 60 Min B: + EMA 200 Trend (1. Hälfte) | 56 | 0.6 | 48 % | 10/26 | +14.6 R | +9.4 R | +0.17 R | -17.9 R |
| 60 Min B: + EMA 200 Trend (2. Hälfte) | 72 | 0.8 | 33 % | 8/42 | -8.1 R | -13.4 R | -0.19 R | -19.3 R |
| 60 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 34 | 0.4 | 56 % | 9/14 | +19.1 R | +16.2 R | +0.48 R | -6.0 R |
| 60 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 36 | 0.4 | 19 % | 3/26 | -15.4 R | -18.0 R | -0.50 R | -19.1 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 25 | 0.3 | 52 % | 7/11 | +12.4 R | +10.4 R | +0.41 R | -8.6 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 30 | 0.3 | 23 % | 3/20 | -9.4 R | -11.6 R | -0.39 R | -12.7 R |
| 60 Min E: wie C, SL 2 x ATR (1. Hälfte) | 34 | 0.4 | 56 % | 9/14 | +19.1 R | +16.2 R | +0.48 R | -6.0 R |
| 60 Min E: wie C, SL 2 x ATR (2. Hälfte) | 36 | 0.4 | 19 % | 3/26 | -15.4 R | -18.0 R | -0.50 R | -19.1 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 21 | 0.2 | 57 % | 6/8 | +14.9 R | +13.1 R | +0.62 R | -3.4 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 18 | 0.2 | 17 % | 2/12 | -5.8 R | -7.3 R | -0.40 R | -9.2 R |

## Letzte 60 Tage (alle Werte, gleicher Zeitraum)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 199 | 3.3 | 31 % | 51/136 | +30.6 R | +5.7 R | +0.03 R | -18.3 R |
| 15 Min B: + EMA 200 Trend | 151 | 2.5 | 32 % | 39/101 | +28.3 R | +9.3 R | +0.06 R | -21.6 R |
| 15 Min C: + EMA 200 + ADX>20 | 89 | 1.5 | 31 % | 21/61 | +10.9 R | +0.6 R | +0.01 R | -17.2 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 61 | 1.0 | 34 % | 18/40 | +17.0 R | +10.3 R | +0.17 R | -10.3 R |
| 15 Min E: wie C, SL 2 x ATR | 89 | 1.5 | 31 % | 21/61 | +10.9 R | +0.6 R | +0.01 R | -17.2 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 45 | 0.8 | 36 % | 13/29 | +13.0 R | +8.0 R | +0.18 R | -16.7 R |
| 60 Min A: nur Two Pole Oscillator | 52 | 0.9 | 35 % | 4/29 | -11.7 R | -15.0 R | -0.29 R | -15.0 R |
| 60 Min B: + EMA 200 Trend | 44 | 0.7 | 32 % | 4/27 | -11.4 R | -14.4 R | -0.33 R | -15.0 R |
| 60 Min C: + EMA 200 + ADX>20 | 26 | 0.4 | 19 % | 2/19 | -12.4 R | -14.2 R | -0.55 R | -14.2 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 20 | 0.3 | 25 % | 2/13 | -6.4 R | -7.8 R | -0.39 R | -7.9 R |
| 60 Min E: wie C, SL 2 x ATR | 26 | 0.4 | 19 % | 2/19 | -12.4 R | -14.2 R | -0.55 R | -14.2 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 13 | 0.2 | 8 % | 1/10 | -7.8 R | -8.9 R | -0.68 R | -8.9 R |
