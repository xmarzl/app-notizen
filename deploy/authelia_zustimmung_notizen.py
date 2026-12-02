#!/usr/bin/env python3
"""Stellt die Zustimmung des Authelia-Clients notizen-app von implicit auf pre-configured um.

Grund (30.11.2026): Öffentliche Clients (Handy-App) dürfen bei Authelia nicht mit stiller
Zustimmung (implicit) arbeiten. Authelia zeigt die Seite „annehmen“, danach bricht der Ablauf
mit „session does not appear to be valid for explicit consent“. Mit pre-configured fragt
Authelia einmal und merkt sich die Zustimmung ein Jahr.

Läuft auf dem Server als root:
  python3 authelia_zustimmung_notizen.py pruefen    Testdatei schreiben, mit Authelia validieren.
  python3 authelia_zustimmung_notizen.py anwenden   Wie pruefen, dann sichern, ersetzen, neu starten.

Gibt nie Inhalt der Konfiguration aus. Der Neustart beendet alle Sitzungen:
Vorher ausdrücklich Go von Marcell holen. Bei ungesundem Start wird die Sicherung zurückgespielt.
"""
import shutil
import subprocess
import sys
import time

modus = sys.argv[1] if len(sys.argv) > 1 else "pruefen"
D = "/opt/webmail/authelia"
P = f"{D}/configuration.yml"
T = f"{D}/configuration.nz-zustimmung-test.yml"

zeilen = open(P, encoding="utf-8").read().split("\n")

start = [i for i, z in enumerate(zeilen) if z.strip() == "- client_id: 'notizen-app'"]
if len(start) != 1:
    print(f"FEHLER: {len(start)} Treffer für den Client, erwartet 1")
    sys.exit(1)
von = start[0]
einzug = len(zeilen[von]) - len(zeilen[von].lstrip())
# Ende des Client-Blocks: nächste Zeile mit gleichem oder kleinerem Einzug, die nicht leer ist.
bis = len(zeilen)
for i in range(von + 1, len(zeilen)):
    z = zeilen[i]
    if z.strip() and (len(z) - len(z.lstrip())) <= einzug:
        bis = i
        break
block = zeilen[von:bis]

pos = [i for i, z in enumerate(block) if z.strip().startswith("consent_mode:")]
if len(pos) != 1:
    print(f"FEHLER: {len(pos)} Zeilen consent_mode im Client, erwartet 1")
    sys.exit(1)
if any(z.strip().startswith("pre_configured_consent_duration:") for z in block):
    print("Dauer ist schon gesetzt, nichts geändert")
    sys.exit(0)
innen = " " * (len(block[pos[0]]) - len(block[pos[0]].lstrip()))
block[pos[0] : pos[0] + 1] = [
    f"{innen}consent_mode: 'pre-configured'",
    f"{innen}pre_configured_consent_duration: '1y'",
]
zeilen[von:bis] = block

open(T, "w", encoding="utf-8").write("\n".join(zeilen))
shutil.copymode(P, T)

r = subprocess.run(
    ["docker", "exec", "authelia", "authelia", "config", "validate",
     "--config", "/config/configuration.nz-zustimmung-test.yml"],
    capture_output=True, text=True)
fehler = [l[:200] for l in (r.stdout + r.stderr).splitlines() if "error" in l.lower()]
print("validate exit", r.returncode)
for l in fehler[:6]:
    print("  ", l)
if r.returncode != 0:
    sys.exit(1)

if modus != "anwenden":
    print("Nur geprüft, nichts ersetzt. Testdatei:", T)
    sys.exit(0)

sicherung = f"{P}.bak-nz-zustimmung-{time.strftime('%Y%m%d-%H%M%S')}"
shutil.copy2(P, sicherung)
shutil.move(T, P)
print("Sicherung", sicherung)
subprocess.run(["docker", "restart", "authelia"], check=True, capture_output=True)
ok = False
for _ in range(30):
    time.sleep(2)
    st = subprocess.run(
        ["docker", "inspect", "authelia", "--format", "{{.State.Health.Status}}"],
        capture_output=True, text=True).stdout.strip()
    if st == "healthy":
        ok = True
        break
if ok:
    print("authelia healthy")
else:
    print("authelia NICHT gesund, spiele Sicherung zurück")
    shutil.copy2(sicherung, P)
    subprocess.run(["docker", "restart", "authelia"], capture_output=True)
    sys.exit(1)
