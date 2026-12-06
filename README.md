# Stück der Woche

Eine kleine App für den Musikunterricht: Sie erstellt Übersichtsblätter (DIN A5)
zu einem Musikstück, mit Titel, Angaben, Porträt (Wikimedia Commons), einem
KI-Vorschlag für den Infotext und Codes für YouTube, Spotify und Apple Music.
Die Blätter lassen sich als PDF ausgeben, einzeln oder zu zweit auf A4.

## Herunterladen

Unter **[Releases](../../releases/latest)**:

- **Mac:** `Stueck-der-Woche-<Version>.dmg` öffnen und die App doppelklicken, sie
  kopiert sich selbst nach „Programme“. Beim ersten Öffnen eventuell unter
  Systemeinstellungen → Datenschutz & Sicherheit „Dennoch öffnen“ wählen.
- **Linux (z. B. CachyOS/Arch):** `stueck-der-woche-<Version>.zip` entpacken und im
  Ordner `bash install.sh` ausführen.
- **Windows 10/11:** `Stueck-der-Woche-<Version>-Setup.exe` ausführen. Meldet Windows
  „Der Computer wurde durch Windows geschützt“: „Weitere Informationen“ → „Trotzdem ausführen“.

Installierte Apps melden neue Versionen selbst und spielen sie auf Wunsch ein.

## Gut zu wissen

- Läuft auf dem eigenen Rechner und braucht nur Python 3. Auf dem Mac installiert
  die App es bei Bedarf, unter Windows ist es im Installationsprogramm dabei.
- API-Schlüssel (YouTube, Spotify, KI) bleiben auf dem eigenen Rechner.
- Die App antwortet nur ihrem eigenen Fenster. Die Schriften liegen bei, Google
  Fonts wird nicht abgefragt.
- Ausführliche Anleitung: [LIESMICH.md](LIESMICH.md) · Änderungen: [NEUERUNGEN.md](NEUERUNGEN.md)

## Lizenz

Copyright © 2026 BeaverMusic

Lizenziert unter der **European Union Public Licence (EUPL) v. 1.2**, siehe
[LICENSE](LICENSE). Die App darf genutzt, verändert und weitergegeben werden;
wer veränderte Fassungen weitergibt, muss deren Quellcode ebenfalls unter der
EUPL (oder einer der darin genannten verträglichen Lizenzen) bereitstellen.
Die EUPL gibt es in allen EU-Amtssprachen mit gleicher Gültigkeit, auch auf
Deutsch: <https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12>

Enthaltener fremder Code: `app/qrencoder.py` (aus ReportLab) steht unter der
MIT-Lizenz; der Hinweis dazu steht in der Datei selbst. Die Schriften in
`web/fonts` stehen unter der SIL Open Font License 1.1 (siehe
`web/fonts/LIZENZ.txt`).
