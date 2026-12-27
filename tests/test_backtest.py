"""Tests fuer Handelsregeln und Backtest. Aufruf: python -m unittest discover tests

Kurse sind kuenstlich erzeugt, es braucht kein Internet.
"""
import bisect
import contextlib
import io
import json
import os
import random
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))
import backtest  # noqa: E402
import config as C  # noqa: E402
import data  # noqa: E402
import journal  # noqa: E402
import loop  # noqa: E402
import run  # noqa: E402
import strategy  # noqa: E402
import trade  # noqa: E402

START = 1_750_000_000 // 86400 * 86400


def candles(n, seed, price=100.0, vol=0.004):
    rnd = random.Random(seed)
    out, c, drift = [], price, 0.0
    for i in range(n):
        if i % 400 == 0:
            drift = rnd.uniform(-1, 1) * vol * 0.15
        if i % 32 == 0:
            menge = rnd.choice((1, 1, 1, 6))              # manche 8 Stunden mit viel Volumen
        o = c
        path = [o]
        for _ in range(4):
            path.append(path[-1] * (1 + drift / 4 + rnd.gauss(0, vol / 2)))
        c = path[-1]
        out.append(dict(t=START + i * 900, o=o, h=max(path), l=min(path), c=c, v=menge * rnd.uniform(0.5, 1.5)))
    return out


def replay(markets, start, end):
    """Laesst den echten run.main() alle 15 Minuten mit gestellter Uhr laufen und sammelt die Trades."""
    bars = {(C.CRYPTO[m], 900): b for m, b in markets.items()}
    bars |= {(C.CRYPTO[m], 3600): data.resample(b, "crypto", 60) for m, b in markets.items()}
    bars |= {(C.CRYPTO[m], 86400): strategy.group_hours(data.resample(b, "crypto", 60), 24) for m, b in markets.items()}
    times = {k: [x["t"] for x in v] for k, v in bars.items()}
    now, out = [0], []

    def coinbase(prod, days=None, pages=3, gran=900):
        i = bisect.bisect_right(times[prod, gran], now[0] - gran)
        return bars[prod, gran][max(0, i - 300 * pages):i]

    echt_add = journal.add

    def add(name, kind, a, res):
        out.append((name, a["side"], a["ft"] + 900, round(a["entry"], 6), res["reason"], round(res["price"], 2), res["t"] + 900))
        echt_add(name, kind, a, res)

    with tempfile.TemporaryDirectory() as d, contextlib.ExitStack() as st, contextlib.redirect_stdout(io.StringIO()):
        for obj, attr, neu in (
                (run, "STATE", d + "/state.json"), (journal, "PATH", d + "/trades.csv"), (run.time, "time", lambda: now[0]),
                (data, "coinbase", coinbase), (run, "send", lambda t: None), (journal, "add", add),
                (journal, "weekly_report", lambda n: ""), (run.news, "refresh", lambda s: None),
                (run.orderflow, "fetch", lambda s: None)):
            st.enter_context(mock.patch.object(obj, attr, neu))
        for t in range(start, end + 1, 900):
            now[0] = t + 45
            run.main()
    return out


class GleichWieLive(unittest.TestCase):
    def test_backtest_macht_dieselben_trades_wie_run_main(self):
        tage = 300                          # Vorlauf wie live (EMA 200), dann 70 Tage Ablauf
        markets = {m: candles(96 * tage, i + 3, p) for i, (m, p) in enumerate((("BTC/USD", 50000), ("ETH/USD", 1600), ("SOL/USD", 60)))}
        start, end = START + 229 * 86400 + 6 * 3600, START + (tage - 1) * 86400
        live = replay(markets, start, end)
        bt = [(t["coin"] + run.LABEL[t["platz"]], t["side"], t["gemeldet"], round(t["entry"], 6), t["reason"], round(t["exit"], 2), t["ende"])
              for t in backtest.simulate(markets, start=start, end=end) if t["ende"] <= end]
        self.assertGreater(len(live), 60)
        self.assertEqual(sorted(live), sorted(bt))


class Regeln(unittest.TestCase):
    def test_signale_kennen_die_zukunft_nicht(self):
        bars = data.resample(candles(96 * 330, 7), "crypto", 60)
        ganz = strategy.swing(strategy.group_hours(bars, 8), 8)
        teil = strategy.swing(strategy.group_hours(bars[:-800], 8), 8)
        self.assertEqual(ganz[:len(teil)], teil)
        self.assertTrue(any(teil))

    def test_signal_braucht_ausbruch_trend_und_volumen(self):
        bars = [dict(t=i * 28800, o=100 + i, h=100.5 + i, l=99.5 + i, c=100 + i, v=10.0) for i in range(260)]
        self.assertFalse(any(strategy.swing(bars, 8)))          # neue Hochs, aber normales Volumen
        bars[-1]["v"] = 25.0
        s = strategy.swing(bars, 8)[-1]
        self.assertEqual((s["side"], s["volumen"], s["close_t"]), ("LONG", 2.5, 260 * 28800))
        bars[-1]["c"] = 358.5                                    # kein Schluss ueber dem alten Hoch
        self.assertIsNone(strategy.swing(bars, 8)[-1])

    def test_ziel_ist_doppelt_so_weit_wie_der_stop(self):
        for side, g in (("LONG", 1), ("SHORT", -1)):
            t = strategy.swing_trade(dict(side=side, atr=4.0), 200.0, 0)
            self.assertEqual((t["sl"], t["tp"]), (200 - 10 * g, 200 + 20 * g))

    def test_termine(self):
        ts = lambda *a: int(datetime(*a, tzinfo=timezone.utc).timestamp())  # noqa: E731
        nacht = ts(2026, 1, 15)                                   # 01:00 Zuerich: Meldung um 07:00 = 06:00 UTC
        self.assertEqual(trade.swing_termin(nacht), nacht + 6 * 3600)
        self.assertEqual(trade.swing_termin(ts(2026, 7, 15)), ts(2026, 7, 15, 5))
        self.assertEqual(trade.swing_faellig(nacht + 6 * 3600 + 45, (24, 12, 8)), (nacht + 6 * 3600, [(24, nacht), (12, nacht), (8, nacht)]))
        self.assertEqual(trade.swing_faellig(nacht + 8 * 3600 + 45, (24, 12, 8)), (nacht + 8 * 3600, [(8, nacht + 8 * 3600)]))
        self.assertEqual(trade.swing_faellig(nacht + 16 * 3600 + 45 + 4 * 3600, (24, 12, 8)), None)
        self.assertEqual(trade.swing_faellig(nacht + 6 * 3600 + 45, (4,)), (nacht + 6 * 3600, [(4, nacht + 4 * 3600), (4, nacht)]))      # neueste zuerst

    def test_unfertige_kerzen_zaehlen_nicht(self):
        h1 = data.resample(candles(96, 3), "crypto", 60)
        self.assertEqual(len(strategy.group_hours(h1[:7], 4)), 1)

    def _sig(self, side="LONG"):
        g = 1 if side == "LONG" else -1
        return dict(side=side, entry=100.0, sl=100.0 - 2 * g, tp=100.0 + g, risk=2.0, t=0, max_h=72)

    def _bar(self, t, h, l, c=100.0):
        return dict(t=t, o=100.0, h=h, l=l, c=c, v=1)

    def test_stop_zaehlt_vor_ziel_in_derselben_kerze(self):
        for side in ("LONG", "SHORT"):
            r = trade.follow([self._bar(900, 103, 97)], self._sig(side), "crypto")
            self.assertEqual((r["reason"], r["r"]), ("SL", -1.0))

    def test_ziel_und_zeitablauf(self):
        r = trade.follow([self._bar(900, 101.5, 99)], self._sig(), "crypto")
        self.assertEqual((r["reason"], r["r"]), ("TP", 0.5))
        r = trade.follow([self._bar(900 * i, 100.5, 99.5, 100.4) for i in range(1, 400)], self._sig(), "crypto")
        self.assertEqual((r["reason"], r["t"]), ("ZEIT", 900 * 288))

    def test_zeitlimit_zaehlt_stunden_auch_mit_datenluecke(self):
        bars = [self._bar(900 * i, 100.5, 99.5, 100.4) for i in range(1, 400) if not 50 < i < 150]
        self.assertEqual(trade.follow(bars, self._sig(), "crypto")["t"], 900 * 288)

    def test_ruhezeit_im_winter_und_sommer(self):
        ts = lambda *a: datetime(*a, tzinfo=timezone.utc).timestamp()  # noqa: E731
        self.assertFalse(trade.is_quiet(ts(2026, 1, 15, 20, 30)))   # 21:30 Zuerich
        self.assertTrue(trade.is_quiet(ts(2026, 1, 15, 20, 45)))    # 21:45
        self.assertTrue(trade.is_quiet(ts(2026, 7, 15, 19, 45)))    # 21:45 Sommerzeit
        self.assertFalse(trade.is_quiet(ts(2026, 7, 15, 5, 0)))     # 07:00

    def test_position_hoechstens_kontogroesse(self):
        p = trade.position(dict(entry=100.0, risk=0.25))
        self.assertEqual((p["notional"], p["risk_usd"], p["capped"]), (10_000, 25.0, True))


class Zuverlaessigkeit(unittest.TestCase):
    """Was passiert, wenn Telegram oder die Kurse ausfallen."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        for obj, attr, neu in ((run, "STATE", d.name + "/state.json"), (journal, "PATH", d.name + "/trades.csv"),
                               (run.time, "time", lambda: self.now), (run.news, "refresh", lambda s: None),
                               (run.orderflow, "fetch", lambda s: None), (run, "send", self.send), (run, "fetch", self.fetch)):
            p = mock.patch.object(obj, attr, neu)
            p.start()
            self.addCleanup(p.stop)
        self.now = int(datetime(2026, 1, 15, 12, 0, 45, tzinfo=timezone.utc).timestamp())
        self.telegram_ok, self.kurse_ok, self.gesendet = True, True, []

    def send(self, text):
        if not self.telegram_ok:
            raise OSError("Telegram weg")
        self.gesendet.append(text)

    def fetch(self, kind, sym, seit=None):
        if not self.kurse_ok:
            raise RuntimeError("weg")
        return [dict(t=self.now // 900 * 900 - 900 * i, o=100, h=103, l=99.5, c=100, v=1) for i in range(400, 0, -1)]

    def lauf(self):
        with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(data, "coinbase", lambda *a, **k: []), \
                contextlib.suppress(SystemExit):
            run.main()
        self.now += 900

    def trades_oeffnen(self):
        a = dict(side="LONG", entry=100.0, sl=98.0, tp=101.0, risk=2.0, t=self.now // 900 * 900 - 4500, max_h=72, strat="x", rr=0.5)
        run.save_state(dict(active={"BTC/USD|BO1": a, "ETH/USD|BO1": a}, sent=[]))

    def test_telegram_ausfall_ergibt_keine_doppelten_meldungen(self):
        self.trades_oeffnen()
        self.telegram_ok = False
        self.lauf()
        self.telegram_ok = True
        self.lauf()
        self.lauf()
        self.assertEqual(len(journal.load()), 2)
        self.assertEqual(sum("Take-Profit" in x for x in self.gesendet), 2)
        self.assertTrue(all("Verspätet" in x for x in self.gesendet))

    def test_absturz_mitten_im_lauf_speichert_den_zustand(self):
        self.trades_oeffnen()
        echt = journal.add
        aufrufe = []

        def add(*a):
            aufrufe.append(a)
            if len(aufrufe) == 2:
                raise RuntimeError("kaputt")
            echt(*a)

        with mock.patch.object(journal, "add", add):
            with self.assertRaises(RuntimeError):
                self.lauf()
        self.assertEqual(list(run.load_state()["active"]), ["ETH/USD|BO1"])

    def test_warnung_bei_kursausfall_genau_einmal(self):
        self.kurse_ok = False
        for _ in range(8):
            self.lauf()
        self.assertEqual(sum("keine frischen Kurse" in x for x in self.gesendet), len(C.CRYPTO))
        self.kurse_ok = True
        self.lauf()
        self.assertEqual(sum("wieder da" in x for x in self.gesendet), len(C.CRYPTO))

    def test_usd_mit_echter_positionsgroesse_und_kosten(self):
        a = dict(side="LONG", entry=100.0, sl=99.75, tp=100.5, risk=0.25, t=self.now)
        journal.add("BTC/USD", "crypto", a, dict(reason="SL", price=99.75, r=-1.0, t=self.now))
        vor, nach = journal.usd(journal.load())
        self.assertAlmostEqual(vor, -25.0)            # Position auf Kontogroesse begrenzt: 25 statt 50 USD
        self.assertAlmostEqual(nach, -40.0)


class SwingLive(unittest.TestCase):
    KURS = dict(t=0, c=360.0)

    def kerzen(self, bis, volumen=25.0):
        b = [dict(t=bis - (260 - i) * 28800, o=100 + i, h=100.5 + i, l=99.5 + i, c=100 + i, v=10.0) for i in range(260)]
        b[-1]["v"] = volumen
        return b

    def signal(self, faellig, tag, std):
        return run.swing_signal(lambda h: tag if h == 24 else std, faellig, self.KURS)

    def test_fehlende_tageskerze_blockiert_die_anderen_nicht(self):
        t = 2_000 * 86400
        self.assertEqual(self.signal([(24, t), (8, t)], [], self.kerzen(t))["tf"], 480)
        with self.assertRaises(RuntimeError):             # sonst in 15 Minuten noch einmal versuchen
            self.signal([(24, t), (8, t)], [], self.kerzen(t, 10.0))

    def test_meldung_mit_hebel_und_haltedauer(self):
        t = 2_000 * 86400
        s = self.signal([(8, t)], [], self.kerzen(t))
        text = run.signal_text("BTC/USD", "crypto", s)
        self.assertIn("Chance/Risiko: 1:2", text)
        self.assertIn("Hebel: höchstens 5×", text)
        self.assertIn("Nach 45 Tagen", text)
        self.assertNotIn("Schon offen", text)
        self.assertIn("Schon offen bei BTC: LONG ab 300.00", run.signal_text("BTC/USD", "crypto", s, offen=[dict(side="LONG", entry=300.0)]))


class NurEinDauerlauf(unittest.TestCase):
    def laeuft(self, ids):
        antwort = io.BytesIO(json.dumps(dict(workflow_runs=[dict(id=i, run_started_at="2026-12-27T00:00:00Z") for i in ids])).encode())
        with mock.patch.dict(os.environ, GH_TOKEN="x", GITHUB_REPOSITORY="a/b", GITHUB_RUN_ID="50"), \
                mock.patch.object(loop.urllib.request, "urlopen", lambda *a, **k: antwort):
            return loop.already_running()

    def test_reserve_startet_nie_neben_einem_aelteren_lauf(self):
        self.assertTrue(self.laeuft([50, 40]))                 # auch wenn der alte Lauf schon fast fertig ist
        self.assertFalse(self.laeuft([50]))
        self.assertFalse(self.laeuft([60, 50]))                # der spaetere Lauf gibt nach, nicht der fruehere


@mock.patch.object(C, "RISK_PCT", 1.0)
class Kosten(unittest.TestCase):
    T = dict(side="LONG", entry=100.0, fill=101.0, risk=2.0, sl=98.0, tp=101.0)

    def test_kosten_werden_abgezogen(self):
        self.assertAlmostEqual(backtest.result(self.T)[0], 0.5)
        self.assertAlmostEqual(backtest.result(self.T, 0.1)[0], 0.45)
        self.assertAlmostEqual(backtest.result(self.T, 0.1)[1], 45.0)

    def test_funding_long_zahlt_short_bekommt(self):
        saetze = {"BTC/USD": [(0, 0.0001), (28800, 0.0003), (57600, 0.0001)]}
        long, short = (dict(self.T, coin="BTC/USD", side=s, gemeldet=900, ende=30000) for s in ("LONG", "SHORT"))
        backtest.add_funding([long, short], saetze)
        self.assertAlmostEqual(long["funding"], 0.03)
        self.assertAlmostEqual(short["funding"], -0.03)
        self.assertAlmostEqual(backtest.result(long, 0.1)[0], 0.5 - 0.0013 * 100 / 2)

    def test_stop_mit_kurssprung(self):
        bar = dict(t=900, o=97.0, h=97.5, l=96.0, c=97.0)
        self.assertEqual(backtest.fill(dict(reason="SL", price=98.0), self.T, bar), 97.0)
        self.assertEqual(backtest.fill(dict(reason="TP", price=101.0), self.T, bar), 101.0)

    def test_rueckgang_vom_hoechsten_kontostand(self):
        # +10'000, dann -5'000: das Konto faellt von 20'000 auf 15'000
        t = [dict(self.T, entry=100.0, risk=1.0, sl=99.0, fill=f, signal=i * 86400, ende=i * 86400)
             for i, f in ((1, 200.0), (2, 50.0))]
        self.assertAlmostEqual(backtest.stats(t)["dd"], 25.0)


if __name__ == "__main__":
    unittest.main()
