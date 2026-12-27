"""Tradekalender als Bild: Gewinn und Verlust je Tag, dazu Summen fuer heute, Woche, Monat und die aktuellen Regeln.

Ein Trade zaehlt an dem Tag, an dem er zu Ende ging (Zeit Zuerich). Prozent = Ergebnis bezogen auf das Konto,
wenn pro Trade config.RISK_PCT riskiert wird (gleiche Rechnung wie in journal.py).
Braucht Pillow; fehlt es, schickt run.py nur den Text.

Aufruf zum Ansehen: python bot/kalender.py bild.png
"""
import calendar
import io
import os
import sys
import time
from datetime import date, datetime, timedelta, timezone

import config as C
import journal
from trade import ZH

MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
SPALTEN = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So", "Woche"]
FONTS = os.path.join(os.path.dirname(__file__), "fonts")

GRUND, KASTEN, SCHRIFT, LEISE = "#212a36", "#2f3b4a", "#ffffff", "#a3b0c0"
# Vorzeichen -> (Flaeche, Rand, Zahl)
FARBEN = {1: ("#1e3f2d", "#5fae8a", "#7ccfa6"), -1: ("#431619", "#c2505a", "#f0808a"), 0: (KASTEN, "#7d8b9c", "#d5dce5")}

RAND, LUECKE, BREITE = 32, 8, 1240
ZELLE_B = (BREITE - 2 * RAND - 7 * LUECKE) // 8
ZELLE_H, KOPF_H, KACHEL_H = 132, 48, 150


def regeln_merken(st, now):
    """Merkt sich in state.json, seit wann die aktuellen Regeln gelten. Wechselt CRYPTO_STRATS, beginnt die Zaehlung neu."""
    if st.get("regeln", {}).get("strats") != C.CRYPTO_STRATS:
        # die Swing-Regeln liefen schon, bevor es den Kalender gab
        seit = "2026-12-27 18:00" if C.CRYPTO_STRATS == ["swing"] else _ort(now).strftime("%Y-%m-%d %H:%M")
        st["regeln"] = dict(strats=list(C.CRYPTO_STRATS), seit=seit)
    return st["regeln"]["seit"]


def _ort(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(ZH)


def summe(trades):
    """(Prozent vom Konto, Anzahl, Gewinner)"""
    return (journal.usd(trades)[0] / C.ACCOUNT_USD * 100, len(trades), sum(t["r"] > 0 for t in trades))


def zahlen(trades, heute, seit):
    """Alle Werte fuer das Bild. heute: date, seit: 'JJJJ-MM-TT HH:MM' (Beginn der aktuellen Regeln)."""
    je_tag = {}
    for t in trades:
        tag = date.fromisoformat(t["ende_zeit"][:10])
        if tag <= heute:
            je_tag.setdefault(tag, []).append(t)

    def von_bis(a, b):
        return [t for tag, ts in je_tag.items() if a <= tag <= b for t in ts]

    wochen = []
    for tage in calendar.Calendar(firstweekday=0).monthdatescalendar(heute.year, heute.month):
        zeile = [dict(tag=d, fremd=d.month != heute.month, summe=summe(je_tag.get(d, [])),
                      alt=bool(je_tag.get(d)) and all(t["signal_zeit"] < seit for t in je_tag[d])) for d in tage]
        ganze = von_bis(tage[0], tage[-1])
        wochen.append((zeile, summe(ganze), bool(ganze) and all(t["signal_zeit"] < seit for t in ganze)))
    montag = heute - timedelta(days=heute.weekday())
    neu = [t for t in von_bis(date.min, heute) if t["signal_zeit"] >= seit]
    s = date.fromisoformat(seit[:10])
    kacheln = [("Heute", summe(je_tag.get(heute, []))), ("Diese Woche", summe(von_bis(montag, heute))),
               (MONATE[heute.month - 1], summe(von_bis(heute.replace(day=1), heute))),
               (f"Neue Regeln seit {s.day}.{s.month}.", summe(neu))]
    return dict(wochen=wochen, kacheln=kacheln, heute=heute, seit=s,
                alt=any(z["alt"] for zeile, _, _ in wochen for z in zeile))


def _prozent(x):
    x = round(x, 1) + 0.0
    return f"{x:+.1f} %".replace("-", "−") if x else "0.0 %"


def _zeichen(x):
    x = round(x, 1)
    return (x > 0) - (x < 0)


def _anzahl(n):
    return f"{n} Trade" + ("" if n == 1 else "s")


def zeichnen(z):
    """PNG als bytes."""
    from PIL import Image, ImageDraw, ImageFont

    def font(px, fett=True):
        return ImageFont.truetype(os.path.join(FONTS, "Inter-SemiBold.ttf" if fett else "Inter-Medium.ttf"), px)

    y_raster = RAND + 70 + KACHEL_H + 24
    unten = y_raster + KOPF_H + LUECKE + len(z["wochen"]) * (ZELLE_H + LUECKE)
    hinweise = [f"% = Gewinn oder Verlust vom Konto, wenn du pro Trade {C.RISK_PCT:g} % riskierst. Ohne Gebühren."]
    if z["alt"]:
        hinweise.append(f"Nur umrandet, nicht gefüllt: Trades nach den alten Regeln (bis {z['seit'].day}.{z['seit'].month}.).")
    bild = Image.new("RGB", (BREITE, unten + 12 + 34 * len(hinweise) + RAND - 8), GRUND)
    d = ImageDraw.Draw(bild)

    def text(x, y, s, px, farbe, fett=True, anker="mm", platz=None):
        while platz and px > 12 and d.textlength(s, font=font(px, fett)) > platz:
            px -= 1
        d.text((x, y), s, font=font(px, fett), fill=farbe, anchor=anker)

    text(RAND, RAND + 22, "Tradekalender", 40, SCHRIFT, anker="lm")
    text(BREITE - RAND, RAND + 22, f"{MONATE[z['heute'].month - 1]} {z['heute'].year}", 36, LEISE, anker="rm")

    kb = (BREITE - 2 * RAND - 3 * 12) // 4
    for i, (titel, (p, n, treffer)) in enumerate(z["kacheln"]):
        x, y = RAND + i * (kb + 12), RAND + 70
        flaeche, rand, farbe = FARBEN[_zeichen(p)] if n else (KASTEN, KASTEN, LEISE)
        d.rounded_rectangle((x, y, x + kb, y + KACHEL_H), 12, flaeche, rand, 2)
        text(x + kb / 2, y + 30, titel, 25, SCHRIFT, platz=kb - 20)
        text(x + kb / 2, y + 78, _prozent(p) if n else "–", 46, farbe, platz=kb - 20)
        text(x + kb / 2, y + 122, f"{_anzahl(n)}, {treffer} im Plus" if n else "kein Trade", 24, SCHRIFT, False, platz=kb - 20)

    for i, s in enumerate(SPALTEN):
        x = RAND + i * (ZELLE_B + LUECKE)
        d.rounded_rectangle((x, y_raster, x + ZELLE_B, y_raster + KOPF_H), 8, KASTEN)
        text(x + ZELLE_B / 2, y_raster + KOPF_H / 2, s, 26, SCHRIFT)

    def zelle(spalte, zeile, werte, tag=None, heute=False, blass=False, fremd=False):
        x = RAND + spalte * (ZELLE_B + LUECKE)
        y = y_raster + KOPF_H + LUECKE + zeile * (ZELLE_H + LUECKE)
        p, n, _ = werte
        flaeche, rand, farbe = FARBEN[_zeichen(p)] if n else ((GRUND, KASTEN, LEISE) if fremd or not tag else (KASTEN, KASTEN, LEISE))
        d.rounded_rectangle((x, y, x + ZELLE_B, y + ZELLE_H), 10, GRUND if blass or fremd else flaeche, rand, 2)
        if heute:
            d.rounded_rectangle((x + ZELLE_B - 50, y + 8, x + ZELLE_B - 8, y + 42), 17, "#8fb4dc")
        if tag:
            s = f"{tag.day}.{tag.month}." if fremd else str(tag.day)
            text(x + ZELLE_B - (29 if heute else 14), y + 25, s, 24, "#14202e" if heute else LEISE if fremd else SCHRIFT,
                 heute, "mm" if heute else "rm")
        if n:
            text(x + ZELLE_B / 2, y + 70, _prozent(p), 34, farbe, platz=ZELLE_B - 12)
            text(x + ZELLE_B / 2, y + 107, _anzahl(n), 24, SCHRIFT, False, platz=ZELLE_B - 12)

    for j, (tage, woche, woche_alt) in enumerate(z["wochen"]):
        for i, t in enumerate(tage):
            zelle(i, j, t["summe"], t["tag"], t["tag"] == z["heute"], t["alt"], t["fremd"])
        zelle(7, j, woche, blass=woche_alt)

    for i, s in enumerate(hinweise):
        text(RAND, unten + 24 + 34 * i, s, 23, LEISE, False, "lm")
    aus = io.BytesIO()
    bild.save(aus, "PNG")
    return aus.getvalue()


def bild(tag, seit):
    """Kalender fuer den Tag 'JJJJ-MM-TT' aus state/trades.csv."""
    return zeichnen(zahlen(journal.load(), date.fromisoformat(tag), seit))


if __name__ == "__main__":
    import json
    with open(os.path.join(os.path.dirname(__file__), "..", "state", "state.json")) as f:
        stand = json.load(f)
    jetzt = time.time()
    with open(sys.argv[1], "wb") as f:
        f.write(bild(_ort(jetzt).strftime("%Y-%m-%d"), regeln_merken(stand, jetzt)))
