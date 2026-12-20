# Backtest Signal-Bot

Erstellt: 2026-12-20 16:53 UTC  
15-Minuten-Kerzen. Krypto: Coinbase, 180 Tage. QQQ/SPY: Yahoo, 60 Tage (mehr gibt es gratis nicht in 15 Min).  
Ruhezeit 23–07 Uhr berücksichtigt, nur ein offener Trade pro Wert, Kosten abgezogen. R = Vielfaches des Risikos (1 R = 1 % Konto = 100 USD).

## Alle Werte zusammen

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 1450 | 8.0 | 36 % | 392/844 | +15.1 R | -305.4 R | -0.21 R | -324.8 R |
| 15 Min B: + EMA 200 Trend | 685 | 3.8 | 38 % | 209/389 | +55.0 R | -100.2 R | -0.15 R | -129.7 R |
| 15 Min C: + EMA 200 + ADX>20 | 380 | 2.1 | 35 % | 104/221 | +3.6 R | -76.5 R | -0.20 R | -95.3 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 274 | 1.5 | 34 % | 74/162 | -3.3 R | -59.6 R | -0.22 R | -66.9 R |
| 15 Min E: wie C, SL 2 x ATR | 375 | 2.1 | 38 % | 98/188 | +34.6 R | -24.3 R | -0.06 R | -45.9 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 194 | 1.1 | 36 % | 40/99 | -4.8 R | -34.8 R | -0.18 R | -38.8 R |
| 60 Min A: nur Two Pole Oscillator | 370 | 2.0 | 38 % | 40/150 | -28.2 R | -66.6 R | -0.18 R | -77.3 R |
| 60 Min B: + EMA 200 Trend | 170 | 0.9 | 41 % | 28/69 | -1.8 R | -20.0 R | -0.12 R | -32.3 R |
| 60 Min C: + EMA 200 + ADX>20 | 98 | 0.5 | 45 % | 15/38 | +0.0 R | -9.8 R | -0.10 R | -18.9 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 79 | 0.4 | 44 % | 11/31 | -1.8 R | -9.9 R | -0.13 R | -18.3 R |
| 60 Min E: wie C, SL 2 x ATR | 97 | 0.5 | 45 % | 6/31 | -5.3 R | -12.6 R | -0.13 R | -19.5 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 51 | 0.3 | 47 % | 3/15 | -2.7 R | -6.7 R | -0.13 R | -7.2 R |

## Je Wert (15 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 120 | 0.7 | 30 % | 30/78 | -13.5 R | -48.8 R | -0.41 R | -52.8 R |
| ETH/USD | 116 | 0.6 | 30 % | 32/72 | -7.0 R | -29.4 R | -0.25 R | -43.7 R |
| SOL/USD | 116 | 0.6 | 39 % | 35/68 | +9.9 R | -10.8 R | -0.09 R | -18.3 R |
| QQQ (Nasdaq 100) | 17 | 0.2 | 65 % | 3/2 | +7.5 R | +6.7 R | +0.39 R | -2.3 R |
| SPY (S&P 500) | 11 | 0.1 | 55 % | 4/1 | +6.6 R | +5.8 R | +0.53 R | -1.1 R |

## Je Wert (15 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 118 | 0.7 | 31 % | 26/67 | -8.7 R | -34.4 R | -0.29 R | -38.6 R |
| ETH/USD | 115 | 0.6 | 33 % | 31/66 | -0.2 R | -16.9 R | -0.15 R | -29.2 R |
| SOL/USD | 114 | 0.6 | 46 % | 38/55 | +30.8 R | +15.5 R | +0.14 R | -8.0 R |
| QQQ (Nasdaq 100) | 17 | 0.2 | 65 % | 2/0 | +7.8 R | +7.2 R | +0.42 R | -1.3 R |
| SPY (S&P 500) | 11 | 0.1 | 64 % | 1/0 | +5.0 R | +4.4 R | +0.40 R | -0.7 R |

## Je Wert (60 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 36 | 0.2 | 42 % | 7/15 | +1.2 R | -3.3 R | -0.09 R | -7.4 R |
| ETH/USD | 36 | 0.2 | 44 % | 4/14 | -1.7 R | -5.3 R | -0.15 R | -9.6 R |
| SOL/USD | 22 | 0.1 | 41 % | 4/9 | -0.1 R | -1.9 R | -0.09 R | -6.3 R |
| QQQ (Nasdaq 100) | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |
| SPY (S&P 500) | 2 | 0.0 | 100 % | 0/0 | +0.4 R | +0.3 R | +0.17 R | 0.0 R |

## Je Wert (60 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 35 | 0.2 | 40 % | 3/13 | -2.8 R | -6.0 R | -0.17 R | -7.6 R |
| ETH/USD | 36 | 0.2 | 47 % | 2/10 | -2.0 R | -4.6 R | -0.13 R | -8.3 R |
| SOL/USD | 22 | 0.1 | 41 % | 1/8 | -1.0 R | -2.4 R | -0.11 R | -5.4 R |
| QQQ (Nasdaq 100) | 2 | 0.0 | 100 % | 0/0 | +0.2 R | +0.2 R | +0.10 R | 0.0 R |
| SPY (S&P 500) | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |

## Stabilität: erste vs. zweite Hälfte (Krypto)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator (1. Hälfte) | 690 | 7.6 | 37 % | 202/408 | +29.1 R | -152.2 R | -0.22 R | -166.4 R |
| 15 Min A: nur Two Pole Oscillator (2. Hälfte) | 671 | 7.4 | 34 % | 180/412 | -21.4 R | -155.8 R | -0.23 R | -172.8 R |
| 15 Min B: + EMA 200 Trend (1. Hälfte) | 331 | 3.7 | 38 % | 108/191 | +37.0 R | -51.8 R | -0.16 R | -82.1 R |
| 15 Min B: + EMA 200 Trend (2. Hälfte) | 311 | 3.4 | 33 % | 91/191 | -1.4 R | -65.3 R | -0.21 R | -76.7 R |
| 15 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 176 | 1.9 | 36 % | 53/109 | +5.1 R | -39.7 R | -0.23 R | -62.6 R |
| 15 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 176 | 1.9 | 30 % | 44/109 | -15.6 R | -49.3 R | -0.28 R | -55.6 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 128 | 1.4 | 34 % | 37/83 | -4.6 R | -35.6 R | -0.28 R | -50.4 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 125 | 1.4 | 30 % | 31/78 | -11.4 R | -35.4 R | -0.28 R | -39.1 R |
| 15 Min E: wie C, SL 2 x ATR (1. Hälfte) | 173 | 1.9 | 40 % | 54/90 | +28.8 R | -3.9 R | -0.02 R | -41.5 R |
| 15 Min E: wie C, SL 2 x ATR (2. Hälfte) | 174 | 1.9 | 32 % | 41/98 | -7.0 R | -31.9 R | -0.18 R | -39.5 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 79 | 0.9 | 34 % | 23/46 | +0.9 R | -15.6 R | -0.20 R | -21.9 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 92 | 1.0 | 32 % | 16/53 | -12.9 R | -25.5 R | -0.28 R | -27.4 R |
| 60 Min A: nur Two Pole Oscillator (1. Hälfte) | 165 | 1.8 | 33 % | 16/73 | -25.3 R | -46.1 R | -0.28 R | -49.6 R |
| 60 Min A: nur Two Pole Oscillator (2. Hälfte) | 190 | 2.1 | 42 % | 24/76 | -3.7 R | -21.0 R | -0.11 R | -30.4 R |
| 60 Min B: + EMA 200 Trend (1. Hälfte) | 76 | 0.8 | 37 % | 8/30 | -8.1 R | -17.5 R | -0.23 R | -22.0 R |
| 60 Min B: + EMA 200 Trend (2. Hälfte) | 89 | 1.0 | 42 % | 20/39 | +4.7 R | -3.9 R | -0.04 R | -15.1 R |
| 60 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 45 | 0.5 | 42 % | 6/16 | +0.4 R | -4.6 R | -0.10 R | -8.5 R |
| 60 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 49 | 0.5 | 43 % | 9/22 | -1.0 R | -5.8 R | -0.12 R | -14.6 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 35 | 0.4 | 43 % | 2/13 | -4.4 R | -8.3 R | -0.24 R | -11.8 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 43 | 0.5 | 44 % | 9/18 | +2.4 R | -1.8 R | -0.04 R | -10.2 R |
| 60 Min E: wie C, SL 2 x ATR (1. Hälfte) | 44 | 0.5 | 41 % | 2/11 | -2.7 R | -6.4 R | -0.14 R | -10.7 R |
| 60 Min E: wie C, SL 2 x ATR (2. Hälfte) | 49 | 0.5 | 45 % | 4/20 | -3.1 R | -6.7 R | -0.14 R | -13.4 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 27 | 0.3 | 48 % | 1/7 | +0.4 R | -1.9 R | -0.07 R | -4.7 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 21 | 0.2 | 38 % | 2/8 | -3.4 R | -5.1 R | -0.24 R | -5.4 R |

## Letzte 60 Tage (alle Werte, gleicher Zeitraum)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 511 | 8.5 | 36 % | 131/294 | -10.2 R | -90.1 R | -0.18 R | -108.9 R |
| 15 Min B: + EMA 200 Trend | 248 | 4.1 | 37 % | 73/136 | +15.4 R | -25.9 R | -0.10 R | -39.3 R |
| 15 Min C: + EMA 200 + ADX>20 | 143 | 2.4 | 34 % | 36/76 | -1.2 R | -22.4 R | -0.16 R | -32.9 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 102 | 1.7 | 34 % | 25/54 | -1.3 R | -16.1 R | -0.16 R | -25.1 R |
| 15 Min E: wie C, SL 2 x ATR | 141 | 2.4 | 36 % | 30/66 | +3.6 R | -12.0 R | -0.09 R | -29.5 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 82 | 1.4 | 39 % | 13/34 | +0.8 R | -7.5 R | -0.09 R | -23.7 R |
| 60 Min A: nur Two Pole Oscillator | 136 | 2.3 | 46 % | 16/47 | +4.4 R | -5.6 R | -0.04 R | -18.2 R |
| 60 Min B: + EMA 200 Trend | 59 | 1.0 | 51 % | 14/22 | +9.6 R | +4.7 R | +0.08 R | -10.1 R |
| 60 Min C: + EMA 200 + ADX>20 | 38 | 0.6 | 53 % | 8/14 | +4.3 R | +1.1 R | +0.03 R | -9.9 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 29 | 0.5 | 52 % | 8/10 | +7.3 R | +4.7 R | +0.16 R | -6.5 R |
| 60 Min E: wie C, SL 2 x ATR | 38 | 0.6 | 55 % | 4/12 | +2.8 R | +0.4 R | +0.01 R | -8.5 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 17 | 0.3 | 47 % | 2/5 | -0.8 R | -2.1 R | -0.12 R | -4.4 R |
