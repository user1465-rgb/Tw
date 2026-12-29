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
G, TAG = strategy.G, strategy.TAG_KERZEN


def candles(n, seed, price=100.0, vol=0.0023, schub_seed=1):
    """Zufallskurse (5 Min). Ab und zu springen alle Maerkte mit demselben schub_seed gleichzeitig 15 Minuten lang mit viel Volumen."""
    rnd, gemeinsam = random.Random(seed), random.Random(schub_seed)
    out, c, drift, stoss, rest = [], price, 0.0, 0.0, 0
    for i in range(n):
        if i % 1200 == 0:
            drift = gemeinsam.uniform(-1, 1) * vol * 0.1
        neu = gemeinsam.random() < 0.005
        if rest == 0:
            stoss, rest = (gemeinsam.choice((-1, 1)) * 5 * vol, 3) if neu else (0.0, 0)
        rest = max(rest - 1, 0)
        o = c
        path = [o]
        for _ in range(4):
            path.append(path[-1] * (1 + (drift + stoss) / 4 + rnd.gauss(0, vol / 2)))
        c = path[-1]
        out.append(dict(t=START + i * G, o=o, h=max(path), l=min(path), c=c, v=(8 if stoss else 1) * rnd.uniform(0.5, 1.5)))
        if rest == 0:
            stoss = 0.0
    return out


def replay(markets, start, end):
    """Laesst den echten run.main() alle 5 Minuten mit gestellter Uhr laufen und sammelt die Trades."""
    bars = {(C.CRYPTO[m], G): b for m, b in markets.items()}
    bars |= {(C.CRYPTO[m], 3600): data.resample(b, "crypto", 60, C.KRYPTO_MIN) for m, b in markets.items()}
    times = {k: [x["t"] for x in v] for k, v in bars.items()}
    now, out = [0], []

    def coinbase(prod, days=None, pages=3, gran=G):
        i = bisect.bisect_right(times[prod, gran], now[0] - gran)
        return bars[prod, gran][max(0, i - 300 * pages):i]

    echt_add = journal.add

    def add(name, kind, a, res):
        out.append((name, a["side"], a["ft"] + G, round(a["entry"], 6), res["reason"], round(res["price"], 2), res["t"] + G))
        echt_add(name, kind, a, res)

    with tempfile.TemporaryDirectory() as d, contextlib.ExitStack() as st, contextlib.redirect_stdout(io.StringIO()):
        for obj, attr, neu in (
                (run, "STATE", d + "/state.json"), (journal, "PATH", d + "/trades.csv"), (run.time, "time", lambda: now[0]),
                (data, "coinbase", coinbase), (run, "send", lambda t: None), (journal, "add", add),
                (journal, "weekly_report", lambda n: ""), (run.news, "refresh", lambda s: None),
                (run.orderflow, "fetch", lambda s: None)):
            st.enter_context(mock.patch.object(obj, attr, neu))
        for t in range(start, end + 1, G):
            now[0] = t + 45
            run.main()
    return out


class GleichWieLive(unittest.TestCase):
    @mock.patch.dict(C.TAG, punkte_min=1)         # mehr Trades zum Vergleichen
    def test_backtest_macht_dieselben_trades_wie_run_main(self):
        tage = 120                          # 60 Tage Vorlauf wie live, dann 60 Tage Ablauf
        preise = (50000, 1600, 60, 70, 0.4)
        markets = {m: candles(TAG * tage, i + 3, p) for i, (m, p) in enumerate(zip(C.CRYPTO, preise))}
        start, end = START + 62 * 86400, START + (tage - 1) * 86400
        live = replay(markets, start, end)
        bt = [(t["coin"] + run.LABEL["tag"], t["side"], t["gemeldet"], round(t["entry"], 6), t["reason"], round(t["exit"], 2), t["ende"])
              for t in backtest.simulate(markets, start=start, end=end) if t["ende"] <= end]
        self.assertGreater(len(live), 20)
        self.assertGreater(len({x[0] for x in live}), 2)
        self.assertEqual(sorted(live), sorted(bt))


class Regeln(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.btc, cls.eth = candles(TAG * 60, 3, 50000), candles(TAG * 60, 4, 1600)
        cls.sig = backtest.signals({"BTC/USD": cls.btc, "ETH/USD": cls.eth})

    def test_signale_kennen_die_zukunft_nicht(self):
        n = TAG * 50
        alle = dict(punkte_min=0)           # mehr Faelle; die Punktzahl steht im Signal und wird mit verglichen
        teil = backtest.signals({"BTC/USD": self.btc[:n], "ETH/USD": self.eth[:n]}, p=alle)
        ganz = backtest.signals({"BTC/USD": self.btc, "ETH/USD": self.eth}, p=alle)
        self.assertGreater(len(teil), 3)
        self.assertEqual(teil, [x for x in ganz if x[0] <= self.btc[n - 1]["t"] + G])

    def test_ziel_ist_immer_weiter_weg_als_der_stop(self):
        for _, _, _, s in self.sig:
            g = 1 if s["side"] == "LONG" else -1
            self.assertAlmostEqual((s["tp"] - s["entry"]) * g, 2 * (s["entry"] - s["sl"]) * g)
            self.assertGreater((s["entry"] - s["sl"]) * g, 0)

    def test_kein_signal_am_wochenende_ohne_bitcoin_oder_ohne_volumen(self):
        self.assertTrue(all(datetime.fromtimestamp(t, tz=timezone.utc).weekday() < 5 for t, *_ in self.sig))
        s = next(x[3] for x in self.sig if x[2] == "ETH/USD")
        i = next(i for i, b in enumerate(self.eth) if b["t"] == s["t"])
        ue, ub = strategy.Umfeld(data.resample(self.eth, "crypto", 60, C.KRYPTO_MIN)), strategy.Umfeld(data.resample(self.btc, "crypto", 60, C.KRYPTO_MIN))
        ruf = lambda eth, btc: strategy.tag(eth, i, ue, (btc, i, ub), (eth, i, ue))  # noqa: E731
        self.assertEqual(ruf(self.eth, self.btc), s)
        n = strategy.STUNDE
        still = self.btc[:i - n] + [dict(b, c=self.btc[i - n]["c"]) for b in self.btc[i - n:i + 1]]
        self.assertIsNone(ruf(self.eth, still))
        leise = self.eth[:i - 2] + [dict(b, v=1.0) for b in self.eth[i - 2:i + 1]]
        self.assertIsNone(ruf(leise, self.btc))

    def test_punkte_entscheiden_mit(self):
        m = {"BTC/USD": self.btc, "ETH/USD": self.eth}
        alle = backtest.signals(m, p=dict(punkte_min=0))
        self.assertTrue(all(x[3]["punkte"] >= C.TAG["punkte_min"] for x in self.sig))
        self.assertLess(len(self.sig), len(alle))
        self.assertEqual(self.sig, [x for x in alle if x[3]["punkte"] >= C.TAG["punkte_min"]])

    def test_runde_zahl(self):
        self.assertAlmostEqual(strategy.runde_zahl(61000, 1), 1500)
        self.assertAlmostEqual(strategy.runde_zahl(61000, -1), 1000)
        self.assertAlmostEqual(strategy.runde_zahl(3100, 1), 150)

    @mock.patch.dict(C.TAG, punkte_min=0)
    def test_hoechstens_drei_trades_gleichzeitig(self):
        markets = {m: candles(TAG * 60, i + 3, 100) for i, m in enumerate(C.CRYPTO)}
        tr = backtest.simulate(markets)
        self.assertEqual(backtest.exposure(tr)[0], C.MAX_OFFEN)

    def test_unfertige_kerzen_zaehlen_nicht(self):
        h1 = data.resample(candles(TAG, 3), "crypto", 60, C.KRYPTO_MIN)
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

    def test_rund_um_die_uhr_ohne_ruhezeit(self):
        self.assertFalse(trade.is_quiet(datetime(2026, 1, 15, 2, tzinfo=timezone.utc).timestamp()))

    @mock.patch.object(C, "RUHEZEIT", True)
    def test_ruhezeit_im_winter_und_sommer(self):
        ts = lambda *a: datetime(*a, tzinfo=timezone.utc).timestamp()  # noqa: E731
        self.assertFalse(trade.is_quiet(ts(2026, 1, 15, 20, 30)))   # 21:30 Zuerich
        self.assertTrue(trade.is_quiet(ts(2026, 1, 15, 20, 45)))    # 21:45
        self.assertTrue(trade.is_quiet(ts(2026, 7, 15, 19, 45)))    # 21:45 Sommerzeit
        self.assertFalse(trade.is_quiet(ts(2026, 7, 15, 5, 0)))     # 07:00

    def test_position_hoechstens_konto_mal_hebel(self):
        self.assertEqual(trade.position(dict(entry=100.0, risk=0.1))["notional"], 50_000)
        p = trade.position(dict(entry=100.0, risk=0.25))
        self.assertEqual((p["notional"], p["capped"]), (40_000, False))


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
        return [dict(t=self.now // G * G - G * i, o=100, h=103, l=99.5, c=100, v=1) for i in range(400, 0, -1)]

    def lauf(self):
        with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(data, "coinbase", lambda *a, **k: []), \
                contextlib.suppress(SystemExit):
            run.main()
        self.now += G

    def trades_oeffnen(self):
        a = dict(side="LONG", entry=100.0, sl=98.0, tp=101.0, risk=2.0, t=self.now // 900 * 900 - 4500, max_h=72, strat="x", rr=0.5)
        run.save_state(dict(active={"BTC/USD|BO1": a, "ETH/USD|BO1": a}, sent=[]))

    def test_telegram_ausfall_ergibt_keine_doppelten_meldungen(self):
        self.trades_oeffnen()
        self.telegram_ok = False
        self.lauf()
        self.now += 900
        self.telegram_ok = True
        self.lauf()
        self.lauf()
        self.assertEqual(len(journal.load()), 2)
        self.assertEqual(sum("Take-Profit" in x for x in self.gesendet), 2)
        self.assertTrue(all("Verspätet" in x for x in self.gesendet))

    def test_sofort_gespeichert_wird_nur_wichtiges(self):
        self.trades_oeffnen()
        vorher = loop.wichtig()
        st = run.load_state()
        st["active"]["BTC/USD|BO1"]["kurs"] = 1.0
        run.save_state(st)
        self.assertEqual(loop.wichtig(), vorher)
        del st["active"]["BTC/USD|BO1"]
        run.save_state(st)
        self.assertNotEqual(loop.wichtig(), vorher)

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
        for _ in range(20):
            self.lauf()
        self.assertEqual(sum("keine frischen Kurse" in x for x in self.gesendet), len(C.CRYPTO))
        self.kurse_ok = True
        self.lauf()
        self.assertEqual(sum("wieder da" in x for x in self.gesendet), len(C.CRYPTO))

    def test_usd_mit_echter_positionsgroesse_und_kosten(self):
        a = dict(side="LONG", entry=100.0, sl=99.75, tp=100.5, risk=0.25, t=self.now)
        journal.add("BTC/USD", "crypto", a, dict(reason="SL", price=99.75, r=-1.0, t=self.now))
        vor, nach = journal.usd(journal.load())
        self.assertAlmostEqual(vor, -100.0)
        self.assertAlmostEqual(nach, -160.0)


class SignalLive(unittest.TestCase):
    T = 2_000 * 86400

    def test_alte_kerze_gibt_kein_signal(self):
        self.assertIsNone(run.tag_signal("ETH-USD", [dict(t=self.T, c=1)], [], None, self.T + 900 + 3600))

    def test_verspaetet_gelieferte_kerze_wird_nachgeholt(self):
        m = {"BTC/USD": candles(TAG * 60, 3, 50000), "ETH/USD": candles(TAG * 60, 4, 1600)}
        t, _, _, s = next(x for x in backtest.signals(m) if x[2] == "ETH/USD")
        umfeld = lambda sym: strategy.Umfeld(data.resample(m[sym[:3] + "/USD"], "crypto", 60, C.KRYPTO_MIN))  # noqa: E731
        bis = lambda ende: {k: [b for b in v if b["t"] + G <= ende] for k, v in m.items()}  # noqa: E731
        with contextlib.redirect_stdout(io.StringIO()):
            kurse = bis(t)
            self.assertEqual(run.tag_signal("ETH-USD", kurse["ETH/USD"], kurse, umfeld, t + 45), s)
            ohne_btc = dict(kurse, **{"BTC/USD": kurse["BTC/USD"][:-1]})
            self.assertIsNone(run.tag_signal("ETH-USD", kurse["ETH/USD"], ohne_btc, umfeld, t + 45))
            spaeter = bis(t + G)
            self.assertIn(run.tag_signal("ETH-USD", spaeter["ETH/USD"], spaeter, umfeld, t + G + 45)["t"], (s["t"], s["t"] + G))

    def test_meldung_in_prozent_statt_usd(self):
        s = dict(side="LONG", entry=100.0, sl=99.0, tp=101.5, risk=1.0, rr=1.5, t=self.T, tf=15, max_h=12, strat="x", reasons=["y"])
        text = run.signal_text("BTC/USD", "crypto", s)
        for x in ("Chance/Risiko: 1:1.5", "(+1.50 %)", "solange der Kurs unter 100.25 ist", "Grösse: 100 % deines Kontos", "Hebel: höchstens 5×", "Nach 12 Std."):
            self.assertIn(x, text)
        self.assertNotIn(" USD", text.replace("BTC/USD", ""))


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
