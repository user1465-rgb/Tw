"""Gemeinsame Regeln fuer Backtest und Live-Bot: Filter, Ausstieg, Positionsgroesse."""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import config as C
from strategy import session_key, NY

ZH = ZoneInfo(C.TIMEZONE)


def gran():
    return C.TIMEFRAME_MIN * 60


def is_quiet(ts):
    z = datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(ZH)
    m = z.hour * 60 + z.minute
    start = C.QUIET_START_HOUR * 60 + getattr(C, "QUIET_START_MIN", 0)
    end = C.QUIET_END_HOUR * 60
    if start > end:
        return m >= start or m < end
    return start <= m < end


def swing_termin(close_t):
    """Wann ein Swing-Signal gemeldet wird: beim Kerzenschluss, in der Ruhezeit erst um 07:00."""
    while is_quiet(close_t):
        close_t += gran()
    return close_t


def swing_faellig(now, hours):
    """Letzter Termin vor 'now' und die Kerzen dazu: (Termin, [(Stunden, Kerzenschluss), ...]) oder None.

    Laengste Kerze zuerst, bei gleicher Laenge (um 07:00 die ganze Nacht) die neueste zuerst.
    """
    funde = {}
    for h in sorted(hours, reverse=True):
        s = h * 3600
        for close_t in range(int(now) // s * s, int(now) - 86400, -s):
            t = swing_termin(close_t)
            if t <= now:
                funde.setdefault(t, []).append((h, close_t))
    t = max(funde, default=0)
    return (t, funde[t]) if now - t <= C.SWING["spaet_h"] * 3600 else None


def allowed(sig, kind):
    """Darf dieses Signal gemeldet werden? (Ruhezeit, US-Handelsschluss)"""
    close_ts = sig["t"] + gran()
    if is_quiet(close_ts):
        return False
    if kind == "stock":
        ny = datetime.fromtimestamp(close_ts, tz=timezone.utc).astimezone(NY)
        if ny.hour * 60 + ny.minute > 15 * 60 + 30:   # keine neuen Trades in der letzten halben Stunde
            return False
    return True


def follow(bars, sig, kind, start=None):
    """Verfolgt einen Trade ab der Kerze nach dem Signal.

    Rueckgabe: None (noch offen) oder dict(reason, price, r, t)
    reason: TP, SL oder ZEIT. Werden SL und TP in derselben Kerze beruehrt, zaehlt SL (vorsichtig).
    """
    if sig.get("tp1"):
        return follow_tp(bars, sig)
    long = sig["side"] == "LONG"
    key = session_key(sig["t"], kind)
    start_t = sig.get("ft", sig["t"])      # ab welcher Kerze verfolgt wird (Ausbruch: Ende der 1-Std.-Kerze)
    max_h = sig.get("max_h", C.CRYPTO_MAX_HOURS)
    idx = [i for i, b in enumerate(bars) if b["t"] > start_t]
    for i in idx:
        b = bars[i]
        if kind == "stock" and session_key(b["t"], kind) != key:
            prev = bars[i - 1]
            return _res("ZEIT", prev["c"], sig, prev["t"])
        hit_sl = b["l"] <= sig["sl"] if long else b["h"] >= sig["sl"]
        hit_tp = b["h"] >= sig["tp"] if long else b["l"] <= sig["tp"]
        if hit_sl:
            return _res("SL", sig["sl"], sig, b["t"])
        if hit_tp:
            return _res("TP", sig["tp"], sig, b["t"])
        if kind == "crypto" and b["t"] - start_t >= max_h * 3600:      # echte Zeit, auch bei Datenluecken
            return _res("ZEIT", b["c"], sig, b["t"])
        if kind == "stock":
            ny = datetime.fromtimestamp(b["t"] + gran(), tz=timezone.utc).astimezone(NY)
            if ny.hour >= 16 or (ny.hour == 15 and ny.minute > 45):
                return _res("ZEIT", b["c"], sig, b["t"])
    return None


def tp1_time(bars, sig):
    """Zeitpunkt, an dem Ziel 1 erreicht wurde (oder None)."""
    r = _walk(bars, sig)
    return r[0]


def follow_tp(bars, sig):
    """Trade mit Teilgewinn verfolgen. Rueckgabe None (offen) oder dict(reason, price, r, t).

    reason: SL (vor Ziel 1), BE (Rest nach Ziel 1 auf Einstieg gestoppt), TP2, ZEIT.
    r ist das Gesamtergebnis beider Teile in R.
    """
    return _walk(bars, sig)[1]


def _walk(bars, sig):
    long = sig["side"] == "LONG"
    share = C.TP1_SHARE
    start_t = sig.get("ft", sig["t"])
    max_h = sig.get("max_h", 72)
    R = lambda p: ((p - sig["entry"]) if long else (sig["entry"] - p)) / sig["risk"]  # noqa: E731
    t1 = None
    stop = sig["sl"]
    idx = [i for i, b in enumerate(bars) if b["t"] > start_t]
    for i in idx:
        b = bars[i]
        if (b["l"] <= stop) if long else (b["h"] >= stop):
            if t1 is None:
                return t1, dict(reason="SL", price=stop, r=-1.0, t=b["t"])
            return t1, dict(reason="BE", price=stop, r=share * R(sig["tp1"]) + (1 - share) * R(stop), t=b["t"])
        if t1 is None and ((b["h"] >= sig["tp1"]) if long else (b["l"] <= sig["tp1"])):
            t1 = b["t"]
            stop = sig["entry"]
        if t1 is not None and ((b["h"] >= sig["tp"]) if long else (b["l"] <= sig["tp"])):
            return t1, dict(reason="TP2", price=sig["tp"], r=share * R(sig["tp1"]) + (1 - share) * R(sig["tp"]), t=b["t"])
        if b["t"] - start_t >= max_h * 3600:
            done = share * R(sig["tp1"]) if t1 is not None else 0.0
            rest = (1 - share) if t1 is not None else 1.0
            return t1, dict(reason="ZEIT", price=b["c"], r=done + rest * R(b["c"]), t=b["t"])
    return t1, None


def _res(reason, price, sig, t):
    move = price - sig["entry"] if sig["side"] == "LONG" else sig["entry"] - price
    return dict(reason=reason, price=price, r=move / sig["risk"], t=t)


def cost_r(sig, kind):
    return C.COST_PCT[kind] / 100 * sig["entry"] / sig["risk"]


def position(sig):
    """Positionsgroesse fuer 1 % Risiko, begrenzt auf Konto x Hebel."""
    risk_usd = C.ACCOUNT_USD * C.RISK_PCT / 100
    qty = risk_usd / sig["risk"]
    cap = C.ACCOUNT_USD * C.MAX_LEVERAGE / sig["entry"]
    capped = qty > cap
    qty = min(qty, cap)
    return dict(qty=qty, notional=qty * sig["entry"], risk_usd=qty * sig["risk"], capped=capped)
