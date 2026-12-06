#!/usr/bin/env python3
"""Baut den Windows-Installer dist/Stueck-der-Woche-<Version>-Setup.exe.

    python paket/windows/build_windows.py

Schritte:
    1. Python für Windows laden (python-build-standalone, mit Tkinter) und prüfen
    2. build/windows/programm mit der App füllen
    3. App-Symbol (.ico) aus app/icon.png erzeugen (braucht Pillow)
    4. Inno Setup (ISCC.exe) mit stueck-der-woche.iss aufrufen

Läuft nur unter Windows, weil es Inno Setup nur dort gibt.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tarfile
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BUILD = ROOT / "build" / "windows"

sys.path.insert(0, str(ROOT))
from app import VERSION  # noqa: E402

# Mitgeliefertes Python. Für eine neuere Version alle drei Werte anpassen
# (Prüfsumme steht auf der Release-Seite bei der Datei):
# https://github.com/astral-sh/python-build-standalone/releases
PY_RELEASE = "20261110"
PY_VERSION = "3.14.10"
PY_SHA256 = "32b6cf90a03e2bc15fda8d2ab7ff78c4870f138887d612932650ce764efaab8f"
PY_FILE = f"cpython-{PY_VERSION}+{PY_RELEASE}-x86_64-pc-windows-msvc-install_only_stripped.tar.gz"
PY_URL = f"https://github.com/astral-sh/python-build-standalone/releases/download/{PY_RELEASE}/{PY_FILE}"

# Was in den Ordner „programm“ kommt
PROGRAMM = ["app", "web", "stueck_der_woche.py", "LICENSE", "LIESMICH.md"]


def fetch_python() -> None:
    """Python laden (nur beim ersten Mal, danach liegt es in build/), prüfen und entpacken."""
    archive = ROOT / "build" / PY_FILE
    if not archive.exists():
        print(f"Lade Python {PY_VERSION} …")
        with urllib.request.urlopen(PY_URL, timeout=120) as r:
            archive.write_bytes(r.read())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    if digest != PY_SHA256:
        archive.unlink()
        sys.exit(f"Prüfsumme von {PY_FILE} stimmt nicht – Datei gelöscht, bitte erneut versuchen.")
    with tarfile.open(archive) as tf:
        tf.extractall(BUILD, filter="data")  # legt BUILD/python an


def copy_program() -> None:
    target = BUILD / "programm"
    target.mkdir(parents=True)
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc")
    for name in PROGRAMM:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, target / name, ignore=ignore)
        else:
            shutil.copy2(src, target / name)


def fetch_cacert() -> None:
    """Aktuelle Mozilla-Zertifikatsliste beilegen – für den ersten Start, bevor die App
    sich selbst eine frische lädt (siehe app/certs.py)."""
    from app.certs import CACERT_URL

    with urllib.request.urlopen(CACERT_URL, timeout=60) as r:
        data = r.read(2_000_000)
    if data.count(b"BEGIN CERTIFICATE") < 100:
        sys.exit("Die heruntergeladene Zertifikatsliste sieht nicht richtig aus.")
    (BUILD / "programm" / "cacert.pem").write_bytes(data)


def make_ico() -> None:
    """Windows-Symboldatei mit allen üblichen Größen aus dem großen PNG."""
    from PIL import Image

    sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    Image.open(ROOT / "app" / "icon.png").save(BUILD / "StueckDerWoche.ico", sizes=sizes)


def find_iscc() -> str:
    """ISCC.exe von Inno Setup suchen: Version 7 oder 6, für alle oder nur diesen Benutzer installiert."""
    found = shutil.which("ISCC")
    if found:
        return found
    for var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(var)
        if not base:
            continue
        for sub in ("Inno Setup 7", "Inno Setup 6", r"Programs\Inno Setup 7", r"Programs\Inno Setup 6"):
            exe = Path(base) / sub / "ISCC.exe"
            if exe.is_file():
                return str(exe)
    sys.exit("Inno Setup (ISCC.exe) nicht gefunden – bitte von https://jrsoftware.org installieren.")


def main() -> None:
    if sys.platform != "win32":
        sys.exit("Der Windows-Installer lässt sich nur unter Windows bauen (Inno Setup).")
    if BUILD.exists():
        shutil.rmtree(BUILD)  # immer frisch, damit keine alten Dateien mitwandern
    BUILD.mkdir(parents=True)
    fetch_python()
    copy_program()
    fetch_cacert()  # Zertifikatsliste beilegen, damit die App beim ersten Start HTTPS kann und die entsprechenden Dienste gleich funktionieren
    make_ico()
    (ROOT / "dist").mkdir(exist_ok=True)
    iss = HERE / "stueck-der-woche.iss"
    subprocess.run([find_iscc(), f"/DAppVersion={VERSION}", str(iss)], check=True)
    print(f"Fertig: {ROOT / 'dist'}")


if __name__ == "__main__":
    main()