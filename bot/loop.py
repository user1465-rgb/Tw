"""Dauerlauf: prueft alle 15 Minuten selbst, statt sich auf GitHubs Zeitplan zu verlassen.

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
    subprocess.run(["git", "add", "state/state.json"], check=False)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
        subprocess.run(["git", "commit", "-qm", "Zustand aktualisiert"], check=False)
        for _ in range(3):
            if subprocess.run(["git", "push", "-q"]).returncode == 0:
                return
            subprocess.run(["git", "pull", "-q", "--rebase"], check=False)


def restart():
    token = os.environ.get("GH_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        return
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/workflows/signale.yml/dispatches",
        data=json.dumps({"ref": "main"}).encode(), method="POST",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    try:
        urllib.request.urlopen(req, timeout=30).read()
        print("Nachfolger gestartet")
    except Exception as e:  # noqa: BLE001
        print(f"Neustart fehlgeschlagen: {e}")


def main():
    start = time.time()
    step = C.TIMEFRAME_MIN * 60
    while True:
        try:
            run.main()
        except SystemExit as e:
            print(e)
        except Exception:  # noqa: BLE001
            traceback.print_exc()
        commit_state()
        nxt = (time.time() // step + 1) * step + OFFSET
        if nxt - start > MAX_HOURS * 3600:
            print("Maximale Laufzeit erreicht, starte Nachfolger")
            restart()
            return
        sys.stdout.flush()
        time.sleep(max(0, nxt - time.time()))


if __name__ == "__main__":
    main()
