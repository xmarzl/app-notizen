#!/usr/bin/env python3
"""Trägt die https-Rückkehr-Adresse der Handy-Anmeldung beim Authelia-Client notizen-app ein.

Grund (30.11.2026): Chrome blockiert die automatische Weiterleitung von Authelia auf das
App-Schema. Die Seite https://<Domain>/oauth-callback reicht code und state mit einem
Fingertipp an die App weiter. Authelia muss diese Adresse als redirect_uri kennen.

Läuft auf dem Server als root:
  python3 authelia_rueckweg_notizen.py <Domain> pruefen    Testdatei schreiben, validieren.
  python3 authelia_rueckweg_notizen.py <Domain> anwenden   Wie pruefen, dann sichern, ersetzen, neu starten.

Gibt nie Inhalt der Konfiguration aus. Der Neustart beendet alle Sitzungen:
Vorher ausdrücklich Go von Marcell holen. Bei ungesundem Start wird die Sicherung zurückgespielt.
"""
import shutil
import subprocess
import sys
import time

domain = sys.argv[1]
modus = sys.argv[2] if len(sys.argv) > 2 else "pruefen"
D = "/opt/webmail/authelia"
P = f"{D}/configuration.yml"
T = f"{D}/configuration.nz-rueckweg-test.yml"
NEU = f"https://{domain}/oauth-callback"
ALT = "com.breathworkspace.notizen:/oauthredirect"

zeilen = open(P, encoding="utf-8").read().split("\n")

start = [i for i, z in enumerate(zeilen) if z.strip() == "- client_id: 'notizen-app'"]
if len(start) != 1:
    print(f"FEHLER: {len(start)} Treffer für den Client, erwartet 1")
    sys.exit(1)
von = start[0]
einzug = len(zeilen[von]) - len(zeilen[von].lstrip())
bis = len(zeilen)
for i in range(von + 1, len(zeilen)):
    z = zeilen[i]
    if z.strip() and (len(z) - len(z.lstrip())) <= einzug:
        bis = i
        break
block = zeilen[von:bis]

if any(NEU in z for z in block):
    print("Rückkehr-Adresse ist schon eingetragen, nichts geändert")
    sys.exit(0)
pos = [i for i, z in enumerate(block) if ALT in z]
if len(pos) != 1:
    print(f"FEHLER: {len(pos)} Treffer für die alte Rückkehr-Adresse, erwartet 1")
    sys.exit(1)
innen = " " * (len(block[pos[0]]) - len(block[pos[0]].lstrip()))
block.insert(pos[0] + 1, f"{innen}- '{NEU}'")
zeilen[von:bis] = block

open(T, "w", encoding="utf-8").write("\n".join(zeilen))
shutil.copymode(P, T)

r = subprocess.run(
    ["docker", "exec", "authelia", "authelia", "config", "validate",
     "--config", "/config/configuration.nz-rueckweg-test.yml"],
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

sicherung = f"{P}.bak-nz-rueckweg-{time.strftime('%Y%m%d-%H%M%S')}"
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
