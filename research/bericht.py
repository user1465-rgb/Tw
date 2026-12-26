"""Phase 4, zweiter Teil: das Trendfolge-Modell mit nachgezogenem Stop genau pruefen. Schreibt research/ergebnis_phase4.md."""
import concurrent.futures as cf
import os
from itertools import product

import numpy as np

import auswertung as A
import engine as E
import indikatoren as I
import strategien as S

T0, T1, T2 = A.ts(2018), A.ts(2023), A.ts(2100)
KANDIDAT = dict(stunden=(4, 6), n=20, sl=2.0, trail=4.0)      # Mitte des stabilen Bereichs, nicht der beste Wert
N, SL, TRAIL = (10, 20, 40, 55, 80), (1.5, 2.0, 3.0), (2.0, 3.0, 4.0, 5.0)
F3 = (2, 0, 0, 3, 0, 0, 0)


def trail(sl, tr):
    return (sl, 0, 0, tr, 0, 0, 0)


def zufall(k, richtung, seed):
    """Zufaellige Einstiege; 'trend' = nur auf der Seite der EMA 200, 'blind' = Muenzwurf."""
    rng = np.random.default_rng(seed)
    e = I.ema(k.c, 200)
    s = np.where(k.c > e, 1, -1) if richtung == "trend" else rng.choice([1, -1], len(k.c))
    i = np.flatnonzero((rng.random(len(k.c)) < 0.06) & np.isfinite(e))
    return dict(zeit=k.ende[i], side=s[i], atr=I.atr(k)[i])


def job(coin):
    b, *fund = E.load(coin)
    out = {}

    def lauf(key, sig, ex, h, max_h=None, takt=None, **q):
        r = E.trades(b, fund, sig, ex, max_h or 72 * h, takt=h * 3600 if takt is None else takt, **q)
        out[key] = r[r[:, 0] >= T0]

    for h in (1, 2, 4):
        lauf(("heute", h), S.heute(E.resample(b, h)), E.EXITS["heute 2:1"], h, 72, 0)
    for h in (2, 4, 6, 12):
        k = E.resample(b, h)
        for n in N:
            sig = S.heute(k, n)
            for sl, tr in product(SL, TRAIL):
                lauf(("trend", h, n, sl, tr), sig, trail(sl, tr), h)
        if h in KANDIDAT["stunden"]:
            sig, ex = S.heute(k, KANDIDAT["n"]), trail(KANDIDAT["sl"], KANDIDAT["trail"])
            for w in (15, 60):
                lauf(("spaet", w, h), sig, ex, h, warten=w * 60)
            lauf(("hand", h), sig, ex, h, warten=900, von_hand=True)
        for name, (fn, grid) in S.NEU.items():
            for p in grid:
                lauf(("neu", name, h, str(p)), fn(k, **p), F3, h)
        for art in ("trend", "blind"):
            for s in range(20):
                lauf(("zufall", art, h, s), zufall(k, art, s), F3, h)
    return coin, out


def main():
    with cf.ProcessPoolExecutor(os.cpu_count()) as ex:
        R = dict(ex.map(job, E.KERN + E.GEGENPROBE))
    keys = list(R["BTC"])

    def hol(ks, coins=E.KERN, a=T0, b=T2, **q):
        r = np.concatenate([R[c][k] for c in coins for k in ks])
        r = r[(r[:, 0] >= a) & (r[:, 0] < b)]
        if q.get("spot"):
            r = r[r[:, 2] > 0]
        return r, E.netto(r, **q)

    def zelle(ks, coins=E.KERN, a=T0, b=T2, **q):
        r, x = hol(ks, coins, a, b, **q)
        lo, hi = E.bootstrap(r[:, 0], x)
        return f"{x.mean():+.3f} ({lo:+.2f} bis {hi:+.2f})"

    def zeile(name, ks, coins=E.KERN, a=T0, b=T2, **q):
        r, x = hol(ks, coins, a, b, **q)
        s = E.kennzahlen(r, x)
        lo, hi = E.bootstrap(r[:, 0], x)
        dd = "Konto leer" if s["dd"] >= 100 else f"{s['dd']:.0f} %"
        return (f"| {name} | {s['n']} | {s['treffer']:.0f} % | {s['r']:+.3f} | {lo:+.2f} bis {hi:+.2f} | {s['summe']:+.0f} | {s['pf']:.2f} | {dd} | "
                f"{s['sharpe']:.2f} | {s['sortino']:.2f} | {s['calmar']:.2f} | {s['gewinn']:+.2f} / {s['verlust']:+.2f} |")

    kopf = "| {} | Trades | Treffer | Ø R | 95 %-Bereich | Summe R | PF | Rückgang | Sharpe | Sortino | Calmar | Ø Gewinn / Verlust |\n" + "|---" * 12 + "|"
    alt = [("heute", h) for h in (1, 2, 4)]
    neu = [("trend", h, KANDIDAT["n"], KANDIDAT["sl"], KANDIDAT["trail"]) for h in KANDIDAT["stunden"]]
    L = ["# Phase 4: alte und neue Strategien nach Kosten", "",
         f"BTC, ETH, SOL ab 2018 (Binance), Futures {E.C.KOSTEN_FUTURES:.2f} % pro Trade plus echtes Funding. R = Risiko eines Trades. "
         "Rückgang = Konto mit 1 % Risiko pro Trade, ohne Zinseszins. Eine Tagesbremse ist hier nicht eingerechnet.", "",
         "## Vergleich", "", kopf.format("Strategie")]
    for name, a, b in (("2018–2022", T0, T1), ("ab 2023", T1, T2)):
        L += [zeile(f"heute, {name}", alt, a=a, b=b), zeile(f"Trendfolge 4+6 Std., {name}", neu, a=a, b=b)]
    L += [zeile("Trendfolge nur 4 Std., ab 2023", neu[:1], a=T1), zeile("Trendfolge nur 6 Std., ab 2023", neu[1:], a=T1)]

    L += ["", "## Trendfolge genauer (ab 2023)", "", kopf.format("Fall")]
    L += [zeile("7 andere Coins", neu, E.GEGENPROBE, a=T1),
          zeile("7 andere Coins, 2018–2022", neu, E.GEGENPROBE, b=T1),
          zeile("Einstieg 15 Min später", [("spaet", 15, h) for h in KANDIDAT["stunden"]], a=T1),
          zeile("Einstieg 60 Min später", [("spaet", 60, h) for h in KANDIDAT["stunden"]], a=T1),
          zeile("von Hand: 15 Min später, nachts kein Nachziehen", [("hand", h) for h in KANDIDAT["stunden"]], a=T1),
          zeile("Kosten 0.30 %", neu, a=T1, kosten=0.30),
          zeile(f"Spot, nur Long, {E.C.KOSTEN_SPOT:.1f} %", neu, a=T1, spot=True),
          zeile("Spot, nur Long, 2018–2022", neu, b=T1, spot=True)]
    r, x = hol(neu)
    L += ["", kopf.format("Gruppe (2018–2026)")]
    for name, m in [("Long", r[:, 2] > 0), ("Short", r[:, 2] < 0)]:
        s = E.kennzahlen(r[m], x[m])
        lo, hi = E.bootstrap(r[m, 0], x[m])
        L.append(f"| {name} | {s['n']} | {s['treffer']:.0f} % | {s['r']:+.3f} | {lo:+.2f} bis {hi:+.2f} | {s['summe']:+.0f} | {s['pf']:.2f} | {s['dd']:.0f} % | {s['sharpe']:.2f} | {s['sortino']:.2f} | {s['calmar']:.2f} | {s['gewinn']:+.2f} / {s['verlust']:+.2f} |")
    L += [zeile(c, neu, (c,)) for c in E.KERN]
    j = E.jahr(r[:, 0].astype(int))
    ra, xa = hol(alt)
    ja = E.jahr(ra[:, 0].astype(int))
    L += ["", "| Jahr | Trendfolge Summe R | heute Summe R |", "|---|---|---|"]
    L += [f"| {y} | {x[j == y].sum():+.0f} | {xa[ja == y].sum():+.0f} |" for y in np.unique(j)]
    std = (r[:, 1] - r[:, 0]) / 3600
    m = r[:, 0] >= T1
    ev = np.sort(np.concatenate([r[:, 0] * 2 + 1, r[:, 1] * 2]))
    offen = np.cumsum(np.where(ev % 2 == 1, 1, -1)).max()
    o = np.sort(x[m])[::-1]
    serie = best = 0
    for v in x[np.argsort(r[:, 1])]:
        serie = serie + 1 if v <= 0 else 0
        best = max(best, serie)
    L += ["", f"Ab 2023: {m.sum() / ((r[m, 0].max() - T1) / 604800):.1f} Trades pro Woche, Haltedauer im Mittel (Median) {np.median(std[m]):.0f} Std. "
          f"Höchstens {offen} Trades gleichzeitig. Längste Verlustserie {best}. "
          f"Die besten 5 % der Trades bringen {100 * o[:len(o) // 20].sum() / o.sum():.0f} % des Gewinns.", ""]

    L += ["## Wie empfindlich ist das Modell? (Ø R, 2018–2022 / ab 2023)", "",
          "Mittel über alle Ausbruchslängen und Stops. Eine Zeile zeigt, ob der Vorteil auch bei Nachbarwerten bleibt.", "",
          "| Zeitebene | " + " | ".join(f"Trail {t:g} ATR" for t in TRAIL) + " | Einstellungen im Plus |", "|---" * 6 + "|"]
    for h in (2, 4, 6, 12):
        z = [[hol([("trend", h, n, sl, t) for n in N for sl in SL], a=a, b=b)[1].mean() for a, b in ((T0, T1), (T1, T2))] for t in TRAIL]
        plus = [sum(hol([k], a=a, b=b)[1].mean() > 0 for k in keys if k[:2] == ("trend", h)) for a, b in ((T0, T1), (T1, T2))]
        L.append(f"| {h} Std. | " + " | ".join(f"{p:+.2f} / {q:+.2f}" for p, q in z) + f" | {plus[0]} / {plus[1]} von {len(N) * len(SL) * len(TRAIL)} |")

    P = {k: hol([k]) for k in keys if k[0] == "trend"}
    r, x, wahl = A.walk_forward(P, list(P))
    lo, hi = E.bootstrap(r[:, 0], x)
    L += ["", f"**Walk-Forward:** Jedes Jahr ab 2021 wird die Einstellung mit dem besten Wert der Vorjahre gewählt ({len(P)} Einstellungen) und nur im neuen Jahr gezählt: "
          f"{len(x)} Trades, {x.mean():+.3f} R ({lo:+.2f} bis {hi:+.2f}).", "",
          "| Jahr | gewählt (Std., Kerzen, Stop, Trail) | Trades | Ø R |", "|---|---|---|---|"]
    L += [f"| {j} | {k[1]}, {k[2]}, {k[3]:g}, {k[4]:g} | {n} | {m:+.3f} |" for j, k, n, m in wahl]

    L += ["", "## Alle Einstiege mit demselben Ausstieg (Stop 2 ATR, Trail 3 ATR)", "",
          "Mittel über alle Einstellungen einer Strategie, also ohne Auswahl der besten.", "",
          "| Einstieg | Zeitebene | 2018–2022 | ab 2023 | 7 andere Coins ab 2023 |", "|---|---|---|---|---|"]
    gruppen = [("Ausbruch (Donchian)", lambda h: [("trend", h, n, 2.0, 3.0) for n in N])]
    gruppen += [(n, lambda h, n=n: [k for k in keys if k[:3] == ("neu", n, h)]) for n in S.NEU]
    gruppen += [("Zufall in Trendrichtung", lambda h: [k for k in keys if k[:3] == ("zufall", "trend", h)]),
                ("Zufall blind", lambda h: [k for k in keys if k[:3] == ("zufall", "blind", h)])]
    for name, f in gruppen:
        for h in (4, 6):
            L.append(f"| {name} | {h} Std. | {zelle(f(h), b=T1)} | {zelle(f(h), a=T1)} | {zelle(f(h), E.GEGENPROBE, a=T1)} |")

    L += ["", "## Direkt einsteigen oder auf den Retest warten? (4 und 6 Std.)", "", "| Einstieg | Filter | 2018–2022 | ab 2023 |", "|---|---|---|---|"]
    for fi in ("keiner", "volumen", "squeeze"):
        for e, t in (("schluss", "sofort beim Schluss"), ("retest", "nach Retest")):
            ks = [k for k in keys if k[:2] == ("neu", "Breakout/Retest") and k[2] in (4, 6) and f"'einstieg': '{e}'" in k[3] and f"'filter': '{fi}'" in k[3]]
            L.append(f"| {t} | {fi} | {zelle(ks, b=T1)} | {zelle(ks, a=T1)} |")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ergebnis_phase4.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
