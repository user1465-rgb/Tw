import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))
import risiko as R  # noqa: E402

LONG = dict(side="LONG", entry=100.0, sl=96.0)
SHORT = dict(side="SHORT", entry=100.0, sl=104.0)


class Risiko(unittest.TestCase):
    def test_groesse_aus_dem_risiko(self):
        p = R.pruefen(LONG, R.FUTURES, [], 10_000, 0.5)
        self.assertAlmostEqual(p["risk_usd"], 50)
        self.assertAlmostEqual(p["notional"], 1250)
        self.assertAlmostEqual(p["kosten_usd"], 1250 * 0.0015)

    def test_spot_nur_long_und_ohne_hebel(self):
        self.assertIn("grund", R.pruefen(SHORT, R.SPOT, [], 10_000, 0.5))
        self.assertEqual(R.pruefen(LONG, R.SPOT, [], 10_000, 0.5)["hebel"], 1)
        eng = dict(LONG, sl=99.8)
        self.assertEqual(R.pruefen(eng, R.SPOT, [], 10_000, 1.0)["notional"], 10_000)

    def test_spot_nie_mehr_als_das_konto(self):
        voll = [dict(side="LONG", notional=9_900)]
        self.assertIn("grund", R.pruefen(LONG, R.SPOT, voll, 10_000, 0.5))

    def test_grenze_je_richtung(self):
        offen = [dict(side="LONG", notional=100)] * R.MAX_JE_RICHTUNG
        self.assertIn("grund", R.pruefen(LONG, R.FUTURES, offen, 10_000, 0.5))
        self.assertNotIn("grund", R.pruefen(SHORT, R.FUTURES, offen, 10_000, 0.5))

    def test_stop_ist_pflicht(self):
        self.assertIn("grund", R.pruefen(dict(LONG, sl=100.0), R.FUTURES, [], 10_000, 0.5))
        self.assertIn("grund", R.pruefen(dict(SHORT, sl=96.0), R.FUTURES, [], 10_000, 0.5))

    def test_liquidation_liegt_hinter_dem_stop(self):
        for stop in (0.5, 4, 10, 20, 40):
            h = R.hebel(dict(entry=100.0, sl=100.0 - stop), R.FUTURES)
            self.assertLessEqual(h, 5)
            if h > 1:
                self.assertGreaterEqual(1 / h - R.ERHALTUNG, 2 * stop / 100)


if __name__ == "__main__":
    unittest.main()
