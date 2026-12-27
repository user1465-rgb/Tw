"""Signal-Logik: Krypto-Daytrading (tag) und, fuer Aktien, Two Pole Oscillator + Trendfilter (EMA 200) + ADX + optional VWAP."""
import bisect
import math
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import config as C
import indicators as ind

NY = ZoneInfo("America/New_York")
G = C.KRYPTO_MIN * 60          # Laenge einer Krypto-Kerze in Sekunden
STUNDE = 3600 // G             # Kerzen je Stunde
TAG_KERZEN = 24 * STUNDE


def session_key(t, kind):
    d = datetime.fromtimestamp(t, tz=timezone.utc)
    if kind == "stock":
        return d.astimezone(NY).date()
    return d.date()


def analyze(bars, kind, p=None):
    """Berechnet Indikatoren und Signale fuer alle Kerzen.

    bars: Liste von dicts mit t (Start der Kerze, Unix-Sekunden UTC), o, h, l, c, v
    Rueckgabe: Liste gleicher Laenge mit None oder einem Signal-dict.
    """
    p = dict(
        tpo_len=C.TPO_LEN, tpo_min=C.TPO_MIN, ema=C.EMA_TREND, adx_min=C.ADX_MIN,
        ema_slow=C.EMA_SLOW, use_ema=C.USE_EMA, use_adx=C.USE_ADX, use_vwap=C.USE_VWAP, sl_atr=C.SL_ATR, rr=C.RR_CRYPTO if kind == "crypto" else C.RR,
    ) | (p or {})
    o = [b["o"] for b in bars]
    h = [b["h"] for b in bars]
    l = [b["l"] for b in bars]
    c = [b["c"] for b in bars]
    v = [b["v"] for b in bars]
    keys = [session_key(b["t"], kind) for b in bars]

    tp = ind.two_pole_oscillator(c, p["tpo_len"])
    e = ind.ema(c, p["ema"])
    es = ind.ema(c, p["ema_slow"]) if p["ema_slow"] else None
    a = ind.adx(h, l, c, C.ADX_LEN)
    at = ind.atr(h, l, c, C.ATR_LEN)
    vw = ind.vwap(h, l, c, v, keys)

    out = [None] * len(bars)
    warmup = max(p["ema"], 150)
    for i in range(max(warmup, 5), len(bars)):
        if None in (tp[i], tp[i - 1], tp[i - 4], tp[i - 5], at[i], a[i], e[i]):
            continue
        cross_up = tp[i] > tp[i - 4] and tp[i - 1] <= tp[i - 5]
        cross_dn = tp[i] < tp[i - 4] and tp[i - 1] >= tp[i - 5]
        side = None
        if cross_up and tp[i] < -p["tpo_min"]:
            side = "LONG"
        elif cross_dn and tp[i] > p["tpo_min"]:
            side = "SHORT"
        if side is None:
            continue
        long = side == "LONG"
        if p["use_ema"] and (c[i] > e[i]) != long:
            continue
        if es and (c[i] > es[i]) != long:
            continue
        if p["use_adx"] and a[i] < p["adx_min"]:
            continue
        if p["use_vwap"] and (c[i] > vw[i]) != long:
            continue
        entry = c[i]
        risk = p["sl_atr"] * at[i]
        sl = entry - risk if long else entry + risk
        tgt = entry + p["rr"] * risk if long else entry - p["rr"] * risk
        reasons = [
            f"Two Pole Oscillator dreht bei {tp[i]:+.2f} "
            + ("im überverkauften Bereich nach oben (Momentum kippt nach oben)" if long
               else "im überkauften Bereich nach unten (Momentum kippt nach unten)"),
        ]
        if p["use_ema"]:
            reasons.append(
                f"Kurs {'über' if long else 'unter'} EMA {p['ema']} = "
                + ("übergeordneter Aufwärtstrend, Rücksetzer wird gekauft" if long
                   else "übergeordneter Abwärtstrend, Erholung wird verkauft"))
        if es:
            reasons.append(f"Auch der 4-Stunden-Trend (EMA {p['ema_slow']}) zeigt nach {'oben' if long else 'unten'}")
        if p["use_adx"]:
            reasons.append(f"ADX {a[i]:.0f} (über {p['adx_min']:.0f}) = Markt bewegt sich, keine Seitwärtsphase")
        vw_txt = "über" if c[i] > vw[i] else "unter"
        reasons.append(f"Kurs {vw_txt} dem Tages-VWAP ({fmt_price(vw[i])})")
        reasons.append(f"Stop-Loss {p['sl_atr']:g} x ATR ({fmt_price(at[i])}) vom Einstieg, Ziel {p['rr']:g} x Risiko")
        out[i] = dict(side=side, entry=entry, sl=sl, tp=tgt, risk=risk, idx=i, t=bars[i]["t"],
                      tpo=tp[i], adx=a[i], atr=at[i], reasons=reasons,
                      rr=p["rr"], strat="Two Pole", tf=C.TIMEFRAME_MIN)
    return out


def group_hours(bars1h, hours):
    """1-Std.-Kerzen zu laengeren Kerzen (UTC-Raster). Unvollstaendige Gruppen werden verworfen."""
    size = hours * 3600
    groups = {}
    for b in bars1h:
        groups.setdefault(b["t"] // size, []).append(b)
    out = []
    for k in sorted(groups):
        g = groups[k]
        if len(g) < hours:
            continue
        out.append(dict(t=k * size, o=g[0]["o"], h=max(x["h"] for x in g), l=min(x["l"] for x in g),
                        c=g[-1]["c"], v=sum(x["v"] for x in g)))
    return out


def schub(bars, i, p=None):
    """Erste Pruefung nur mit den 5-Min-Kerzen: Ausbruch mit viel Volumen? Rueckgabe LONG, SHORT oder None."""
    p = C.TAG | (p or {})
    f = p["fenster"]
    if i < TAG_KERZEN or bars[i]["t"] - bars[i - f]["t"] != f * G:      # Vorgeschichte fehlt oder Luecke im Schub
        return None
    c, vor = bars[i]["c"], bars[i - f + 1 - p["n"]:i - f + 1]
    side = "LONG" if c > max(x["h"] for x in vor) else "SHORT" if c < min(x["l"] for x in vor) else None
    return side if side and volumen(bars, i, f) > p["volumen"] else None


def volumen(bars, i, n):
    """Volumen der letzten n Kerzen, gemessen am Schnitt der letzten 24 Stunden."""
    return sum(x["v"] for x in bars[i - n + 1:i + 1]) / n / (sum(x["v"] for x in bars[i - TAG_KERZEN + 1:i + 1]) / TAG_KERZEN)


class Umfeld:
    """Trend, Schwankung und Bewegung eines Coins aus fertigen 1-Std.-Kerzen. Kennt zu jeder Zeit nur schon fertige Kerzen."""

    def __init__(self, h1, p=None):
        p = C.TAG | (p or {})
        h4 = group_hours(h1, 4)
        self.ende1, self.ende4 = [b["t"] + 3600 for b in h1], [b["t"] + 4 * 3600 for b in h4]
        c = [b["c"] for b in h1]
        self.atr = ind.atr([b["h"] for b in h1], [b["l"] for b in h1], c, C.ATR_LEN)
        self.adx = ind.adx([b["h"] for b in h1], [b["l"] for b in h1], c, C.ADX_LEN)
        self.e1, self.e4 = ind.ema(c, p["ema"]), ind.ema([b["c"] for b in h4], p["ema"])
        self.warm4 = 2 * p["ema"]
        self.rel, n, fenster = [], p["ruhe_tage"] * 24, []          # ATR in % und ihr Median ueber n Stunden
        pct = [a / x if a else None for a, x in zip(self.atr, c)]
        for i, x in enumerate(pct):
            if x is not None:
                bisect.insort(fenster, x)
                if len(fenster) > n:
                    fenster.pop(bisect.bisect_left(fenster, pct[i - n]))
            self.rel.append(x / fenster[len(fenster) // 2] if len(fenster) >= n else None)

    def stand(self, t):
        """Werte zum Zeitpunkt t oder None, solange die Vorgeschichte fehlt."""
        i, k = bisect.bisect_right(self.ende1, t) - 1, bisect.bisect_right(self.ende4, t) - 1
        if i < 0 or k < self.warm4 or self.rel[i] is None or t - self.ende1[i] >= 3600 or t - self.ende4[k] >= 4 * 3600:
            return None
        return dict(atr=self.atr[i], rel=self.rel[i], adx=self.adx[i], e1=self.e1[i], e4=self.e4[k])


def lauf(bars, i, g, umfeld, t):
    """Bewegung der letzten Stunde in Richtung g, gemessen an der ATR (1 Std.) des Coins. None, wenn Kurse fehlen."""
    u = umfeld.stand(t) if i is not None and i >= STUNDE else None
    return (bars[i]["c"] - bars[i - STUNDE]["c"]) * g / u["atr"] if u and u["atr"] else None


def runde_zahl(kurs, g):
    """Weg bis zur naechsten runden Zahl in Richtung g, z. B. Schritte von 2'500 bei Bitcoin um 60'000."""
    schritt = 2.5 * 10 ** (math.floor(math.log10(kurs)) - 1)
    return math.ceil(kurs / schritt) * schritt - kurs if g > 0 else kurs - math.floor(kurs / schritt) * schritt


def tag(bars, i, umfeld, btc, eth=None, p=None):
    """Daytrading-Signal auf der fertigen 5-Min-Kerze i oder None.

    btc, eth: (5-Min-Kerzen, Platz derselben Kerze darin oder None, Umfeld). Ohne eth gibt es dessen Punkt nicht.
    """
    p = C.TAG | (p or {})
    side = schub(bars, i, p)
    t = bars[i]["t"] + G
    if side is None or (not p["wochenende"] and datetime.fromtimestamp(t, tz=timezone.utc).weekday() >= 5):
        return None
    g, c, u = 1 if side == "LONG" else -1, bars[i]["c"], umfeld.stand(t)
    selbst, mit_btc = lauf(bars, i, g, umfeld, t), lauf(btc[0], btc[1], g, btc[2], t)
    if selbst is None or mit_btc is None:
        return None
    if (c - u["e1"]) * g <= 0 or (c - u["e4"]) * g <= 0 or u["rel"] >= 1 or selbst <= p["schub"] or mit_btc <= p["btc_schub"]:
        return None
    mit_eth = lauf(eth[0], eth[1], g, eth[2], t) if eth else None
    q, vol, vol_std = p["punkte"], volumen(bars, i, p["fenster"]), volumen(bars, i, STUNDE)
    punkte = [name for name, ok in (
        ("sehr ruhiger Markt davor", u["rel"] <= q["ruhe"]),
        ("viel Volumen in der ganzen Stunde", vol_std > q["volumen_stunde"]),
        ("Trend noch frisch", u["adx"] is not None and u["adx"] <= q["adx"]),
        ("Bitcoin besonders stark", mit_btc > q["btc_schub"]),
        ("Ethereum besonders stark", mit_eth is not None and mit_eth > q["eth_schub"]),
        ("Platz bis zur nächsten runden Zahl", runde_zahl(c, g) / u["atr"] > q["runde_zahl"])) if ok]
    if len(punkte) < p["punkte_min"]:
        return None
    risk = p["sl_atr"] * u["atr"]
    hoch = side == "LONG"
    return dict(side=side, entry=c, risk=risk, sl=c - g * risk, tp=c + g * p["rr"] * risk, rr=p["rr"], t=bars[i]["t"], ft=bars[i]["t"],
                tf=C.KRYPTO_MIN, max_h=p["max_h"], volumen=vol, punkte=len(punkte), strat="Daytrading-Schub", reasons=[
                    f"Kurs bricht {'über das Hoch' if hoch else 'unter das Tief'} der letzten {p['n'] // STUNDE} Stunden aus",
                    f"Volumen {vol:.1f}-mal so hoch wie üblich = viele machen mit",
                    f"Trend auf 1 Std. und 4 Std. zeigt nach {'oben' if hoch else 'unten'} (Kurs {'über' if hoch else 'unter'} EMA {p['ema']})",
                    "Bitcoin läuft gleichzeitig kräftig in dieselbe Richtung",
                    "Der Markt war vorher ruhig, die Bewegung ist also frisch",
                    f"Qualität {len(punkte)} von 6 Punkten: {', '.join(punkte)}"])


def fmt_price(x):
    if x >= 1000:
        s = f"{x:,.1f}"
    elif x >= 10:
        s = f"{x:,.2f}"
    else:
        s = f"{x:,.4f}"
    return s.replace(",", "'")
