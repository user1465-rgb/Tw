"""Phase 4: alle Strategien x Zeitebenen x Einstellungen x Ausstiege rechnen und mit rollenden Fenstern pruefen."""
import concurrent.futures as cf
import os
import pickle
import sys

import numpy as np

import engine as E
import strategien as S

JAHRE = range(2021, 2027)
CACHE = os.path.join(E.ORDNER, "phase4.pkl")


def ts(j):
    return int(np.datetime64(f"{j}-01-01").astype("datetime64[s]").astype(int))


START = ts(2018)


def exits(name):
    return E.EXITS | (E.EXIT_MITTE if name == "Range" else {})


def job(a):
    """Alle Varianten fuer einen Coin und eine Strategie."""
    coin, name = a
    b, *fund = E.load(coin)
    fn, grid = (S.heute, [{}]) if name == "heute" else S.NEU[name]
    out = {}
    for h, max_h in S.ZEITEBENEN.items() if name != "heute" else {1: 72, 2: 72, 4: 72}.items():
        k = E.resample(b, h)
        for p in grid:
            sig = fn(k, **p)
            for ex, e in exits(name).items():
                r = E.trades(b, fund, sig, e, max_h)
                out[(name, h, tuple(p.items()), ex)] = r[r[:, 0] >= START]
    return coin, out


def alle(coins=E.KERN):
    """{Variante: {Coin: Trades}}"""
    erg = {}
    jobs = [(c, n) for n in ["heute", *S.NEU] for c in coins]
    with cf.ProcessPoolExecutor(os.cpu_count()) as ex:
        for coin, out in ex.map(job, jobs):
            for k, r in out.items():
                erg.setdefault(k, {})[coin] = r
    return erg


def pool(d, spot=False):
    r = np.concatenate([x for x in d.values()])
    if spot:
        r = r[r[:, 2] > 0]
    return r, E.netto(r, spot=spot)


def walk_forward(P, keys, jahre=JAHRE):
    """Je Testjahr die Variante mit dem besten t-Wert aus allen frueheren Jahren waehlen und nur im Testjahr zaehlen."""
    teile, wahl = [], []
    for j in jahre:
        best = max(keys, key=lambda k: E.t_wert(P[k][0][P[k][0][:, 1] < ts(j), 0], P[k][1][P[k][0][:, 1] < ts(j)]))
        r, x = P[best]
        m = (r[:, 0] >= ts(j)) & (r[:, 0] < ts(j + 1))
        teile.append((r[m], x[m]))
        wahl.append((j, best, m.sum(), x[m].mean() if m.any() else np.nan))
    return np.concatenate([a for a, _ in teile]), np.concatenate([b for _, b in teile]), wahl


def main():
    erg = alle()
    with open(CACHE, "wb") as f:
        pickle.dump(erg, f)
    P = {k: pool(d) for k, d in erg.items()}
    neu = [k for k in P if k[0] != "heute"]
    print("Varianten neu:", len(neu))
    print("\nWalk-Forward 2021-2026, netto Futures")
    for name in ["heute", *S.NEU]:
        keys = [k for k in P if k[0] == name]
        r, x, wahl = walk_forward(P, keys)
        s = E.kennzahlen(r, x)
        lo, hi = E.bootstrap(r[:, 0], x)
        dev = np.array([E.netto(P[k][0])[P[k][0][:, 0] < ts(2023)].mean() for k in keys])
        test = np.array([E.netto(P[k][0])[P[k][0][:, 0] >= ts(2023)].mean() for k in keys])
        print(f"{name:16s} n={s['n']:5d} Treffer {s['treffer']:.0f}% R={s['r']:+.3f} [{lo:+.3f},{hi:+.3f}] brutto {s['brutto']:+.3f} PF {s['pf']:.2f} DD {s['dd']:.0f}% "
              f"| Varianten im Plus dev {100 * (dev > 0).mean():.0f}% test {100 * (test > 0).mean():.0f}% beide {100 * ((dev > 0) & (test > 0)).mean():.0f}% Korr {np.corrcoef(dev, test)[0, 1]:+.2f}")
        for j, k, n, m in wahl:
            print("     ", j, k[1], dict(k[2]), k[3], n, f"{m:+.3f}")
    print("\nMittel je Zeitebene/Ausstieg ueber alle Einstellungen (dev | test)")
    for name in ["heute", *S.NEU]:
        for h in sorted({k[1] for k in P if k[0] == name}):
            z = []
            for ex in exits(name):
                q = [P[k] for k in P if k[0] == name and k[1] == h and k[3] == ex]
                a = np.mean([x[r[:, 0] < ts(2023)].mean() for r, x in q])
                b = np.mean([x[r[:, 0] >= ts(2023)].mean() for r, x in q])
                z.append(f"{ex.split()[0]}:{a:+.3f}|{b:+.3f}")
            print(f"{name:16s}{h}h  " + "  ".join(z))


if __name__ == "__main__":
    sys.exit(main())
