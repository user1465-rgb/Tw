# Daytrading-Regeln (27.12.2026)

Fabians Vorgaben: Trades von etwa 1 bis 6 Stunden (höchstens ein Tag), Einstieg auf 5- oder 15-Minuten-Kerzen mit Trendprüfung auf 1 und 4 Stunden,
nur klare Signale, realistische Ziele, Ziel immer weiter weg als der Stop (mindestens 1:1.5), höchstens 3 Trades gleichzeitig, vorerst rund um die Uhr,
Coins frei wählbar, Gebühren nicht berücksichtigen. Diese Vorgaben ersetzen alle früheren.

## Regeln

Long (Short umgekehrt), geprüft bei jedem Schluss einer 15-Minuten-Kerze:

1. Die Kerze schliesst über dem Hoch der letzten 20 Kerzen (5 Stunden), mit mindestens 3-mal so viel Volumen wie im Schnitt der letzten 24 Stunden.
2. Der Kurs steht über der EMA 50 auf 1 Stunde **und** auf 4 Stunden.
3. Der Coin ist in der letzten Stunde um mehr als 1.5 ATR (1 Stunde) gestiegen, **und Bitcoin ebenso** (an seiner eigenen ATR gemessen).
4. Der Markt war vorher ruhig: ATR (1 Stunde) kleiner als ihr Median der letzten 30 Tage.
5. Montag bis Freitag (UTC). Am Wochenende war der Vorteil im Test nahe null.

Stop 1.5 ATR (1 Stunde), Ziel 1.5-mal so weit, nach 12 Stunden Schluss. Coins BTC, ETH, SOL, LTC, ADA. Pause nach 3 Verlusten an einem Tag.

## Wie gesucht wurde

35 Einstiegsideen (Ausbruch, Rücksetzer, RSI, Bollinger, VWAP, EMA, Umkehr nach Fehlausbruch, Eröffnungsspannen USA/Europa, Kerzenmuster) mal
6 Trendfilter mal 12 Ausstiege, je auf 5- und 15-Minuten-Kerzen, 10 Coins, Binance. Ausgesucht wurde auf 2018 bis 2022, geprüft ab 2023.
Dazu ein lernendes Modell (LightGBM) mit rund 30 Merkmalen: Es war nicht besser als die einfachen Regeln.

- Klar am besten war der Schub mit viel Volumen in Trendrichtung. Rücksetzer im Trend, RSI, VWAP und Muster lagen fast bei null.
- 5-Minuten-Kerzen waren schlechter als 15-Minuten-Kerzen.
- Ohne gleichzeitigen Schub bei Bitcoin blieb fast kein Vorteil.

| Ohne Kosten | 2018 bis 2022 | ab 2023 |
|---|---|---|
| gewählte 5 Coins | +0.37 R, 57 % Treffer | +0.15 R, 47 % Treffer |
| 16 andere Coins, nie zum Suchen benutzt | +0.30 R, 53 % | +0.14 R, 47 % |

Gewinnschwelle bei 1:1.5 ist 40 % Treffer.

**Vorsicht:** Bitcoin- und Wochenend-Regel wurden zwar durch 2018 bis 2022 gestützt, die Zahlen ab 2023 waren dabei aber schon sichtbar.
Der wahre Vorteil ist darum eher kleiner. 2026 war fast null (+0.04 R).

## Weggelassen

- DOGE und BCH: wilde Ausschläge, im Suchzeitraum kaum oder kein Gewinn. XRP, LINK, AVAX: schwächer als die gewählten.
- Ziel 1:2: etwas mehr Gewinn pro Trade (+0.21 statt +0.15 R ab 2023), aber weiter weg und weniger Treffer (44 statt 47 %).
- Gebühren wurden bei der Auswahl nicht berücksichtigt (Vorgabe). Zur Einordnung vor echtem Geld: Schon 0.1 bis 0.15 % pro Trade zehren den Gewinn ab 2023 fast ganz auf.
