# Backtest der aktiven Strategie

Quelle: coinbase, Signale 03.01.2022 bis 27.12.2026, erstellt 2026-12-27 17:37 UTC.  
Regeln aus `bot/config.py` (SWING): Ausbruch mit viel Volumen, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 4122 | 38.2 % | +0.139 | +574 | +28'760 | 1.23 | 14 % |
| 0.05 % | 4122 | 38.1 % | +0.114 | +471 | +23'601 | 1.18 | 14 % |
| 0.10 % | 4122 | 38.1 % | +0.095 | +393 | +19'723 | 1.15 | 16 % |
| 0.15 % | 4122 | 38.1 % | +0.076 | +315 | +15'846 | 1.12 | 19 % |
| 0.30 % | 4122 | 38.1 % | +0.020 | +82 | +4'214 | 1.03 | 36 % |
| 0.50 % | 4122 | 38.1 % | -0.056 | -229 | -11'295 | 0.93 | Konto leer |
| 1.30 % | 4122 | 38.0 % | -0.357 | -1474 | -73'331 | 0.61 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.058 bis +0.228 R, mit 0.15 % Kosten -0.003 bis +0.165 R.

## Einzeln (Kosten 0.15 %)

| Zeitebene | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 24/12/8-Std.-Kerzen allein | 260 | 46.2 % | +0.282 | +73 | +3'666 | 1.52 | 7 % |
| 4-Std.-Kerzen allein | 561 | 40.1 % | +0.157 | +88 | +4'408 | 1.25 | 7 % |
| 2-Std.-Kerzen allein | 1131 | 38.5 % | +0.096 | +109 | +5'443 | 1.15 | 13 % |
| 1-Std.-Kerzen allein | 2212 | 36.5 % | +0.024 | +52 | +2'709 | 1.04 | 25 % |
| alle zusammen | 4122 | 38.1 % | +0.076 | +315 | +15'846 | 1.12 | 19 % |

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 1394 | 38.0 % | +0.133 | +186 | +9'341 | 1.22 | 14 % |
| BTC/USD, mit | 1394 | 37.9 % | +0.055 | +77 | +3'916 | 1.08 | 20 % |
| ETH/USD, ohne | 1410 | 37.1 % | +0.109 | +154 | +7'689 | 1.17 | 12 % |
| ETH/USD, mit | 1410 | 37.0 % | +0.047 | +67 | +3'347 | 1.07 | 18 % |
| SOL/USD, ohne | 1318 | 39.5 % | +0.178 | +235 | +11'730 | 1.29 | 9 % |
| SOL/USD, mit | 1318 | 39.5 % | +0.130 | +172 | +8'583 | 1.21 | 11 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 2043 | 38.5 % | +0.150 | +307 | +15'389 | 1.25 | 14 % |
| LONG, mit | 2043 | 38.4 % | +0.072 | +148 | +7'428 | 1.11 | 23 % |
| SHORT, ohne | 2079 | 37.9 % | +0.128 | +267 | +13'371 | 1.21 | 16 % |
| SHORT, mit | 2079 | 37.9 % | +0.080 | +167 | +8'418 | 1.13 | 23 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2022, ohne | 721 | 39.5 % | +0.172 | +124 | +6'212 | 1.29 | 14 % |
| 2022, mit | 721 | 39.4 % | +0.119 | +86 | +4'301 | 1.19 | 15 % |
| 2023, ohne | 839 | 38.6 % | +0.150 | +126 | +6'362 | 1.25 | 15 % |
| 2023, mit | 839 | 38.4 % | +0.078 | +66 | +3'375 | 1.12 | 24 % |
| 2024, ohne | 864 | 37.4 % | +0.120 | +104 | +5'188 | 1.19 | 14 % |
| 2024, mit | 864 | 37.4 % | +0.058 | +50 | +2'487 | 1.09 | 21 % |
| 2025, ohne | 857 | 37.8 % | +0.129 | +111 | +5'543 | 1.21 | 14 % |
| 2025, mit | 857 | 37.8 % | +0.071 | +60 | +3'024 | 1.11 | 17 % |
| 2026, ohne | 841 | 37.8 % | +0.130 | +109 | +5'455 | 1.21 | 27 % |
| 2026, mit | 841 | 37.8 % | +0.063 | +53 | +2'659 | 1.10 | 36 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach der EMA 200. Mittel aus je so vielen Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 4122 | 38.2 % | +0.139 | +574 | +28'760 | 1.23 | 14 % |
| Zufall 1 | 4107 | 33.7 % | +0.006 | +23 | +1'059 | 1.01 | 53 % |
| Zufall 2 | 4112 | 34.9 % | +0.042 | +173 | +8'653 | 1.06 | 25 % |
| Zufall 3 | 4112 | 33.0 % | -0.015 | -63 | -3'154 | 0.98 | 79 % |
| Zufall 4 | 4105 | 34.7 % | +0.036 | +148 | +7'492 | 1.06 | 42 % |
| Zufall 5 | 4106 | 34.8 % | +0.042 | +173 | +8'760 | 1.07 | 35 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 4122 | 38.2 % | +0.139 | +574 | +28'760 | 1.23 | 14 % |
| Einstieg von Hand 15 Min nach Meldung | 4111 | 38.2 % | +0.129 | +532 | +26'692 | 1.21 | 14 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 1.51 | 0.84 |
| Sortino | 3.25 | 1.67 |
| Calmar | 1.52 | 0.65 |
| Ø Gewinn USD | +99 | +96 |
| Ø Verlust USD | -50 | -53 |
| Kosten USD | 0 | 12914 |
| Kosten in % der Brutto-Gewinne | 0 % | 8 % |
| Trades pro Tag | 2.26 | 2.26 |

Ziel erreicht: 1554, Stop erreicht: 2542, Zeit abgelaufen: 26. Haltedauer: in der Hälfte der Fälle höchstens 1.2 Tage, längste 45 Tage.  
Gleichzeitig offen: höchstens 12 Trades, zusammen 3.6 × Kontogrösse und 6.0 % Risiko.  
Bei 0 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 50 USD.
