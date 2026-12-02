# app-notizen

Notizen-App für Android, gebaut mit Flutter.
Lokal zuerst (SQLite), Abgleich mit dem eigenen Notizen-Server.

## Bauen
Voraussetzung: Flutter SDK und `kern-notizen` im Nachbarordner.

```
flutter pub get
flutter build apk --release \
  --dart-define=SERVER_URL=https://<DOMAIN> \
  --dart-define=OIDC_ISSUER=https://<DOMAIN> \
  --dart-define=OIDC_CLIENT_ID=<CLIENT-ID>
```

## Teil des Notizen-Systems
| Repo | Inhalt |
|---|---|
| `app-notizen` | Android-App (Hülle: Start, Build) |
| `web-notizen` | Browser-Version (Hülle: Start, Build) |
| `kern-notizen` | Gemeinsamer Flutter-Code: Seiten, Daten, Sync, Login, Editor |
| `backend-notizen` | Server: Fastify, TypeScript, PostgreSQL |

`app-notizen` und `web-notizen` binden `kern-notizen` per Pfad ein (`path: ../kern-notizen`).
Beide Repos müssen nebeneinander im selben Ordner liegen.
Konfiguration nur über Umgebungsvariablen oder `--dart-define`. Keine Hosts, IPs oder Tokens im Repo.

## Lizenz
Lizenz: [PolyForm Noncommercial 1.0.0](LICENSE).

| Nutzung | Erlaubt? |
|---|---|
| Privat, Hobby, Lernen | ✅ ja |
| Ändern und weitergeben, nicht kommerziell | ✅ ja |
| Verkaufen, kommerziell vertreiben, in kommerzielle Produkte einbauen | 🔴 nein, nur mit eigener Lizenz |

Kommerzielle Lizenz: Anfrage per Issue in diesem Repo.

Hinweis: Die Lizenz ist quelloffen (Source available), aber keine OSI-Open-Source-Lizenz.
Grund: Das Verbot der kommerziellen Nutzung widerspricht der Open-Source-Definition.

Die Schrift Roboto liegt unter Apache License 2.0 (`fonts/Roboto_LICENSE.txt`).
