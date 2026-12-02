# Auftrag Session App (Android)

## Rolle
- Du arbeitest nur in `app-notizen`. Kein Web, kein Server.
- Gemeinsamer Code liegt in `../kern-notizen`. Änderung dort: eigener Commit im Kern, dann Tests in App und Web.
- Orchestrator ist Claude. z.ai baut Funktion und Gerüst. Claude prüft und gestaltet.
- z.ai-Ablauf: Skill `zai-schleuse`, dann `zai-auftrag start` mit dem kleinsten Modell für das Gerüst. Anpassungen mit höherem Modell per `nacharbeit`.

## Stand
- Editor neu (AppFlowy), Status, Export, Auto-Links sind gebaut und getestet.
- APK ist gebaut, aber nicht installiert.
- Handy-Test fehlt: Einfügen aus Notion, Shift+Enter-Ersatz, Toolbar, Links antippen, Telefon antippen.

## Reihenfolge
1. Marcell fragen, ob die APK installiert werden darf. Erst dann `adb install -r`.
2. Handy-Test mit Marcell. Befunde als Liste.
3. Offene Stufe-4-Funktionen (je ein z.ai-Auftrag): Erinnerungen, Teilen aus anderen Apps als neue Notiz, Tags-Oberfläche, Archiv-Ansicht, Papierkorb-Ansicht.
4. Authelia-Login am Handy bestätigen (offen seit dem Task-Affinity-Fix).

## Regeln
- Jeder fertige Schritt sofort committen. Kein Push.
- Nie eine APK installieren, während die App oder Firefox vorn ist.
- Nur aus `main` ausliefern. Vor dem Ende alles nach `main` bringen. Kein Code bleibt in einem versteckten Worktree.
