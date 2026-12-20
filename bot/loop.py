"""Dauerlauf: prueft alle 15 Minuten selbst, statt sich auf GitHubs Zeitplan zu verlassen.

Laeuft hoechstens MAX_HOURS und endet in der Ruhezeit. GitHub startet ihn stuendlich neu,
ein laufender Dauerlauf blockiert dabei weitere Starts (concurrency im Workflow).
"""
import os
import subprocess
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import run  # noqa: E402
from trade import is_quiet  # noqa: E402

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


def main():
    start = time.time()
    step = C.TIMEFRAME_MIN * 60
    while True:
        now = time.time()
        if is_quiet(now):
            print("Ruhezeit, Dauerlauf endet")
            return
        try:
            run.main()
        except SystemExit as e:
            print(e)
        except Exception:  # noqa: BLE001
            traceback.print_exc()
        commit_state()
        nxt = (time.time() // step + 1) * step + OFFSET
        if nxt - start > MAX_HOURS * 3600:
            print("Maximale Laufzeit erreicht")
            return
        sys.stdout.flush()
        time.sleep(max(0, nxt - time.time()))


if __name__ == "__main__":
    main()
