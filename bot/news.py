"""News-Pause: keine Signale rund um wichtige US-Termine und Quartalszahlen.

- Wirtschaftstermine (Zinsentscheid, Inflation, Arbeitsmarkt ...) aus dem oeffentlichen
  ForexFactory-Kalender: nur USD und hohe Wichtigkeit. Pause 30 Min vorher bis 60 Min nachher (alle Maerkte).
- Quartalszahlen (Nasdaq-Kalender): keine Signale fuer diese Aktie am Tag der Zahlen und am Tag danach.
Klappt ein Abruf nicht, laeuft der Bot normal weiter (steht im Log).
"""
import time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import data

NY = ZoneInfo("America/New_York")
BEFORE, AFTER = 30 * 60, 60 * 60


def _macro():
    rows = data._get("https://nfs.faireconomy.media/ff_calendar_thisweek.json", tries=2)
    out = []
    for r in rows:
        if r.get("country") == "USD" and r.get("impact") == "High":
            try:
                out.append([int(datetime.fromisoformat(r["date"]).timestamp()), r.get("title", "")])
            except (KeyError, ValueError):
                pass
    return out


def _earnings(day):
    d = data._get("https://api.nasdaq.com/api/calendar/earnings", {"date": day.isoformat()}, tries=2)
    rows = ((d or {}).get("data") or {}).get("rows") or []
    return sorted({r.get("symbol", "").upper() for r in rows if r.get("symbol")})


def refresh(st):
    """Einmal pro Tag (bzw. bei Fehler jede Stunde neu versuchen) die Termine holen."""
    today = datetime.now(NY).date()
    n = st.setdefault("news", {})
    if n.get("date") == today.isoformat() and (not n.get("errors") or time.time() - n.get("tried", 0) < 3600):
        return n
    n.update(date=today.isoformat(), tried=time.time(), errors=[])
    try:
        n["macro"] = _macro()
    except Exception as e:  # noqa: BLE001
        n["errors"].append(f"Wirtschaftskalender: {e}")
        n.setdefault("macro", [])
    earn = set()
    prev = today - timedelta(days=1)
    while prev.weekday() >= 5:
        prev -= timedelta(days=1)
    for day in (today, prev):
        try:
            earn |= set(_earnings(day))
        except Exception as e:  # noqa: BLE001
            n["errors"].append(f"Quartalszahlen {day}: {e}")
    n["earnings"] = sorted(earn)
    for e in n["errors"]:
        print("News-Pause:", e)
    return n


def blocked(st, kind, symbol, ts):
    """Gibt einen Grund zurueck, wenn jetzt kein Signal gesendet werden soll, sonst None."""
    n = st.get("news") or {}
    for t, title in n.get("macro", []):
        if t - BEFORE <= ts <= t + AFTER:
            return f"US-Termin: {title}"
    if kind == "stock" and symbol.upper() in set(n.get("earnings", [])):
        return "Quartalszahlen"
    return None
