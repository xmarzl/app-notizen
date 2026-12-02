# CLAUDE.md — app-notizen

## Was das ist
- Android-App der Notizen. Flutter. Lokal zuerst (SQLite), Sync mit dem Server.
- Eines von vier getrennten Systemen. Gemeinsamer Code liegt in `../kern-notizen`.

## Grenze
- Spricht nur mit der API von `backend-notizen`. Kein Server-Code hier.
- Kein Web-Code hier. Der Ordner `web/` ist entfernt.
- Hier liegt nur die Hülle: Start (`lib/main.dart`), Plattform-Ordner, Build und Auslieferung.
- Aller Code (Seiten, Daten, Sync, Login, Editor) liegt in `../kern-notizen`. Änderungen dort machen.
- `deploy/` enthält nur den Authelia-Rückweg der App (`app-callback`, Skripte).

## Regeln
- Keine echten Hosts, IPs, Tokens im Repo. Konfiguration über `--dart-define`.
- APK: `flutter build apk --release --dart-define=SERVER_URL=… --dart-define=OIDC_ISSUER=… --dart-define=OIDC_CLIENT_ID=notizen-app`.
- Nie eine APK installieren, solange Marcell die App oder Firefox vorn hat. Vorher fragen.
- Nur Firefox zum Testen im Browser. Kein Chrome.
- Jeder fertige Schritt sofort committen. Kein Push ohne Auftrag.
- Sync-Regel und Konflikt nie ändern ohne Rücksprache mit Marcell.
- Design der App baut Claude. z.ai baut Funktion und Struktur.
