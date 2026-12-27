# Backtest der aktiven Strategie

Quelle: binance, Signale 10.01.2018 bis 22.12.2026, erstellt 2026-12-27 17:41 UTC.  
Regeln aus `bot/config.py` (SWING): Ausbruch mit viel Volumen, Ziel 2-mal so weit wie der Stop. Gerechnet wird mit demselben Code wie im Live-Bot.  
R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  
Zu allen Kosten über 0 % kommt das echte Funding dazu. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.

## Kosten (hin und zurück, in % vom Positionswert)

| Kosten | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 0.00 % | 6666 | 40.1 % | +0.198 | +1322 | +66'178 | 1.33 | 6 % |
| 0.05 % | 6666 | 40.0 % | +0.168 | +1118 | +55'998 | 1.27 | 8 % |
| 0.10 % | 6666 | 40.0 % | +0.150 | +1002 | +50'175 | 1.24 | 8 % |
| 0.15 % | 6666 | 40.0 % | +0.133 | +885 | +44'351 | 1.21 | 9 % |
| 0.30 % | 6666 | 40.0 % | +0.080 | +535 | +26'881 | 1.12 | 11 % |
| 0.50 % | 6666 | 40.0 % | +0.010 | +68 | +3'586 | 1.02 | 51 % |
| 1.30 % | 6666 | 39.9 % | -0.270 | -1799 | -89'590 | 0.69 | Konto leer |

95-%-Bereich pro Trade: ohne Kosten +0.133 bis +0.267 R, mit 0.15 % Kosten +0.067 bis +0.201 R.

## Einzeln (Kosten 0.15 %)

| Zeitebene | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 24/12/8-Std.-Kerzen allein | 400 | 50.0 % | +0.417 | +167 | +8'336 | 1.82 | 4 % |
| 4-Std.-Kerzen allein | 883 | 43.5 % | +0.248 | +219 | +10'970 | 1.42 | 4 % |
| 2-Std.-Kerzen allein | 1800 | 40.6 % | +0.157 | +282 | +14'112 | 1.25 | 6 % |
| 1-Std.-Kerzen allein | 3602 | 38.0 % | +0.069 | +247 | +12'449 | 1.10 | 9 % |
| alle zusammen | 6666 | 40.0 % | +0.133 | +885 | +44'351 | 1.21 | 9 % |

## Je Coin (Kosten 0 % und 0.15 %)

| Coin | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| BTC/USD, ohne | 2396 | 40.4 % | +0.206 | +494 | +24'777 | 1.35 | 5 % |
| BTC/USD, mit | 2396 | 40.3 % | +0.125 | +300 | +15'075 | 1.20 | 8 % |
| ETH/USD, ohne | 2539 | 40.2 % | +0.202 | +513 | +25'681 | 1.34 | 7 % |
| ETH/USD, mit | 2539 | 40.1 % | +0.138 | +350 | +17'522 | 1.22 | 8 % |
| SOL/USD, ohne | 1731 | 39.5 % | +0.182 | +314 | +15'720 | 1.30 | 10 % |
| SOL/USD, mit | 1731 | 39.5 % | +0.136 | +235 | +11'755 | 1.22 | 11 % |

## Je Richtung (Kosten 0 % und 0.15 %)

| Richtung | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| LONG, ohne | 3445 | 41.5 % | +0.244 | +841 | +42'057 | 1.42 | 8 % |
| LONG, mit | 3445 | 41.5 % | +0.162 | +557 | +27'883 | 1.26 | 11 % |
| SHORT, ohne | 3221 | 38.5 % | +0.150 | +482 | +24'120 | 1.24 | 24 % |
| SHORT, mit | 3221 | 38.4 % | +0.102 | +328 | +16'468 | 1.16 | 29 % |

## Je Jahr (Kosten 0 % und 0.15 %)

| Jahr | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| 2018, ohne | 444 | 47.5 % | +0.422 | +187 | +9'368 | 1.80 | 5 % |
| 2018, mit | 444 | 47.5 % | +0.359 | +159 | +7'971 | 1.64 | 8 % |
| 2019, ohne | 528 | 42.2 % | +0.266 | +141 | +7'026 | 1.46 | 7 % |
| 2019, mit | 528 | 42.2 % | +0.193 | +102 | +5'093 | 1.31 | 9 % |
| 2020, ohne | 724 | 41.9 % | +0.253 | +183 | +9'163 | 1.44 | 12 % |
| 2020, mit | 724 | 41.9 % | +0.175 | +127 | +6'336 | 1.28 | 16 % |
| 2021, ohne | 756 | 38.8 % | +0.161 | +122 | +6'092 | 1.26 | 12 % |
| 2021, mit | 756 | 38.8 % | +0.104 | +79 | +3'940 | 1.16 | 14 % |
| 2022, ohne | 734 | 39.5 % | +0.170 | +125 | +6'225 | 1.28 | 9 % |
| 2022, mit | 734 | 39.1 % | +0.113 | +83 | +4'159 | 1.18 | 12 % |
| 2023, ohne | 836 | 40.2 % | +0.205 | +171 | +8'607 | 1.35 | 10 % |
| 2023, mit | 836 | 40.1 % | +0.133 | +111 | +5'634 | 1.21 | 17 % |
| 2024, ohne | 879 | 38.8 % | +0.164 | +144 | +7'195 | 1.27 | 13 % |
| 2024, mit | 879 | 38.8 % | +0.101 | +88 | +4'418 | 1.16 | 18 % |
| 2025, ohne | 898 | 37.2 % | +0.111 | +99 | +4'967 | 1.18 | 16 % |
| 2025, mit | 898 | 37.2 % | +0.050 | +45 | +2'246 | 1.08 | 20 % |
| 2026, ohne | 867 | 39.2 % | +0.174 | +151 | +7'535 | 1.29 | 17 % |
| 2026, mit | 867 | 39.2 % | +0.105 | +91 | +4'555 | 1.16 | 22 % |

## Ist der Einstieg besser als Zufall? (ohne Kosten)

Zufällige Kerze im selben Jahr, gleicher Coin und gleiche Abstände, Richtung nach der EMA 200. Mittel aus je so vielen Trades.

| Einstieg | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| Bot | 6666 | 40.1 % | +0.198 | +1322 | +66'178 | 1.33 | 6 % |
| Zufall 1 | 6646 | 35.8 % | +0.068 | +455 | +22'725 | 1.11 | 20 % |
| Zufall 2 | 6655 | 36.4 % | +0.088 | +588 | +29'443 | 1.14 | 19 % |
| Zufall 3 | 6644 | 35.7 % | +0.066 | +439 | +21'877 | 1.10 | 21 % |
| Zufall 4 | 6646 | 35.8 % | +0.068 | +454 | +22'614 | 1.11 | 19 % |
| Zufall 5 | 6648 | 35.6 % | +0.063 | +418 | +20'859 | 1.10 | 21 % |

## Ausführung (ohne Kosten)

| Fall | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |
|---|---|---|---|---|---|---|---|
| wie der Bot rechnet | 6666 | 40.1 % | +0.198 | +1322 | +66'178 | 1.33 | 6 % |
| Einstieg von Hand 15 Min nach Meldung | 6642 | 40.0 % | +0.191 | +1268 | +63'566 | 1.32 | 7 % |

## Weitere Kennzahlen

| Kennzahl | ohne Kosten | mit 0.15 % |
|---|---|---|
| Sharpe | 2.11 | 1.43 |
| Sortino | 4.77 | 2.97 |
| Calmar | 2.73 | 1.56 |
| Ø Gewinn USD | +99 | +96 |
| Ø Verlust USD | -50 | -53 |
| Kosten USD | 0 | 21826 |
| Kosten in % der Brutto-Gewinne | 0 % | 8 % |
| Trades pro Tag | 2.04 | 2.04 |

Ziel erreicht: 2649, Stop erreicht: 3988, Zeit abgelaufen: 29. Haltedauer: in der Hälfte der Fälle höchstens 1.2 Tage, längste 45 Tage.  
Gleichzeitig offen: höchstens 12 Trades, zusammen 4.0 × Kontogrösse und 6.0 % Risiko.  
Bei 0 % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 50 USD.
