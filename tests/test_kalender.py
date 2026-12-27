import contextlib
import email
import io
import os
import sys
import tempfile
import unittest
from datetime import date, datetime
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bot"))
import config as C  # noqa: E402
import data  # noqa: E402
import journal  # noqa: E402
import kalender  # noqa: E402
import run  # noqa: E402

try:
    import PIL  # noqa: F401
except ImportError:
    PIL = None


def t(ende, r, signal=None):
    return dict(signal_zeit=signal or ende, ende_zeit=ende, wert="BTC/USD", richtung="LONG", grund="TP" if r > 0 else "SL", r=r)


def ts(*a):
    return int(datetime(*a, tzinfo=kalender.ZH).timestamp())


class Zahlen(unittest.TestCase):
    def test_summen_heute_woche_monat_regeln(self):
        tr = [t("2026-11-30 10:00", 1.5), t("2026-12-01 10:00", -1.0), t("2026-12-02 23:55", 1.5), t("2026-12-03 09:00", 9.0)]
        z = kalender.zahlen(tr, date(2026, 12, 2), "2026-12-02 08:00")
        werte = [(round(p, 6), n, g) for _, (p, n, g) in z["kacheln"]]
        # Montag 30.11. gehoert zur Woche, aber nicht zum Dezember; der Trade von morgen zaehlt noch nicht
        self.assertEqual(werte, [(1.5, 1, 1), (2.0, 3, 2), (0.5, 2, 1), (1.5, 1, 1)])
        tage, woche, alt = z["wochen"][0]
        self.assertEqual([x["alt"] for x in tage[:4]], [True, True, False, False])
        self.assertEqual((woche[1], alt), (3, False))
        self.assertEqual(len(z["wochen"]), 5)

    def test_regelwechsel_startet_die_zaehlung_neu(self):
        st = {}
        with mock.patch.object(C, "CRYPTO_STRATS", ["a"]):
            self.assertEqual(kalender.regeln_merken(st, ts(2026, 12, 28, 4)), "2026-12-28 04:00")
            self.assertEqual(kalender.regeln_merken(st, ts(2026, 12, 29, 4)), "2026-12-28 04:00")
        with mock.patch.object(C, "CRYPTO_STRATS", ["b"]):
            self.assertEqual(kalender.regeln_merken(st, ts(2026, 12, 30, 5)), "2026-12-30 05:00")

    def test_prozent(self):
        self.assertEqual([kalender._prozent(x) for x in (1.25, -0.04, -2.0)], ["+1.2 %", "0.0 %", "−2.0 %"])

    @unittest.skipUnless(PIL, "Pillow fehlt")
    def test_bild(self):
        for heute in (date(2027, 2, 1), date(2026, 8, 31)):          # 4 und 6 Wochen
            png = kalender.zeichnen(kalender.zahlen([t(f"{heute} 10:00", -12.3)], heute, "2026-01-01 00:00"))
            self.assertTrue(png.startswith(b"\x89PNG"))


class Senden(unittest.TestCase):
    """Bild, Text und Wochenbericht um 22 Uhr."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.now, self.log, self.fehler = 0, [], {}
        for obj, attr, neu in ((run, "STATE", d.name + "/state.json"), (journal, "PATH", d.name + "/trades.csv"),
                               (run.time, "time", lambda: self.now), (run.news, "refresh", lambda s: None),
                               (run, "send", lambda x: self.raus("text", x)), (run, "send_foto", lambda x, p: self.raus("bild", x)),
                               (kalender, "zeichnen", lambda z: b"png"), (journal, "weekly_report", lambda n: "Wochenbericht"),
                               (run, "fetch", lambda *a: []), (data, "coinbase", lambda *a, **k: [])):
            p = mock.patch.object(obj, attr, neu)
            p.start()
            self.addCleanup(p.stop)

    def raus(self, art, text):
        if art in self.fehler:
            raise self.fehler[art]
        self.log.append((art, text))

    def lauf(self, *zeit):
        self.now = ts(*zeit)
        with contextlib.redirect_stdout(io.StringIO()):
            run.main()

    def arten(self):
        return [a for a, _ in self.log]

    def test_genau_einmal_um_22_uhr(self):
        self.lauf(2026, 12, 28, 21, 45)
        self.assertEqual(self.log, [])
        for m in (0, 15, 30):
            self.lauf(2026, 12, 28, 22, m)
        self.assertEqual(self.arten(), ["bild"])
        self.assertIn("Tageszusammenfassung", self.log[0][1])

    def test_sonntag_wochenbericht_erst_mit_dem_kalender(self):
        self.lauf(2027, 1, 3, 18, 0)
        self.assertEqual(self.log, [])
        self.lauf(2027, 1, 3, 22, 0)
        self.lauf(2027, 1, 3, 22, 15)
        self.assertEqual(self.arten(), ["bild", "text"])

    def test_verpasster_abend_wird_nachgeholt(self):
        self.lauf(2026, 12, 28, 22, 0)
        self.lauf(2026, 12, 30, 1, 0)
        self.lauf(2026, 12, 30, 1, 15)
        self.assertEqual(len(self.log), 2)

    def test_ohne_bild_kommt_der_text(self):
        with mock.patch.object(kalender, "zeichnen", side_effect=ImportError("PIL")):
            self.lauf(2026, 12, 28, 22, 0)
        self.fehler = {"bild": run.Abgelehnt("400")}
        self.lauf(2026, 12, 29, 22, 0)
        self.assertEqual(self.arten(), ["text", "text"])

    def test_langer_text_kommt_getrennt_und_das_bild_nur_einmal(self):
        with mock.patch.object(journal, "daily_report", lambda n: "x" * 1100):
            self.fehler = {"text": OSError("weg")}
            self.lauf(2026, 12, 28, 22, 0)
            self.fehler = {}
            self.lauf(2026, 12, 28, 22, 15)
        self.assertEqual(self.arten(), ["bild", "text"])

    def test_telegram_ausfall_schickt_das_bild_spaeter(self):
        self.fehler = {"bild": OSError("weg")}
        self.lauf(2026, 12, 28, 22, 0)
        self.fehler = {}
        self.lauf(2026, 12, 28, 22, 15)
        self.assertEqual(self.arten(), ["bild"])
        self.assertIn("Verspätet", self.log[0][1])


class Foto(unittest.TestCase):
    def test_multipart(self):
        r = run.foto("https://example.org", {"chat_id": "1", "caption": "Grüsse 📅"}, b"\x89PNG\r\n")
        m = email.message_from_bytes(b"Content-Type: " + r.get_header("Content-type").encode() + b"\r\n\r\n" + r.data)
        teile = {p.get_param("name", header="content-disposition"): p.get_payload(decode=True) for p in m.get_payload()}
        self.assertEqual(teile["caption"].decode(), "Grüsse 📅")
        self.assertEqual(teile["photo"], b"\x89PNG\r\n")


if __name__ == "__main__":
    unittest.main()
