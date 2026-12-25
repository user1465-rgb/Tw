# Backtest Signal-Bot

Erstellt: 2026-12-25 13:18 UTC  
15-Minuten-Kerzen. Krypto: Coinbase, 180 Tage. QQQ/SPY: Yahoo, 60 Tage (mehr gibt es gratis nicht in 15 Min).  
Ruhezeit 23–07 Uhr berücksichtigt, nur ein offener Trade pro Wert, Kosten abgezogen. R = Vielfaches des Risikos (1 R = 1 % Konto = 100 USD).

## Alle Werte zusammen

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 579 | 3.2 | 34 % | 166/374 | +161.1 R | +61.8 R | +0.11 R | -52.4 R |
| 15 Min B: + EMA 200 Trend | 428 | 2.4 | 36 % | 129/270 | +144.4 R | +71.1 R | +0.17 R | -33.2 R |
| 15 Min C: + EMA 200 + ADX>20 | 255 | 1.4 | 35 % | 71/160 | +75.7 R | +33.6 R | +0.13 R | -29.7 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 178 | 1.0 | 38 % | 59/108 | +77.6 R | +49.1 R | +0.28 R | -22.8 R |
| 15 Min E: wie C, SL 2 x ATR | 255 | 1.4 | 35 % | 71/160 | +75.7 R | +33.6 R | +0.13 R | -29.7 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 128 | 0.7 | 33 % | 33/84 | +25.7 R | +4.5 R | +0.04 R | -16.9 R |
| 60 Min A: nur Two Pole Oscillator | 160 | 0.9 | 41 % | 19/83 | +3.4 R | -9.8 R | -0.06 R | -21.5 R |
| 60 Min B: + EMA 200 Trend | 127 | 0.7 | 40 % | 18/67 | +7.5 R | -2.9 R | -0.02 R | -19.3 R |
| 60 Min C: + EMA 200 + ADX>20 | 69 | 0.4 | 38 % | 12/39 | +4.7 R | -0.7 R | -0.01 R | -20.1 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 54 | 0.3 | 37 % | 10/30 | +4.1 R | -0.2 R | -0.00 R | -13.7 R |
| 60 Min E: wie C, SL 2 x ATR | 69 | 0.4 | 38 % | 12/39 | +4.7 R | -0.7 R | -0.01 R | -20.1 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 38 | 0.2 | 39 % | 8/19 | +10.1 R | +6.9 R | +0.18 R | -9.2 R |

## Je Wert (15 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 88 | 0.5 | 28 % | 16/61 | -3.1 R | -22.7 R | -0.26 R | -23.1 R |
| ETH/USD | 79 | 0.4 | 38 % | 25/48 | +34.0 R | +23.0 R | +0.29 R | -10.2 R |
| SOL/USD | 88 | 0.5 | 40 % | 30/51 | +44.8 R | +33.3 R | +0.38 R | -7.6 R |

## Je Wert (15 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 88 | 0.5 | 28 % | 16/61 | -3.1 R | -22.7 R | -0.26 R | -23.1 R |
| ETH/USD | 79 | 0.4 | 38 % | 25/48 | +34.0 R | +23.0 R | +0.29 R | -10.2 R |
| SOL/USD | 88 | 0.5 | 40 % | 30/51 | +44.8 R | +33.3 R | +0.38 R | -7.6 R |

## Je Wert (60 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 26 | 0.1 | 31 % | 4/16 | -3.3 R | -5.7 R | -0.22 R | -12.1 R |
| ETH/USD | 26 | 0.1 | 42 % | 3/14 | +1.6 R | -0.4 R | -0.02 R | -7.6 R |
| SOL/USD | 17 | 0.1 | 41 % | 5/9 | +6.4 R | +5.4 R | +0.32 R | -3.4 R |

## Je Wert (60 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 26 | 0.1 | 31 % | 4/16 | -3.3 R | -5.7 R | -0.22 R | -12.1 R |
| ETH/USD | 26 | 0.1 | 42 % | 3/14 | +1.6 R | -0.4 R | -0.02 R | -7.6 R |
| SOL/USD | 17 | 0.1 | 41 % | 5/9 | +6.4 R | +5.4 R | +0.32 R | -3.4 R |

## Stabilität: erste vs. zweite Hälfte (Krypto)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator (1. Hälfte) | 294 | 3.2 | 35 % | 86/185 | +94.8 R | +38.6 R | +0.13 R | -52.4 R |
| 15 Min A: nur Two Pole Oscillator (2. Hälfte) | 285 | 3.1 | 33 % | 80/189 | +66.3 R | +23.2 R | +0.08 R | -18.3 R |
| 15 Min B: + EMA 200 Trend (1. Hälfte) | 214 | 2.4 | 37 % | 68/131 | +87.2 R | +45.4 R | +0.21 R | -33.2 R |
| 15 Min B: + EMA 200 Trend (2. Hälfte) | 214 | 2.4 | 34 % | 61/139 | +57.2 R | +25.8 R | +0.12 R | -21.6 R |
| 15 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 126 | 1.4 | 37 % | 36/76 | +45.0 R | +20.9 R | +0.17 R | -29.7 R |
| 15 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 129 | 1.4 | 33 % | 35/84 | +30.8 R | +12.7 R | +0.10 R | -17.2 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 88 | 1.0 | 40 % | 30/52 | +43.7 R | +27.6 R | +0.31 R | -22.8 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 90 | 1.0 | 36 % | 29/56 | +34.0 R | +21.5 R | +0.24 R | -11.4 R |
| 15 Min E: wie C, SL 2 x ATR (1. Hälfte) | 126 | 1.4 | 37 % | 36/76 | +45.0 R | +20.9 R | +0.17 R | -29.7 R |
| 15 Min E: wie C, SL 2 x ATR (2. Hälfte) | 129 | 1.4 | 33 % | 35/84 | +30.8 R | +12.7 R | +0.10 R | -17.2 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 63 | 0.7 | 33 % | 16/42 | +12.8 R | +0.1 R | +0.00 R | -16.9 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 65 | 0.7 | 32 % | 17/42 | +12.9 R | +4.4 R | +0.07 R | -16.7 R |
| 60 Min A: nur Two Pole Oscillator (1. Hälfte) | 76 | 0.8 | 47 % | 11/36 | +14.2 R | +7.0 R | +0.09 R | -19.6 R |
| 60 Min A: nur Two Pole Oscillator (2. Hälfte) | 84 | 0.9 | 35 % | 8/47 | -10.8 R | -16.8 R | -0.20 R | -21.5 R |
| 60 Min B: + EMA 200 Trend (1. Hälfte) | 55 | 0.6 | 49 % | 10/25 | +15.6 R | +10.5 R | +0.19 R | -16.8 R |
| 60 Min B: + EMA 200 Trend (2. Hälfte) | 72 | 0.8 | 33 % | 8/42 | -8.1 R | -13.4 R | -0.19 R | -19.3 R |
| 60 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 33 | 0.4 | 58 % | 9/13 | +20.1 R | +17.3 R | +0.52 R | -5.6 R |
| 60 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 36 | 0.4 | 19 % | 3/26 | -15.4 R | -18.0 R | -0.50 R | -19.1 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 24 | 0.3 | 54 % | 7/10 | +13.4 R | +11.4 R | +0.48 R | -7.5 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 30 | 0.3 | 23 % | 3/20 | -9.4 R | -11.6 R | -0.39 R | -12.7 R |
| 60 Min E: wie C, SL 2 x ATR (1. Hälfte) | 33 | 0.4 | 58 % | 9/13 | +20.1 R | +17.3 R | +0.52 R | -5.6 R |
| 60 Min E: wie C, SL 2 x ATR (2. Hälfte) | 36 | 0.4 | 19 % | 3/26 | -15.4 R | -18.0 R | -0.50 R | -19.1 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 20 | 0.2 | 60 % | 6/7 | +15.9 R | +14.2 R | +0.71 R | -3.4 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 18 | 0.2 | 17 % | 2/12 | -5.8 R | -7.3 R | -0.40 R | -9.2 R |

## Letzte 60 Tage (alle Werte, gleicher Zeitraum)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 198 | 3.3 | 31 % | 51/136 | +29.4 R | +4.8 R | +0.02 R | -18.3 R |
| 15 Min B: + EMA 200 Trend | 150 | 2.5 | 32 % | 39/101 | +27.1 R | +8.4 R | +0.06 R | -21.4 R |
| 15 Min C: + EMA 200 + ADX>20 | 90 | 1.5 | 31 % | 21/62 | +9.9 R | -0.5 R | -0.01 R | -17.2 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 62 | 1.0 | 34 % | 18/41 | +16.0 R | +9.2 R | +0.15 R | -11.4 R |
| 15 Min E: wie C, SL 2 x ATR | 90 | 1.5 | 31 % | 21/62 | +9.9 R | -0.5 R | -0.01 R | -17.2 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 45 | 0.8 | 36 % | 13/29 | +13.0 R | +8.0 R | +0.18 R | -16.7 R |
| 60 Min A: nur Two Pole Oscillator | 52 | 0.9 | 35 % | 4/29 | -11.7 R | -15.0 R | -0.29 R | -15.0 R |
| 60 Min B: + EMA 200 Trend | 44 | 0.7 | 32 % | 4/27 | -11.4 R | -14.4 R | -0.33 R | -15.0 R |
| 60 Min C: + EMA 200 + ADX>20 | 26 | 0.4 | 19 % | 2/19 | -12.4 R | -14.2 R | -0.55 R | -14.2 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 20 | 0.3 | 25 % | 2/13 | -6.4 R | -7.8 R | -0.39 R | -7.9 R |
| 60 Min E: wie C, SL 2 x ATR | 26 | 0.4 | 19 % | 2/19 | -12.4 R | -14.2 R | -0.55 R | -14.2 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 13 | 0.2 | 8 % | 1/10 | -7.8 R | -8.9 R | -0.68 R | -8.9 R |
