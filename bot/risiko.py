"""Kontoregeln fuer Spot und Futures: darf ein Trade eroeffnet werden, und wie gross?

Der Live-Bot benutzt davon nur hebel() fuer die Angabe in der Meldung. Keine Boersenanbindung.
"""
from dataclasses import dataclass

import config as C


@dataclass(frozen=True)
class Handelsart:
    name: str
    short: bool                  # Short erlaubt?
    max_gesamt: float            # Summe aller Positionen hoechstens Konto x diesem Wert
    max_hebel: int               # Hebel einer einzelnen Position (isolierte Margin); 1 = kein Hebel
    kosten: float                # % vom Positionswert, hin und zurueck
    funding: bool


SPOT = Handelsart("Spot", False, 1.0, 1, C.KOSTEN_SPOT, False)
FUTURES = Handelsart("Futures", True, 2.0, 5, C.KOSTEN_FUTURES, True)
MAX_JE_RICHTUNG = 4              # BTC, ETH und SOL laufen fast gleich: hoechstens so viele Longs bzw. Shorts zugleich
ERHALTUNG = 0.01                 # Erhaltungsmarge, vorsichtig angenommen (haengt von der Boerse ab)
PUFFER = 2.0                     # Liquidation muss mindestens doppelt so weit weg sein wie der Stop


def hebel(sig, art):
    """Groesster erlaubter Hebel, bei dem die Liquidation weit genug hinter dem Stop liegt."""
    stop = abs(sig["entry"] - sig["sl"]) / sig["entry"]
    return max(1, min(art.max_hebel, int(1 / (PUFFER * stop + ERHALTUNG))))


def pruefen(sig, art, offen, konto, risiko_pct):
    """offen: Liste offener Trades mit side und notional. Rueckgabe: dict mit Groesse oder dict(grund=...) bei Ablehnung."""
    if sig["side"] == "SHORT" and not art.short:
        return dict(grund="Short geht mit Spot nicht")
    stop = (sig["entry"] - sig["sl"]) * (1 if sig["side"] == "LONG" else -1)
    if stop <= 0:
        return dict(grund="Stop-Loss fehlt oder liegt auf der falschen Seite")
    if sum(t["side"] == sig["side"] for t in offen) >= MAX_JE_RICHTUNG:
        return dict(grund=f"schon {MAX_JE_RICHTUNG} Trades in diese Richtung offen")
    frei = konto * art.max_gesamt - sum(t["notional"] for t in offen)
    if frei <= 0:
        return dict(grund="kein Kapital frei")
    wunsch = konto * risiko_pct / 100 / stop * sig["entry"]
    leer = min(wunsch, konto * art.max_gesamt)          # so gross waere er ohne andere offene Trades
    if frei < leer / 2:          # lieber kein Trade als ein winziger
        return dict(grund="zu wenig Kapital frei")
    notional = min(wunsch, frei)
    h = hebel(sig, art)
    return dict(qty=notional / sig["entry"], notional=notional, risk_usd=notional * stop / sig["entry"], hebel=h,
                margin=notional / h, kosten_usd=notional * art.kosten / 100, capped=notional < wunsch)
