"""Dauerlauf: prueft alle 5 Minuten selbst, statt sich auf GitHubs Zeitplan zu verlassen.

Laeuft hoechstens MAX_HOURS (GitHub erlaubt max. 6 Std. pro Job) und startet sich dann
selbst neu (workflow_dispatch). In der Ruhezeit sendet run.py nichts. Der Zeitplan im
Workflow ist nur noch Reserve, falls die Kette einmal abreisst.
"""
import json
import os
import subprocess
import sys
import time
import traceback
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import run  # noqa: E402

MAX_HOURS = 5.75
OFFSET = 45          # Sekunden nach Kerzenschluss warten, bis die Daten da sind


def commit_state():
    subprocess.run(["git", "add", "state/"], check=False)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
        subprocess.run(["git", "commit", "-qm", "Zustand aktualisiert"], check=False)
        for _ in range(3):
            if subprocess.run(["git", "push", "-q"]).returncode == 0:
                return
            subprocess.run(["git", "pull", "-q", "--rebase"], check=False)


def wichtig():
    """Was sofort gesichert werden muss: offene Trades und Meldungen, ohne die laufend nachgefuehrten Kurse."""
    st = run.load_state()
    return json.dumps([{k: {x: y for x, y in a.items() if x != "kurs"} for k, a in st["active"].items()},
                       st["sent"], st.get("ausgang"), st.get("daily_day"), st.get("last_report")], sort_keys=True)


def restart():
    token = os.environ.get("GH_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        return
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/workflows/signale.yml/dispatches",
        data=json.dumps({"ref": "main", "inputs": {"force": "1"}}).encode(), method="POST",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    try:
        urllib.request.urlopen(req, timeout=30).read()
        print("Nachfolger gestartet")
    except Exception as e:  # noqa: BLE001
        print(f"Neustart fehlgeschlagen: {e}")


def already_running():
    """Laeuft schon ein aelterer Dauerlauf? Dann beendet sich dieser Lauf still.

    Nachfolger eines Dauerlaufs starten mit FORCE=1 und fragen hier nicht; sie warten in der
    concurrency-Gruppe des Workflows, bis der Vorgaenger fertig ist.
    """
    token = os.environ.get("GH_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    me = os.environ.get("GITHUB_RUN_ID")
    if not token or not repo:
        return False
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/workflows/signale.yml/runs?status=in_progress&per_page=20",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    try:
        runs = json.loads(urllib.request.urlopen(req, timeout=30).read())["workflow_runs"]
    except Exception as e:  # noqa: BLE001
        print(f"Pruefung fehlgeschlagen ({e}), laufe trotzdem")
        return False
    for r in runs:
        if str(r["id"]) == me:
            continue
        if int(r["id"]) < int(me or 0):
            return True
    return False


def _tree(ref):
    return subprocess.run(["git", "rev-parse", f"{ref}:bot"], capture_output=True, text=True).stdout.strip()


START_TREE = _tree("HEAD")   # Stand des Codes, mit dem dieser Lauf gestartet ist


def code_changed():
    """Wurde der Bot-Code auf main geaendert? Dann neu starten, damit er sofort gilt.

    Verglichen wird mit dem Stand beim Start (nicht mit HEAD: ein git pull beim Speichern
    des Zustands holt neuen Code ins Verzeichnis, Python laeuft aber noch mit dem alten).
    """
    if subprocess.run(["git", "fetch", "-q", "origin", "main"]).returncode != 0:
        return False
    b = _tree("FETCH_HEAD")
    return bool(START_TREE and b and START_TREE != b)


def main():
    if os.environ.get("FORCE") != "1" and already_running():
        print("Dauerlauf laeuft bereits, nichts zu tun")
        return
    start = time.time()
    step = C.KRYPTO_MIN * 60
    gespeichert = None
    while True:
        try:
            run.main()
        except SystemExit as e:
            print(e)
        except Exception:  # noqa: BLE001
            traceback.print_exc()
        if wichtig() != gespeichert or time.time() % 900 < step:      # sonst reicht einmal je Viertelstunde
            commit_state()
            gespeichert = wichtig()
        if code_changed():
            print("Neuer Code auf main, starte neu")
            restart()
            return
        nxt = (time.time() // step + 1) * step + OFFSET
        if nxt - start > MAX_HOURS * 3600:
            print("Maximale Laufzeit erreicht, starte Nachfolger")
            restart()
            return
        sys.stdout.flush()
        time.sleep(max(0, nxt - time.time()))


if __name__ == "__main__":
    main()
