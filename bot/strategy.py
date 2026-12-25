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


def breakout(bars, p=None):
    """Trend-Ausbruch auf 1-Std.-Kerzen (Donchian): Schlusskurs ueber dem Hoch der letzten N Stunden
    und ueber der EMA 200 -> Long; umgekehrt Short. Nur die letzte Kerze ist relevant fuer den Live-Bot,
    berechnet wird aber fuer alle (Backtest)."""
    p = dict(n=C.BO_LOOKBACK, ema=C.BO_EMA, sl_atr=C.BO_SL_ATR, rr=C.BO_RR) | (p or {})
    h = [b["h"] for b in bars]
    l = [b["l"] for b in bars]
    c = [b["c"] for b in bars]
    e = ind.ema(c, p["ema"])
    at = ind.atr(h, l, c, C.ATR_LEN)
    out = [None] * len(bars)
    for i in range(max(p["n"], p["ema"]), len(bars)):
        hh = max(h[i - p["n"]:i])
        ll = min(l[i - p["n"]:i])
        long = c[i] > hh and c[i] > e[i]
        short = c[i] < ll and c[i] < e[i]
        if not (long or short) or at[i] is None:
            continue
        risk = p["sl_atr"] * at[i]
        sg = 1 if long else -1
        reasons = [
            f"Schlusskurs {'über dem Hoch' if long else 'unter dem Tief'} der letzten {p['n']} Stunden "
            f"({fmt_price(hh if long else ll)}) = Ausbruch",
            f"Kurs {'über' if long else 'unter'} EMA {p['ema']} (1 Std.) = Trend zeigt nach {'oben' if long else 'unten'}",
            f"Stop-Loss {p['sl_atr']:g} x ATR (1 Std., {fmt_price(at[i])}), Ziel {p['rr']:g} x Risiko",
        ]
        out[i] = dict(side="LONG" if long else "SHORT", entry=c[i], sl=c[i] - sg * risk, tp=c[i] + sg * p["rr"] * risk,
                      risk=risk, idx=i, t=bars[i]["t"], atr=at[i], reasons=reasons, rr=p["rr"],
                      strat="Trend-Ausbruch", tf=60, max_h=C.BO_MAX_HOURS)
    return out


def group_hours(bars1h, hours):
    """1-Std.-Kerzen zu 2- oder 4-Std.-Kerzen (UTC-Raster). Unvollstaendige Gruppen werden verworfen."""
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


def breakout_tp(bars, p):
    """Trend-Ausbruch mit Teilgewinn auf 2- oder 4-Std.-Kerzen.

    Long: Schlusskurs ueber dem Hoch der letzten n Kerzen und ueber der EMA 200; Short umgekehrt.
    Stop 2 x ATR. Ziel 1 (halbe Position) 1.5 x ATR, danach Stop auf Einstieg; Ziel 2 (Rest) 6 x ATR.
    """
    h = [b["h"] for b in bars]
    l = [b["l"] for b in bars]
    c = [b["c"] for b in bars]
    e = ind.ema(c, p["ema"])
    at = ind.atr(h, l, c, C.ATR_LEN)
    out = [None] * len(bars)
    hrs = p["hours"]
    for i in range(max(p["n"], p["ema"]), len(bars)):
        hh = max(h[i - p["n"]:i])
        ll = min(l[i - p["n"]:i])
        long = c[i] > hh and c[i] > e[i]
        short = c[i] < ll and c[i] < e[i]
        if not (long or short) or at[i] is None:
            continue
        sg = 1 if long else -1
        risk = p["sl_atr"] * at[i]
        if "tp_atr" in p:   # ein Ziel
            reasons = [
                f"Schlusskurs {'über dem Hoch' if long else 'unter dem Tief'} der letzten {p['n']} Kerzen "
                f"({p['n'] * hrs} Std., {fmt_price(hh if long else ll)}) = Ausbruch",
                f"Kurs {'über' if long else 'unter'} EMA {p['ema']} ({hrs}-Std.-Kerzen) = Trend zeigt nach {'oben' if long else 'unten'}",
                f"Stop-Loss {p['sl_atr']:g} x ATR ({fmt_price(at[i])}), Ziel nah bei {p['tp_atr']:g} x ATR "
                f"(wird im Test in ~70 % der Fälle erreicht)",
            ]
            out[i] = dict(side="LONG" if long else "SHORT", entry=c[i], sl=c[i] - sg * risk,
                          tp=c[i] + sg * p["tp_atr"] * at[i], risk=risk, idx=i, t=bars[i]["t"], atr=at[i],
                          reasons=reasons, rr=round(p["tp_atr"] / p["sl_atr"], 2),
                          strat=f"Trend-Ausbruch {hrs} Std.", tf=hrs * 60, max_h=p["max_h"])
            continue
        tp1 = c[i] + sg * p["tp1_atr"] * at[i]
        tp2 = c[i] + sg * p["tp2_atr"] * at[i]
        reasons = [
            f"Schlusskurs {'über dem Hoch' if long else 'unter dem Tief'} der letzten {p['n']} Kerzen "
            f"({p['n'] * hrs} Std., {fmt_price(hh if long else ll)}) = Ausbruch",
            f"Kurs {'über' if long else 'unter'} EMA {p['ema']} ({hrs}-Std.-Kerzen) = Trend zeigt nach {'oben' if long else 'unten'}",
            f"Stop-Loss {p['sl_atr']:g} x ATR ({fmt_price(at[i])}). Ziel 1 nah ({p['tp1_atr']:g} x ATR) für die hohe Trefferquote, "
            f"Ziel 2 weit ({p['tp2_atr']:g} x ATR), damit grosse Trends mitgenommen werden",
        ]
        out[i] = dict(side="LONG" if long else "SHORT", entry=c[i], sl=c[i] - sg * risk, tp=tp2, tp1=tp1,
                      risk=risk, idx=i, t=bars[i]["t"], atr=at[i], reasons=reasons,
                      rr=round(p["tp2_atr"] / p["sl_atr"], 2), rr1=round(p["tp1_atr"] / p["sl_atr"], 2),
                      strat=f"Trend-Ausbruch {hrs} Std.", tf=hrs * 60, max_h=p["max_h"])
    return out


def fmt_price(x):
    if x >= 1000:
        s = f"{x:,.1f}"
    elif x >= 10:
        s = f"{x:,.2f}"
    else:
        s = f"{x:,.4f}"
    return s.replace(",", "'")
