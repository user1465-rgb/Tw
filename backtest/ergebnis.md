# Backtest Signal-Bot

Erstellt: 2026-12-21 22:35 UTC  
15-Minuten-Kerzen. Krypto: Coinbase, 180 Tage. QQQ/SPY: Yahoo, 60 Tage (mehr gibt es gratis nicht in 15 Min).  
Ruhezeit 23–07 Uhr berücksichtigt, nur ein offener Trade pro Wert, Kosten abgezogen. R = Vielfaches des Risikos (1 R = 1 % Konto = 100 USD).

## Alle Werte zusammen

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 982 | 5.4 | 45 % | 230/393 | +156.5 R | +26.2 R | +0.03 R | -52.0 R |
| 15 Min B: + EMA 200 Trend | 723 | 4.0 | 45 % | 174/291 | +129.2 R | +36.8 R | +0.05 R | -43.5 R |
| 15 Min C: + EMA 200 + ADX>20 | 438 | 2.4 | 46 % | 91/174 | +67.9 R | +17.9 R | +0.04 R | -34.4 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 302 | 1.7 | 49 % | 64/122 | +58.7 R | +25.1 R | +0.08 R | -27.0 R |
| 15 Min E: wie C, SL 2 x ATR | 438 | 2.4 | 46 % | 91/174 | +67.9 R | +17.9 R | +0.04 R | -34.4 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 248 | 1.4 | 48 % | 45/91 | +36.5 R | +10.4 R | +0.04 R | -20.4 R |
| 60 Min A: nur Two Pole Oscillator | 215 | 1.2 | 41 % | 10/60 | -16.9 R | -31.7 R | -0.15 R | -42.4 R |
| 60 Min B: + EMA 200 Trend | 171 | 0.9 | 44 % | 10/45 | -5.8 R | -17.3 R | -0.10 R | -29.0 R |
| 60 Min C: + EMA 200 + ADX>20 | 103 | 0.6 | 46 % | 6/27 | -3.7 R | -10.2 R | -0.10 R | -16.2 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 82 | 0.5 | 46 % | 6/21 | -0.2 R | -5.4 R | -0.07 R | -13.7 R |
| 60 Min E: wie C, SL 2 x ATR | 103 | 0.6 | 46 % | 6/27 | -3.7 R | -10.2 R | -0.10 R | -16.2 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 55 | 0.3 | 44 % | 3/15 | -2.6 R | -6.4 R | -0.12 R | -6.7 R |

## Je Wert (15 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 95 | 0.5 | 34 % | 22/55 | -4.2 R | -25.3 R | -0.27 R | -28.9 R |
| ETH/USD | 86 | 0.5 | 36 % | 25/46 | +7.0 R | -5.1 R | -0.06 R | -12.2 R |
| SOL/USD | 94 | 0.5 | 46 % | 30/44 | +25.1 R | +12.7 R | +0.13 R | -5.6 R |
| QQQ (Nasdaq 100) | 12 | 0.1 | 67 % | 2/0 | +6.5 R | +6.1 R | +0.51 R | -1.1 R |
| SPY (S&P 500) | 7 | 0.1 | 57 % | 0/0 | +2.9 R | +2.6 R | +0.37 R | -0.2 R |
| DIA (Dow Jones) | 9 | 0.1 | 56 % | 2/2 | +2.8 R | +2.4 R | +0.26 R | -1.2 R |
| IWM (Russell 2000) | 12 | 0.1 | 50 % | 1/4 | -0.5 R | -1.0 R | -0.08 R | -3.4 R |
| NVDA (Nvidia) | 17 | 0.2 | 59 % | 1/3 | +4.9 R | +4.6 R | +0.27 R | -2.1 R |
| AMD | 14 | 0.2 | 71 % | 1/0 | +7.9 R | +7.7 R | +0.55 R | -0.7 R |
| META | 17 | 0.2 | 47 % | 2/3 | +2.3 R | +1.9 R | +0.11 R | -1.7 R |
| GOOGL (Google) | 15 | 0.2 | 67 % | 1/3 | +6.1 R | +5.8 R | +0.39 R | -1.4 R |
| AMZN (Amazon) | 11 | 0.1 | 73 % | 1/1 | +4.6 R | +4.3 R | +0.39 R | -1.0 R |
| TSLA (Tesla) | 18 | 0.2 | 61 % | 1/3 | +3.2 R | +2.8 R | +0.16 R | -1.7 R |
| MSFT (Microsoft) | 13 | 0.2 | 62 % | 1/4 | +1.8 R | +1.6 R | +0.12 R | -4.3 R |
| AAPL (Apple) | 18 | 0.2 | 33 % | 1/6 | -2.6 R | -3.1 R | -0.17 R | -5.8 R |

## Je Wert (15 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 95 | 0.5 | 34 % | 22/55 | -4.2 R | -25.3 R | -0.27 R | -28.9 R |
| ETH/USD | 86 | 0.5 | 36 % | 25/46 | +7.0 R | -5.1 R | -0.06 R | -12.2 R |
| SOL/USD | 94 | 0.5 | 46 % | 30/44 | +25.1 R | +12.7 R | +0.13 R | -5.6 R |
| QQQ (Nasdaq 100) | 12 | 0.1 | 67 % | 2/0 | +6.5 R | +6.1 R | +0.51 R | -1.1 R |
| SPY (S&P 500) | 7 | 0.1 | 57 % | 0/0 | +2.9 R | +2.6 R | +0.37 R | -0.2 R |
| DIA (Dow Jones) | 9 | 0.1 | 56 % | 2/2 | +2.8 R | +2.4 R | +0.26 R | -1.2 R |
| IWM (Russell 2000) | 12 | 0.1 | 50 % | 1/4 | -0.5 R | -1.0 R | -0.08 R | -3.4 R |
| NVDA (Nvidia) | 17 | 0.2 | 59 % | 1/3 | +4.9 R | +4.6 R | +0.27 R | -2.1 R |
| AMD | 14 | 0.2 | 71 % | 1/0 | +7.9 R | +7.7 R | +0.55 R | -0.7 R |
| META | 17 | 0.2 | 47 % | 2/3 | +2.3 R | +1.9 R | +0.11 R | -1.7 R |
| GOOGL (Google) | 15 | 0.2 | 67 % | 1/3 | +6.1 R | +5.8 R | +0.39 R | -1.4 R |
| AMZN (Amazon) | 11 | 0.1 | 73 % | 1/1 | +4.6 R | +4.3 R | +0.39 R | -1.0 R |
| TSLA (Tesla) | 18 | 0.2 | 61 % | 1/3 | +3.2 R | +2.8 R | +0.16 R | -1.7 R |
| MSFT (Microsoft) | 13 | 0.2 | 62 % | 1/4 | +1.8 R | +1.6 R | +0.12 R | -4.3 R |
| AAPL (Apple) | 18 | 0.2 | 33 % | 1/6 | -2.6 R | -3.1 R | -0.17 R | -5.8 R |

## Je Wert (60 Min C: + EMA 200 + ADX>20)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 31 | 0.2 | 35 % | 3/12 | -4.2 R | -7.1 R | -0.23 R | -8.6 R |
| ETH/USD | 30 | 0.2 | 47 % | 2/8 | -1.0 R | -3.2 R | -0.11 R | -5.8 R |
| SOL/USD | 19 | 0.1 | 42 % | 1/7 | -1.4 R | -2.5 R | -0.13 R | -4.6 R |
| QQQ (Nasdaq 100) | 2 | 0.0 | 100 % | 0/0 | +0.2 R | +0.2 R | +0.10 R | 0.0 R |
| SPY (S&P 500) | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |
| DIA (Dow Jones) | 2 | 0.0 | 50 % | 0/0 | -0.1 R | -0.1 R | -0.05 R | -0.3 R |
| IWM (Russell 2000) | 1 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.26 R | 0.0 R |
| NVDA (Nvidia) | 4 | 0.0 | 25 % | 0/0 | +0.9 R | +0.9 R | +0.22 R | -0.6 R |
| AMD | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |
| META | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |
| GOOGL (Google) | 3 | 0.0 | 67 % | 0/0 | +0.3 R | +0.3 R | +0.09 R | -0.1 R |
| AMZN (Amazon) | 3 | 0.0 | 67 % | 0/0 | +0.6 R | +0.6 R | +0.19 R | -0.0 R |
| TSLA (Tesla) | 3 | 0.0 | 0 % | 0/0 | -0.5 R | -0.5 R | -0.17 R | -0.5 R |
| MSFT (Microsoft) | 1 | 0.0 | 100 % | 0/0 | +0.6 R | +0.6 R | +0.59 R | 0.0 R |
| AAPL (Apple) | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |

## Je Wert (60 Min E: wie C, SL 2 x ATR)

| Wert | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| BTC/USD | 31 | 0.2 | 35 % | 3/12 | -4.2 R | -7.1 R | -0.23 R | -8.6 R |
| ETH/USD | 30 | 0.2 | 47 % | 2/8 | -1.0 R | -3.2 R | -0.11 R | -5.8 R |
| SOL/USD | 19 | 0.1 | 42 % | 1/7 | -1.4 R | -2.5 R | -0.13 R | -4.6 R |
| QQQ (Nasdaq 100) | 2 | 0.0 | 100 % | 0/0 | +0.2 R | +0.2 R | +0.10 R | 0.0 R |
| SPY (S&P 500) | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |
| DIA (Dow Jones) | 2 | 0.0 | 50 % | 0/0 | -0.1 R | -0.1 R | -0.05 R | -0.3 R |
| IWM (Russell 2000) | 1 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.26 R | 0.0 R |
| NVDA (Nvidia) | 4 | 0.0 | 25 % | 0/0 | +0.9 R | +0.9 R | +0.22 R | -0.6 R |
| AMD | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |
| META | 2 | 0.0 | 100 % | 0/0 | +0.3 R | +0.3 R | +0.13 R | 0.0 R |
| GOOGL (Google) | 3 | 0.0 | 67 % | 0/0 | +0.3 R | +0.3 R | +0.09 R | -0.1 R |
| AMZN (Amazon) | 3 | 0.0 | 67 % | 0/0 | +0.6 R | +0.6 R | +0.19 R | -0.0 R |
| TSLA (Tesla) | 3 | 0.0 | 0 % | 0/0 | -0.5 R | -0.5 R | -0.17 R | -0.5 R |
| MSFT (Microsoft) | 1 | 0.0 | 100 % | 0/0 | +0.6 R | +0.6 R | +0.59 R | 0.0 R |
| AAPL (Apple) | 0 | 0.0 | 0 % | 0/0 | +0.0 R | +0.0 R | +0.00 R | 0.0 R |

## Stabilität: erste vs. zweite Hälfte (Krypto)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator (1. Hälfte) | 351 | 3.9 | 42 % | 108/170 | +65.4 R | -3.6 R | -0.01 R | -52.0 R |
| 15 Min A: nur Two Pole Oscillator (2. Hälfte) | 346 | 3.8 | 40 % | 100/174 | +41.8 R | -11.9 R | -0.03 R | -26.9 R |
| 15 Min B: + EMA 200 Trend (1. Hälfte) | 256 | 2.8 | 43 % | 84/123 | +58.8 R | +8.2 R | +0.03 R | -43.5 R |
| 15 Min B: + EMA 200 Trend (2. Hälfte) | 239 | 2.6 | 38 % | 71/126 | +24.4 R | -11.5 R | -0.05 R | -20.6 R |
| 15 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 141 | 1.6 | 43 % | 45/71 | +29.5 R | +2.8 R | +0.02 R | -34.4 R |
| 15 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 134 | 1.5 | 34 % | 32/74 | -1.5 R | -20.6 R | -0.15 R | -26.2 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 100 | 1.1 | 42 % | 34/51 | +21.2 R | +3.3 R | +0.03 R | -27.0 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 91 | 1.0 | 36 % | 20/50 | -0.9 R | -13.6 R | -0.15 R | -18.2 R |
| 15 Min E: wie C, SL 2 x ATR (1. Hälfte) | 141 | 1.6 | 43 % | 45/71 | +29.5 R | +2.8 R | +0.02 R | -34.4 R |
| 15 Min E: wie C, SL 2 x ATR (2. Hälfte) | 134 | 1.5 | 34 % | 32/74 | -1.5 R | -20.6 R | -0.15 R | -26.2 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 69 | 0.8 | 38 % | 21/39 | +5.4 R | -8.6 R | -0.12 R | -18.0 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 68 | 0.8 | 34 % | 12/39 | -8.5 R | -17.6 R | -0.26 R | -20.5 R |
| 60 Min A: nur Two Pole Oscillator (1. Hälfte) | 87 | 1.0 | 32 % | 2/28 | -17.4 R | -25.4 R | -0.29 R | -28.2 R |
| 60 Min A: nur Two Pole Oscillator (2. Hälfte) | 87 | 1.0 | 45 % | 8/31 | -1.3 R | -7.7 R | -0.09 R | -17.0 R |
| 60 Min B: + EMA 200 Trend (1. Hälfte) | 60 | 0.7 | 33 % | 2/17 | -9.7 R | -15.1 R | -0.25 R | -19.3 R |
| 60 Min B: + EMA 200 Trend (2. Hälfte) | 78 | 0.9 | 45 % | 8/28 | +0.2 R | -5.6 R | -0.07 R | -13.9 R |
| 60 Min C: + EMA 200 + ADX>20 (1. Hälfte) | 38 | 0.4 | 39 % | 2/10 | -1.8 R | -5.0 R | -0.13 R | -9.4 R |
| 60 Min C: + EMA 200 + ADX>20 (2. Hälfte) | 42 | 0.5 | 43 % | 4/17 | -4.8 R | -7.9 R | -0.19 R | -11.7 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (1. Hälfte) | 29 | 0.3 | 41 % | 2/7 | -1.5 R | -3.9 R | -0.14 R | -8.1 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP (2. Hälfte) | 36 | 0.4 | 44 % | 4/14 | -1.7 R | -4.4 R | -0.12 R | -9.8 R |
| 60 Min E: wie C, SL 2 x ATR (1. Hälfte) | 38 | 0.4 | 39 % | 2/10 | -1.8 R | -5.0 R | -0.13 R | -9.4 R |
| 60 Min E: wie C, SL 2 x ATR (2. Hälfte) | 42 | 0.5 | 43 % | 4/17 | -4.8 R | -7.9 R | -0.19 R | -11.7 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (1. Hälfte) | 23 | 0.3 | 48 % | 1/7 | +0.4 R | -1.5 R | -0.07 R | -4.4 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) (2. Hälfte) | 20 | 0.2 | 35 % | 2/8 | -3.5 R | -5.1 R | -0.26 R | -5.4 R |

## Letzte 60 Tage (alle Werte, gleicher Zeitraum)

| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |
|---|---|---|---|---|---|---|---|---|
| 15 Min A: nur Two Pole Oscillator | 453 | 7.5 | 46 % | 86/151 | +69.8 R | +33.7 R | +0.07 R | -26.7 R |
| 15 Min B: + EMA 200 Trend | 346 | 5.8 | 48 % | 67/116 | +62.7 R | +34.8 R | +0.10 R | -18.0 R |
| 15 Min C: + EMA 200 + ADX>20 | 216 | 3.6 | 49 % | 32/69 | +33.1 R | +17.9 R | +0.08 R | -15.0 R |
| 15 Min D: + EMA 200 + ADX>20 + VWAP | 147 | 2.5 | 52 % | 20/49 | +27.3 R | +17.3 R | +0.12 R | -11.0 R |
| 15 Min E: wie C, SL 2 x ATR | 216 | 3.6 | 49 % | 32/69 | +33.1 R | +17.9 R | +0.08 R | -15.0 R |
| 15 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 138 | 2.3 | 54 % | 17/37 | +27.4 R | +19.4 R | +0.14 R | -10.5 R |
| 60 Min A: nur Two Pole Oscillator | 93 | 1.6 | 53 % | 7/14 | +10.6 R | +6.7 R | +0.07 R | -6.7 R |
| 60 Min B: + EMA 200 Trend | 80 | 1.3 | 56 % | 7/13 | +11.1 R | +7.6 R | +0.10 R | -6.3 R |
| 60 Min C: + EMA 200 + ADX>20 | 52 | 0.9 | 56 % | 4/9 | +5.2 R | +2.9 R | +0.06 R | -6.2 R |
| 60 Min D: + EMA 200 + ADX>20 + VWAP | 40 | 0.7 | 58 % | 4/6 | +8.5 R | +6.6 R | +0.17 R | -3.6 R |
| 60 Min E: wie C, SL 2 x ATR | 52 | 0.9 | 56 % | 4/9 | +5.2 R | +2.9 R | +0.06 R | -6.2 R |
| 60 Min G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0) | 26 | 0.4 | 42 % | 2/5 | -0.7 R | -2.1 R | -0.08 R | -4.3 R |
