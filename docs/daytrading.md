# Daytrading-Regeln (27.12.2026)

Fabians Vorgaben: Trades von etwa 1 bis 6 Stunden (höchstens ein Tag), Einstieg auf 5- oder 15-Minuten-Kerzen mit Trendprüfung auf 1 und 4 Stunden,
nur klare Signale, realistische Ziele, Ziel immer weiter weg als der Stop (mindestens 1:1.5), höchstens 3 Trades gleichzeitig, vorerst rund um die Uhr,
nur BTC, ETH und SOL, Gebühren nicht berücksichtigen. Diese Vorgaben ersetzen alle früheren.

## Regeln

Long (Short umgekehrt), geprüft alle 5 Minuten:

1. Schub: Der Kurs steigt in 15 Minuten über das Hoch der 5 Stunden davor, mit mindestens 3-mal so viel Volumen wie im Schnitt der letzten 24 Stunden.
2. Der Kurs steht über der EMA 50 auf 1 Stunde **und** auf 4 Stunden.
3. Der Coin ist in der letzten Stunde um mehr als 1.5 ATR (1 Stunde) gestiegen, **und Bitcoin ebenso** (an seiner eigenen ATR gemessen).
4. Der Markt war vorher ruhig: ATR (1 Stunde) kleiner als ihr Median der letzten 30 Tage.
5. Montag bis Freitag (UTC). Am Wochenende war der Vorteil im Test nahe null.
6. Mindestens 2 von 6 Qualitätspunkten: sehr ruhiger Markt davor, viel Volumen in der ganzen Stunde, frischer Trend (tiefer ADX), Bitcoin besonders stark,
   Ethereum besonders stark, Platz bis zur nächsten runden Zahl. Herleitung und alle geprüften Faktoren: [`faktoren.md`](faktoren.md).

Stop 1.5 ATR (1 Stunde), Ziel doppelt so weit (1:2), nach 12 Stunden Schluss. Coins BTC, ETH, SOL (Vorgabe). Pause nach 3 Verlusten an einem Tag.

Die heutige Fassung stammt aus der Nachtschicht vom 27. auf den 28.12.2026: [`nachtschicht.md`](nachtschicht.md). Die Zahlen unten gehören zur ersten Fassung
(Prüfung alle 15 Minuten, 3 Punkte, Ziel 1:1.5).

## Wie gesucht wurde

35 Einstiegsideen (Ausbruch, Rücksetzer, RSI, Bollinger, VWAP, EMA, Umkehr nach Fehlausbruch, Eröffnungsspannen USA/Europa, Kerzenmuster) mal
6 Trendfilter mal 12 Ausstiege, je auf 5- und 15-Minuten-Kerzen, 10 Coins, Binance. Ausgesucht wurde auf 2018 bis 2022, geprüft ab 2023.
Dazu ein lernendes Modell (LightGBM) mit rund 30 Merkmalen: Es war nicht besser als die einfachen Regeln.

- Klar am besten war der Schub mit viel Volumen in Trendrichtung. Rücksetzer im Trend, RSI, VWAP und Muster lagen fast bei null.
- 5-Minuten-Kerzen waren schlechter als 15-Minuten-Kerzen.
- Ohne gleichzeitigen Schub bei Bitcoin blieb fast kein Vorteil.

| Ohne Kosten | 2018 bis 2022 | ab 2023 |
|---|---|---|
| BTC, ETH, SOL, Regeln 1 bis 5 | +0.37 R, 57 % Treffer | +0.17 R, 48 % Treffer |
| BTC, ETH, SOL, mit Qualitätspunkten | +0.42 R, 58 % | +0.24 R, 51 % |
| 16 andere Coins, nie zum Suchen benutzt, Regeln 1 bis 5 | +0.30 R, 53 % | +0.14 R, 47 % |

Gewinnschwelle bei 1:1.5 ist 40 % Treffer.

**Vorsicht:** Bitcoin- und Wochenend-Regel wurden zwar durch 2018 bis 2022 gestützt, die Zahlen ab 2023 waren dabei aber schon sichtbar.
Der wahre Vorteil ist darum eher kleiner. 2026 war das schwächste Jahr (+0.15 R mit Qualitätspunkten, +0.07 R ohne).
Wer 15 Minuten zu spät einsteigt, verliert etwa ein Viertel des Vorteils (+0.17 statt +0.24 R ab 2023).

Gegenprobe Coinbase 2022 bis 2026 (Kurse wie live): 781 Trades, 52 % Treffer, +0.28 R, jedes Jahr im Plus, 2026 nur +0.07 R.
Mehr in [`faktoren.md`](faktoren.md).

## Weggelassen

- Ziel 1:2: mehr Gewinn pro Trade, aber weiter weg und weniger Treffer, siehe [`faktoren.md`](faktoren.md).
- Gebühren wurden bei der Auswahl nicht berücksichtigt (Vorgabe). Zur Einordnung vor echtem Geld: 0.1 % pro Trade halbieren den Gewinn ab 2023 (+0.12 statt +0.24 R), 0.2 % zehren ihn auf.

## Entscheid vom 29.12.2026: etwas lockerer

Fabian wollte mehr Signale. Seither reichen 2 statt 4 von 6 Qualitätspunkten, alles andere ist gleich.
Binance Januar 2022 bis Dezember 2026, ohne Gebühren:

| | 4 Punkte (bis 29.12.) | **2 Punkte** | ohne Punkte, Volumen 2x |
|---|---|---|---|
| Signale pro Woche | 3.2 | **5.6** | 7.3 |
| Treffer | 49.5 % | **47.4 %** | 44.4 % |
| Gewinn pro Trade | +0.37 R | **+0.28 R** | +0.20 R |
| Gewinn zusammen | +308 R | **+399 R** | +383 R |
| grösster Rückgang | 13 R | **16 R** | 19 R |
| längste Verlustserie | 11 | **15** | 14 |
| Werktage mit Signal | 28 % | **45 %** | 55 % |

Gegenprobe Coinbase 2022 bis 2026 (Kurse wie live): 1341 statt 751 Trades, 46.9 statt 49.1 % Treffer, +353 statt +273 R, Rückgang 8 statt 6 %, jedes Jahr im Plus.
Die Zusatztrades bringen im Schnitt nur rund +0.15 R. Vor echtem Geld deshalb mit Gebühren nochmals prüfen.
Noch weiter lockern bringt keinen Gesamtgewinn mehr, in den letzten 6 Monaten blieb fast nichts übrig.
