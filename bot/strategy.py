"""Signal-Logik: Two Pole Oscillator + Trendfilter (EMA 200) + ADX + optional VWAP."""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import config as C
import indicators as ind

NY = ZoneInfo("America/New_York")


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
        ema_slow=C.EMA_SLOW, use_ema=C.USE_EMA, use_adx=C.USE_ADX, use_vwap=C.USE_VWAP, sl_atr=C.SL_ATR, rr=C.RR,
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
                      tpo=tp[i], adx=a[i], atr=at[i], reasons=reasons)
    return out


def fmt_price(x):
    if x >= 1000:
        s = f"{x:,.1f}"
    elif x >= 10:
        s = f"{x:,.2f}"
    else:
        s = f"{x:,.4f}"
    return s.replace(",", "'")
