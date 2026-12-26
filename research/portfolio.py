"""Phase 7 und 8: Regeln fuer das ganze Konto (Gesamtrisiko, gleiche Richtung, Coin-Auswahl) fuer die Trendfolge."""
import numpy as np

import engine as E
import phase5 as P5
import score as SC
from auswertung import ts


def auswahl(r, wer, rang, je_coin=2, richtung=99, gesamt=99, erlaubt=None):
    """Trades in Zeitfolge annehmen, solange die Grenzen halten. Bei gleichzeitigen Signalen gewinnt der hoehere Rang."""
    offen, nimm = [], np.zeros(len(r), bool)
    for i in np.lexsort((-np.nan_to_num(rang, nan=50), r[:, 0])):
        if erlaubt is not None and not erlaubt[i]:
            continue
        offen = [k for k in offen if r[k, 1] > r[i, 0]]
        if len(offen) >= gesamt or sum(r[k, 2] == r[i, 2] for k in offen) >= richtung or sum(wer[k] == wer[i] for k in offen) >= je_coin:
            continue
        offen.append(i)
        nimm[i] = True
    return nimm


def zeile(name, r, x, m, von, bis, risiko=1.0):
    """Rueckgang und Jahresertrag bei 'risiko' % des Kontos je Trade."""
    q = m & (r[:, 0] >= von) & (r[:, 0] < bis)
    s = E.kennzahlen(r[q], x[q], risiko / 100)
    lo, hi = E.bootstrap(r[q, 0], x[q])
    jahre = (min(bis, r[:, 0].max()) - von) / 86400 / 365.25
    tag = np.floor(r[q, 1] / 86400)
    schlecht = min(x[q][tag == t].sum() for t in np.unique(tag)) * risiko
    return f"| {name} | {s['n'] / jahre:.0f} | {s['treffer']:.0f} % | {s['r']:+.3f} ({lo:+.2f} bis {hi:+.2f}) | {x[q].sum() * risiko / jahre:+.0f} % | {s['dd']:.0f} % | {s['calmar']:.2f} | {s['sharpe']:.2f} | {schlecht:.1f} % |"


def main():
    r, x, M, wer = P5.tabelle(E.KERN + E.GEGENPROBE)
    sc = SC.berechne(r, x, M)[0]
    kern = np.isin(wer, E.KERN)
    alle = np.ones(len(r), bool)
    leer = np.full(len(r), np.nan)
    gut = ~(sc < 25)
    F = [("BTC/ETH/SOL ohne Grenze", kern, leer, {}), ("je Coin 1 Trade", kern, leer, dict(je_coin=1)),
         ("höchstens 3 in eine Richtung", kern, leer, dict(richtung=3)), ("höchstens 4 in eine Richtung", kern, leer, dict(richtung=4)),
         ("höchstens 2 in eine Richtung", kern, leer, dict(richtung=2)),
         ("nur Score ab 25", kern & gut, sc, {}),
         ("10 Coins ohne Grenze", alle, leer, {}), ("10 Coins, höchstens 4 je Richtung", alle, leer, dict(richtung=4)),
         ("10 Coins, höchstens 4 je Richtung, bester Score", alle, sc, dict(richtung=4)),
         ("10 Coins, Score ab 25, höchstens 4 je Richtung", gut, sc, dict(richtung=4)),
         ("10 Coins, Score ab 50, höchstens 4 je Richtung", ~(sc < 50), sc, dict(richtung=4)),
         ("10 Coins, nach Relativer Stärke, höchstens 4 je Richtung", alle, M["Relative Stärke 30 Tage"], dict(richtung=4)),
         ("10 Coins, nach Volumen-Schub, höchstens 4 je Richtung", alle, M["Volumen"], dict(richtung=4))]
    for t, a, b in (("2018-2022", 2018, 2023), ("ab 2023", 2023, 2100)):
        print(f"\n### {t}\n\n| Regel | Trades/Jahr | Treffer | Ø R | Ertrag/Jahr bei 1 % | Rückgang | Calmar | Sharpe | schlimmster Tag |\n" + "|---" * 9 + "|")
        for n, e, rang, k in F:
            print(zeile(n, r, x, auswahl(r, wer, rang, erlaubt=e, **k), ts(a), ts(b)))
    ex = auswahl(r, wer, leer, erlaubt=kern)
    for ri in (0.25, 0.5):
        print(zeile(f"Risiko {ri} %", r, x, ex, ts(2023), ts(2100), ri))


if __name__ == "__main__":
    main()
