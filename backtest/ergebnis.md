# Backtest Signal-Bot

Erstellt: 2026-12-22 16:23 UTC  
15-Minuten-Kerzen. Krypto: Coinbase, 180 Tage. QQQ/SPY: Yahoo, 60 Tage (mehr gibt es gratis nicht in 15 Min).  
Ruhezeit 23–07 Uhr berücksichtigt, nur ein offener Trade pro Wert, Kosten abgezogen. R = Vielfaches des Risikos (1 R = 1 % Konto = 100 USD).

## Alle Werte zusammen

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 939 | 5.2 | 44 % | 139/382 | +196.0 R | +71.8 R | +0.08 R | -39.4 R |
| 15 Min B: + EMA 200 Trend | 690 | 3.8 | 45 % | 110/281 | +168.7 R | +80.4 R | +0.12 R | -33.9 R |
| 15 Min C: + EMA 200 + ADX>20 | 421 | 2.3 | 46 % | 57/163 | +92.6 R | +44.7 R | +0.11 R | -27.7 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 288 | 1.6 | 49 % | 42/113 | +81.4 R | +49.2 R | +0.17 R | -25.1 R |
| 15 Min E: wie C, SL 2 x ATR | 421 | 2.3 | 46 % | 57/163 | +92.6 R | +44.7 R | +0.11 R | -27.7 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 243 | 1.3 | 48 % | 32/87 | +48.2 R | +23.3 R | +0.10 R | -18.1 R |
| 60 Min A: nur Two Pole Oscillator | 200 | 1.1 | 41 % | 4/56 | -14.5 R | -28.2 R | -0.14 R | -38.7 R |
| 60 Min B: + EMA 200 Trend | 161 | 0.9 | 43 % | 4/43 | -5.7 R | -16.6 R | -0.10 R | -28.0 R |
| 60 Min C: + EMA 200 + ADX>20 | 93 | 0.5 | 44 % | 2/25 | -5.0 R | -10.9 R | -0.12 R | -15.4 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 72 | 0.4 | 44 % | 2/19 | -1.5 R | -6.1 R | -0.08 R | -12.9 R |
| 60 Min E: wie C, SL 2 x ATR | 93 | 0.5 | 44 % | 2/25 | -5.0 R | -10.9 R | -0.12 R | -15.4 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 51 | 0.3 | 43 % | 2/13 | -0.9 R | -4.4 R | -0.09 R | -6.3 R |

## Je Wert (15 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 92 | 0.5 | 30 % | 11/55 | -6.6 R | -26.9 R | -0.29 R | -27.0 R |
| ETH/USD | 84 | 0.5 | 36 % | 16/44 | +16.4 R | +4.5 R | +0.05 R | -12.8 R |
| SOL/USD | 89 | 0.5 | 47 % | 16/40 | +38.8 R | +27.2 R | +0.31 R | -5.6 R |
| QQQ (Nasdaq 100) | 12 | 0.1 | 67 % | 2/0 | +6.5 R | +6.1 R | +0.51 R | -1.1 R |
| SPY (S&P 500) | 7 | 0.1 | 57 % | 0/0 | +2.9 R | +2.6 R | +0.37 R | -0.2 R |
| DIA (Dow Jones) | 8 | 0.1 | 62 % | 2/1 | +3.8 R | +3.5 R | +0.43 R | -1.0 R |
| IWM (Russell 2000) | 11 | 0.1 | 55 % | 1/3 | +0.5 R | +0.0 R | +0.00 R | -2.3 R |
| NVDA (Nvidia) | 16 | 0.2 | 56 % | 1/3 | +3.8 R | +3.5 R | +0.22 R | -2.1 R |
| AMD | 14 | 0.2 | 71 % | 1/0 | +7.9 R | +7.7 R | +0.55 R | -0.7 R |
| META | 16 | 0.2 | 50 % | 2/2 | +3.3 R | +3.0 R | +0.19 R | -1.7 R |
| GOOGL (Google) | 15 | 0.2 | 67 % | 1/3 | +6.1 R | +5.8 R | +0.39 R | -1.4 R |
| AMZN (Amazon) | 11 | 0.1 | 73 % | 1/1 | +4.6 R | +4.3 R | +0.39 R | -1.0 R |
| TSLA (Tesla) | 16 | 0.2 | 69 % | 1/2 | +4.3 R | +4.0 R | +0.25 R | -1.6 R |
| MSFT (Microsoft) | 12 | 0.1 | 67 % | 1/3 | +2.8 R | +2.6 R | +0.21 R | -3.2 R |
| AAPL (Apple) | 18 | 0.2 | 33 % | 1/6 | -2.6 R | -3.1 R | -0.17 R | -5.8 R |

## Je Wert (15 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 92 | 0.5 | 30 % | 11/55 | -6.6 R | -26.9 R | -0.29 R | -27.0 R |
| ETH/USD | 84 | 0.5 | 36 % | 16/44 | +16.4 R | +4.5 R | +0.05 R | -12.8 R |
| SOL/USD | 89 | 0.5 | 47 % | 16/40 | +38.8 R | +27.2 R | +0.31 R | -5.6 R |
| QQQ (Nasdaq 100) | 12 | 0.1 | 67 % | 2/0 | +6.5 R | +6.1 R | +0.51 R | -1.1 R |
| SPY (S&P 500) | 7 | 0.1 | 57 % | 0/0 | +2.9 R | +2.6 R | +0.37 R | -0.2 R |
| DIA (Dow Jones) | 8 | 0.1 | 62 % | 2/1 | +3.8 R | +3.5 R | +0.43 R | -1.0 R |
| IWM (Russell 2000) | 11 | 0.1 | 55 % | 1/3 | +0.5 R | +0.0 R | +0.00 R | -2.3 R |
| NVDA (Nvidia) | 16 | 0.2 | 56 % | 1/3 | +3.8 R | +3.5 R | +0.22 R | -2.1 R |
| AMD | 14 | 0.2 | 71 % | 1/0 | +7.9 R | +7.7 R | +0.55 R | -0.7 R |
| META | 16 | 0.2 | 50 % | 2/2 | +3.3 R | +3.0 R | +0.19 R | -1.7 R |
| GOOGL (Google) | 15 | 0.2 | 67 % | 1/3 | +6.1 R | +5.8 R | +0.39 R | -1.4 R |
| AMZN (Amazon) | 11 | 0.1 | 73 % | 1/1 | +4.6 R | +4.3 R | +0.39 R | -1.0 R |
| TSLA (Tesla) | 16 | 0.2 | 69 % | 1/2 | +4.3 R | +4.0 R | +0.25 R | -1.6 R |
| MSFT (Microsoft) | 12 | 0.1 | 67 % | 1/3 | +2.8 R | +2.6 R | +0.21 R | -3.2 R |
| AAPL (Apple) | 18 | 0.2 | 33 % | 1/6 | -2.6 R | -3.1 R | -0.17 R | -5.8 R |

## Je Wert (60 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 27 | 0.1 | 33 % | 1/11 | -5.7 R | -8.2 R | -0.30 R | -10.5 R |
| ETH/USD | 27 | 0.1 | 48 % | 0/7 | -1.3 R | -3.3 R | -0.12 R | -4.0 R |
| SOL/USD | 18 | 0.1 | 39 % | 1/7 | -0.5 R | -1.6 R | -0.09 R | -4.6 R |
| QQQ (Nasdaq 100) | 2 | 0.0 | 100 % | 0/0 | +0.2 R | +0.2 R | +0.10 R | 0.0 R |
| SPY (S&P 500) | 1 | 0.0 | 100 % | 0/0 | +0.1 R | +0.1 R | +0.09 R | 0.0 R |
| DIA (Dow Jones) | 2 | 0.0 | 50 % | 0/0 | -0.1 R | -0.1 R | -0.05 R | -0.3 R |
| IWM (Russell 2000) | 1 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.26 R | 0.0 R |
| NVDA (Nvidia) | 4 | 0.0 | 25 % | 0/0 | +0.9 R | +0.9 R | +0.22 R | -0.6 R |
| AMD | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |
| META | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |
| GOOGL (Google) | 2 | 0.0 | 50 % | 0/0 | -0.0 R | -0.0 R | -0.01 R | -0.1 R |
| AMZN (Amazon) | 3 | 0.0 | 67 % | 0/0 | +0.6 R | +0.6 R | +0.19 R | -0.0 R |
| TSLA (Tesla) | 3 | 0.0 | 0 % | 0/0 | -0.5 R | -0.5 R | -0.17 R | -0.5 R |
| MSFT (Microsoft) | 1 | 0.0 | 100 % | 0/0 | +0.6 R | +0.6 R | +0.59 R | 0.0 R |
| AAPL (Apple) | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |

## Je Wert (60 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 27 | 0.1 | 33 % | 1/11 | -5.7 R | -8.2 R | -0.30 R | -10.5 R |
| ETH/USD | 27 | 0.1 | 48 % | 0/7 | -1.3 R | -3.3 R | -0.12 R | -4.0 R |
| SOL/USD | 18 | 0.1 | 39 % | 1/7 | -0.5 R | -1.6 R | -0.09 R | -4.6 R |
| QQQ (Nasdaq 100) | 2 | 0.0 | 100 % | 0/0 | +0.2 R | +0.2 R | +0.10 R | 0.0 R |
| SPY (S&P 500) | 1 | 0.0 | 100 % | 0/0 | +0.1 R | +0.1 R | +0.09 R | 0.0 R |
| DIA (Dow Jones) | 2 | 0.0 | 50 % | 0/0 | -0.1 R | -0.1 R | -0.05 R | -0.3 R |
| IWM (Russell 2000) | 1 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.26 R | 0.0 R |
| NVDA (Nvidia) | 4 | 0.0 | 25 % | 0/0 | +0.9 R | +0.9 R | +0.22 R | -0.6 R |
| AMD | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |
| META | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |
| GOOGL (Google) | 2 | 0.0 | 50 % | 0/0 | -0.0 R | -0.0 R | -0.01 R | -0.1 R |
| AMZN (Amazon) | 3 | 0.0 | 67 % | 0/0 | +0.6 R | +0.6 R | +0.19 R | -0.0 R |
| TSLA (Tesla) | 3 | 0.0 | 0 % | 0/0 | -0.5 R | -0.5 R | -0.17 R | -0.5 R |
| MSFT (Microsoft) | 1 | 0.0 | 100 % | 0/0 | +0.6 R | +0.6 R | +0.59 R | 0.0 R |
| AAPL (Apple) | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |

## Stabilität: erste vs. zweite Hälfte (Krypto)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator (1. Hälfte) | 328 | 3.6 | 41 % | 61/164 | +90.0 R | +24.8 R | +0.08 R | -39.4 R |
| 15 Min A: nur Two Pole Oscillator (2. Hälfte) | 328 | 3.6 | 37 % | 56/173 | +51.7 R | +0.2 R | +0.00 R | -28.3 R |
| 15 Min B: + EMA 200 Trend (1. Hälfte) | 238 | 2.6 | 42 % | 50/119 | +79.1 R | +31.6 R | +0.13 R | -33.9 R |
| 15 Min B: + EMA 200 Trend (2. Hälfte) | 231 | 2.5 | 35 % | 41/125 | +39.3 R | +4.3 R | +0.02 R | -23.2 R |
| 15 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 132 | 1.5 | 42 % | 24/66 | +36.5 R | +11.4 R | +0.09 R | -27.7 R |
| 15 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 133 | 1.5 | 34 % | 19/73 | +12.2 R | -6.7 R | -0.05 R | -23.5 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 93 | 1.0 | 41 % | 19/47 | +28.8 R | +11.8 R | +0.13 R | -25.1 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 89 | 1.0 | 36 % | 13/49 | +11.1 R | -1.4 R | -0.02 R | -15.2 R |
| 15 Min E: wie C, SL 2 x ATR (1. Hälfte) | 132 | 1.5 | 42 % | 24/66 | +36.5 R | +11.4 R | +0.09 R | -27.7 R |
| 15 Min E: wie C, SL 2 x ATR (2. Hälfte) | 133 | 1.5 | 34 % | 19/73 | +12.2 R | -6.7 R | -0.05 R | -23.5 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 64 | 0.7 | 38 % | 12/36 | +10.9 R | -2.0 R | -0.03 R | -18.1 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 68 | 0.8 | 34 % | 8/38 | -2.2 R | -11.3 R | -0.17 R | -18.3 R |
| 60 Min A: nur Two Pole Oscillator (1. Hälfte) | 77 | 0.8 | 34 % | 1/24 | -12.9 R | -20.1 R | -0.26 R | -22.9 R |
| 60 Min A: nur Two Pole Oscillator (2. Hälfte) | 84 | 0.9 | 44 % | 3/31 | -3.0 R | -9.2 R | -0.11 R | -18.7 R |
| 60 Min B: + EMA 200 Trend (1. Hälfte) | 55 | 0.6 | 35 % | 1/15 | -7.4 R | -12.5 R | -0.23 R | -17.3 R |
| 60 Min B: + EMA 200 Trend (2. Hälfte) | 75 | 0.8 | 43 % | 3/28 | -1.5 R | -7.1 R | -0.09 R | -15.5 R |
| 60 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 33 | 0.4 | 42 % | 1/8 | +0.5 R | -2.3 R | -0.07 R | -7.4 R |
| 60 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 39 | 0.4 | 38 % | 1/17 | -7.9 R | -10.8 R | -0.28 R | -13.1 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 24 | 0.3 | 46 % | 1/5 | +0.7 R | -1.3 R | -0.05 R | -6.2 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 33 | 0.4 | 39 % | 1/14 | -4.8 R | -7.3 R | -0.22 R | -11.7 R |
| 60 Min E: wie C, SL 2 x ATR (1. Hälfte) | 33 | 0.4 | 42 % | 1/8 | +0.5 R | -2.3 R | -0.07 R | -7.4 R |
| 60 Min E: wie C, SL 2 x ATR (2. Hälfte) | 39 | 0.4 | 38 % | 1/17 | -7.9 R | -10.8 R | -0.28 R | -13.1 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 21 | 0.2 | 52 % | 1/5 | +3.4 R | +1.6 R | +0.08 R | -3.4 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 19 | 0.2 | 32 % | 1/8 | -4.5 R | -6.0 R | -0.32 R | -6.3 R |

## Letzte 60 Tage (alle Werte, gleicher Zeitraum)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 438 | 7.3 | 45 % | 52/149 | +73.1 R | +38.6 R | +0.09 R | -32.6 R |
| 15 Min B: + EMA 200 Trend | 336 | 5.6 | 47 % | 42/113 | +72.2 R | +45.2 R | +0.13 R | -23.0 R |
| 15 Min C: + EMA 200 + ADX>20 | 213 | 3.5 | 49 % | 22/66 | +45.4 R | +30.4 R | +0.14 R | -16.1 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 144 | 2.4 | 53 % | 16/47 | +38.9 R | +29.1 R | +0.20 R | -11.5 R |
| 15 Min E: wie C, SL 2 x ATR | 213 | 3.5 | 49 % | 22/66 | +45.4 R | +30.4 R | +0.14 R | -16.1 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 138 | 2.3 | 54 % | 13/36 | +31.7 R | +23.7 R | +0.17 R | -8.4 R |
| 60 Min A: nur Two Pole Oscillator | 88 | 1.5 | 51 % | 3/14 | +8.1 R | +4.5 R | +0.05 R | -6.7 R |
| 60 Min B: + EMA 200 Trend | 75 | 1.2 | 53 % | 3/13 | +8.6 R | +5.4 R | +0.07 R | -6.3 R |
| 60 Min C: + EMA 200 + ADX>20 | 47 | 0.8 | 51 % | 1/9 | +1.6 R | -0.4 R | -0.01 R | -6.2 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 35 | 0.6 | 51 % | 1/6 | +4.9 R | +3.3 R | +0.10 R | -3.6 R |
| 60 Min E: wie C, SL 2 x ATR | 47 | 0.8 | 51 % | 1/9 | +1.6 R | -0.4 R | -0.01 R | -6.2 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 24 | 0.4 | 38 % | 1/5 | -2.0 R | -3.2 R | -0.13 R | -3.5 R |
