"""Phase 6: Score 0 bis 100. Gewichte lernt eine Ridge-Regression nur aus frueheren Jahren (alle 10 Coins), geprueft im jeweils naechsten Jahr.

Der Score ist der Rang der Vorhersage unter allen frueheren Trades, keine Gewinnwahrscheinlichkeit.
"""
import numpy as np

import engine as E
import phase5 as P5
from auswertung import ts

NICHT = ("phase", "volatilitaet", *P5.ORDERFLOW[1:], "BTC-Dominanz 7 Tage")


def berechne(r, x, M, strafe=300.0):
    """Score je Trade, ab 2021 und nur mit Wissen aus frueheren Jahren."""
    namen = [k for k in M if k not in NICHT]
    X = np.column_stack([M[k] for k in namen] + [M["volatilitaet"] == 1, M["phase"] == 4, M["phase"] == 5, np.isin(M["phase"], (0, 2))]).astype(float)
    namen += ["hohe Volatilität", "Phase E", "Phase H", "Phase A/C"]
    score = np.full(len(x), np.nan)
    gew = []
    for j in range(2021, 2027):
        tr, te = r[:, 1] < ts(j), (r[:, 0] >= ts(j)) & (r[:, 0] < ts(j + 1))
        med = np.nanmedian(X[tr], 0)
        Z = np.where(np.isfinite(X), X, med)
        lo, hi = np.percentile(Z[tr], (2, 98), axis=0)
        Z = np.clip(Z, lo, hi)
        Z = (Z - Z[tr].mean(0)) / np.maximum(Z[tr].std(0), 1e-9)
        y = np.clip(x, -2, 6)
        w = np.linalg.solve(Z[tr].T @ Z[tr] + strafe * np.eye(Z.shape[1]), Z[tr].T @ (y[tr] - y[tr].mean()))
        v = Z @ w
        score[te] = 100 * np.searchsorted(np.sort(v[tr]), v[te]) / tr.sum()
        gew.append(w)
    return score, namen, gew


def main():
    r, x, M, wer = P5.tabelle(E.KERN + E.GEGENPROBE)
    score, namen, gew = berechne(r, x, M)
    for s in (30.0, 300.0, 3000.0):
        sc = berechne(r, x, M, s)[0]
        m = np.isfinite(sc)
        print(f"alle 10 Coins, Strafe {s:g}, je Viertel:", [round(x[m & (sc >= a) & (sc < a + 25 + (a == 75))].mean(), 3) for a in (0, 25, 50, 75)],
              "oben gegen unten", np.round(P5.diff(r[m, 0], x[m], sc[m] >= 50), 3), "ab 25 gegen darunter", np.round(P5.diff(r[m, 0], x[m], sc[m] >= 25), 3))
    kern = np.isin(wer, E.KERN)
    for name, g in (("BTC/ETH/SOL", kern), ("7 andere", ~kern)):
        print(name)
        for a, b in ((0, 25), (25, 50), (50, 75), (75, 101)):
            m = g & (score >= a) & (score < b)
            s = E.kennzahlen(r[m], x[m])
            print(f"  Score {a}-{min(b, 100)}: n={s['n']} Treffer {s['treffer']:.0f}% R {s['r']:+.3f}", np.round(E.bootstrap(r[m, 0], x[m]), 2), f"DD {s['dd']:.0f}%")
        m = g & np.isfinite(score)
        print("  obere gegen untere Haelfte:", np.round(P5.diff(r[m, 0], x[m], score[m] >= 50), 3))
    print("Gewichte 2026:", {n: round(1000 * float(v)) for n, v in sorted(zip(namen, gew[-1]), key=lambda q: -abs(q[1]))[:10]})
    alt = np.isin(wer, [c for c in E.KERN + E.GEGENPROBE if c != "BTC"]) & (r[:, 2] > 0)
    for lab, a, b in (("2018-22", 0, ts(2023)), ("ab 2023", ts(2023), 9e9)):
        m = alt & (r[:, 0] >= a) & (r[:, 0] < b)
        q = M["BTC-Trend 4 Std."] < 0
        q3 = M["BTC-Rendite 24 Std."] < -0.03
        print("Alt-Long", lab, "BTC unter EMA200:", (m & q).sum(), round(x[m & q].mean(), 3), "sonst", round(x[m & ~q].mean(), 3), "| BTC -3% in 24h:", (m & q3).sum(), round(x[m & q3].mean(), 3))


if __name__ == "__main__":
    main()
