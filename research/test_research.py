"""Tests fuer das Forschungssystem. Aufruf: python -m unittest discover research"""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E  # noqa: E402
import strategien as S  # noqa: E402
import swing as SW  # noqa: E402


def kurse(n=96 * 200, seed=3, sek=900):
    g = np.random.default_rng(seed)
    p = 100 * np.exp(np.cumsum(g.normal(0, 0.002, (n, 4)) + np.repeat(g.normal(0, 0.0002, n // 200 + 1), 200)[:n, None], axis=None)).reshape(n, 4)
    o = np.r_[100, p[:-1, 3]]
    a = np.c_[o, p]
    v = g.gamma(2, 1, n)
    return E.Bars(np.arange(n) * sek + 1_699_200_000, o, a.max(1), a.min(1), p[:, 3], v, v * g.random(n), sek)


def kopf(b, n):
    return E.Bars(*(getattr(b, k)[:n] for k in "tohlcvb"), b.sek)


class KeineZukunft(unittest.TestCase):
    def test_swing_strategien_kennen_die_zukunft_nicht(self):
        ganz = E.resample(kurse(), 1)
        n = len(ganz.t) - 700
        teil = kopf(ganz, n)
        for name, (fn, gitter) in SW.STRATEGIEN.items():
            for p in gitter:
                for x, y in zip(fn(ganz, **p), fn(teil, **p)):
                    self.assertTrue(np.array_equal(np.nan_to_num(x[:n]).astype(bool), np.nan_to_num(y).astype(bool)), (name, p))

    def test_signale_aendern_sich_nicht_durch_spaetere_kerzen(self):
        ganz = E.resample(kurse(), 1)
        teil = kopf(ganz, len(ganz.t) - 700)
        zahl = 0
        for name, (fn, grid) in (S.NEU | {"heute": (S.heute, [{}])}).items():
            for p in grid:
                a, b = fn(ganz, **p), fn(teil, **p)
                m = a["zeit"] <= teil.ende[-1]
                zahl += m.sum()
                for k in b:
                    np.testing.assert_array_equal(a[k][m], b[k], err_msg=f"{name} {p} {k}")
        self.assertGreater(zahl, 1000)

    def test_nur_fertige_kerzen(self):
        b = kopf(kurse(96), 23)                      # 5 Std. 45 Min.
        self.assertEqual(len(E.resample(b, 1).t), 5)
        self.assertEqual(len(E.resample(b, 4).t), 1)
        h4 = E.resample(kurse(96), 4)
        self.assertEqual(E.last_closed(h4, h4.t[2] + 100), 1)


class Ausstieg(unittest.TestCase):
    def lauf(self, kerzen, ex, side=1, takt=0, max_h=72):
        """Einstieg bei 100, ATR 1. kerzen: (o, h, l, c)."""
        a = np.array(kerzen, float)
        n = len(a)
        b = E.Bars(np.arange(n) * 900, *a.T, np.ones(n), np.ones(n), 900)
        sig = dict(zeit=np.array([0]), side=np.array([side]), atr=np.array([1.0]))
        return E.trades(b, (np.array([0]), np.array([0.0])), sig, ex, max_h, ruhe=False, takt=takt)[0]

    def test_stop_vor_ziel(self):
        self.assertEqual(self.lauf([(100, 105, 95, 100)] * 2, (1, 1.5, 0, 0, 0, 0, 0))[E.SP["brutto"]], -1)

    def test_kurssprung_ueber_den_stop(self):
        r = self.lauf([(100, 100, 100, 100), (97, 97, 97, 97)], (1, 1.5, 0, 0, 0, 0, 0))
        self.assertEqual(r[E.SP["brutto"]], -3)

    def test_teilgewinn_dann_einstieg(self):
        r = self.lauf([(100, 101.2, 100, 101), (101, 101, 99, 99)], (1, 0, 1, 0, 0, 0, 0))
        self.assertAlmostEqual(r[E.SP["brutto"]], 0.5)

    def test_nachgezogener_stop_gilt_erst_ab_der_naechsten_kerze(self):
        # Hoch 110 und Tief 100 in derselben Kerze: der Stop bei 107 greift erst danach
        r = self.lauf([(100, 110, 100, 109), (109, 109, 106, 106)], (2, 0, 0, 3, 0, 0, 0))
        self.assertAlmostEqual(r[E.SP["exit"]], 107)
        self.assertEqual(r[E.SP["ende"]], 1800)

    def test_stop_nur_beim_kerzenschluss_der_zeitebene_nachziehen(self):
        k = [(100, 110, 100, 109), (109, 109, 106, 108), (108, 108, 108, 108), (108, 108, 108, 108), (108, 108, 105, 105)]
        r = self.lauf(k, (2, 0, 0, 3, 0, 0, 0), takt=3600)
        self.assertEqual((r[E.SP["exit"]], r[E.SP["ende"]]), (107, 4500))

    def test_short_gespiegelt(self):
        r = self.lauf([(100, 100, 90, 91), (91, 94, 91, 94)], (2, 0, 0, 3, 0, 0, 0), side=-1)
        self.assertAlmostEqual(r[E.SP["exit"]], 93)


if __name__ == "__main__":
    unittest.main()
