# Stück der Woche

Erstellt Übersichtsblätter (DIN A5) für den Musikunterricht: Titel, Angaben,
Porträt, Infotext sowie Codes für YouTube, Spotify und Apple Music.

Stand: **Version 0.7.2**. Enthalten sind Editor mit Live-Vorschau, PDF-Export,
Angaben und Porträts aus Wikipedia, Wikidata und Commons, Aufnahmen von YouTube,
Spotify und Apple Music, Infotext-Vorschläge per KI (Claude-Abo, Claude-API oder
andere, auch kostenlose Dienste), Schriften und Gestaltung sowie Installation,
Update und Deinstallation für macOS, Windows und Arch Linux.

---

## Installation

Die App braucht nur **Python 3.10 oder neuer**, ohne Zusatzpakete.

Für den PDF-Export nutzt sie einen unsichtbaren Chromium:

- Ist **Chrome, Chromium, Edge, Brave oder Vivaldi** installiert, nutzt sie
  diesen und lädt nichts herunter. Die App öffnet sich dann als eigenes
  Fenster ohne Adressleiste.
- Ansonten wird Chromium während der Installation heruntergeladen (ca. 100 MB, direkt
  von Google). Er liegt im Einstellungsordner der App und taucht nicht als
  weiterer Browser auf. Die App öffnet sich dann im Standardbrowser, z. B.
  Firefox oder Safari.
- Den eigenen Chromium gibt es auch auf Wunsch: `bash install.sh --chromium`
  oder in der App unter Einstellungen → Allgemein → „Chromium laden“.

### macOS mit dem Installationsabbild

1. **„Stueck-der-Woche-0.7.2.dmg“** von der Releases-Seite
   (github.com/BeaverMusic/stueck-der-woche) doppelklicken. Im Fenster liegen
   die App, eine Verknüpfung zu „Programme“ und eine kurze Anleitung.
2. **„Stück der Woche“ doppelklicken.** Die App bietet an, sich selbst nach
   „Programme“ zu kopieren, und startet dann von dort. Man kann sie auch von
   Hand auf „Programme“ ziehen.
3. **Beim ersten Öffnen** meldet macOS, dass die App nicht überprüft werden
   kann, weil sie nicht bei Apple registriert ist. „Fertig“ klicken,
   **Systemeinstellungen → Datenschutz & Sicherheit** öffnen, ganz nach unten
   scrollen und bei „Stück der Woche“ **„Dennoch öffnen“** klicken. Das ist
   nur einmal nötig.
4. Fehlt Python, fragt die App, ob sie es installieren soll. Sie lädt dann das
   offizielle Paket von python.org, prüft die Signatur und installiert es mit
   der üblichen Passwortabfrage.

Danach findet Spotlight die App: **Cmd+Leertaste**, „Stück“ tippen, Enter.
Erscheint sie dort nicht, unter Systemeinstellungen → Spotlight prüfen, ob
„Apps“ eingeschaltet ist, oder den Mac einmal neu starten. Mit **Cmd-Leertaste+1**
wird direkt nach Apps gesucht und die App zuverlässiger gefunden.

Für ein Update das neue Abbild öffnen und wieder Schritt 2 ausführen. Blätter,
Einstellungen und Schlüssel bleiben erhalten.

Das Abbild entsteht mit `python3 paket/mac/build_dmg.py` (auf dem Mac mit
hdiutil, sonst als ISO-Abbild, das macOS genauso öffnet).

### macOS mit dem Terminal

1. Die ZIP-Datei entpacken, z. B. in „Downloads“.
2. Im **Terminal** `cd ` mit Leerzeichen eintippen, den Ordner
   `stueck-der-woche` ins Fenster ziehen und Enter drücken.
3. `bash install.sh` eintippen und Enter drücken.

Fehlt Python 3.10 oder neuer, lädt die Einrichtung das offizielle Paket von
python.org, prüft die Signatur und installiert es. Dafür und beim ersten Anlegen
der App in „Programme“ fragt der Mac nach deinem Passwort. Beim Tippen
erscheinen keine Zeichen, das ist normal.

Die App liegt danach in **„Programme“** und ist über Spotlight zu finden. Den
entpackten Ordner braucht man nicht mehr. Eine ältere Version unter
Benutzerordner → Programme entfernt die Einrichtung selbst.

### Windows 10 und 11

1. **„Stueck-der-Woche-…-Setup.exe“** von der Releases-Seite
   (github.com/BeaverMusic/stueck-der-woche) herunterladen und doppelklicken.
2. **Meldet Windows „Der Computer wurde durch Windows geschützt“**, auf
   **„Weitere Informationen“** und dann auf **„Trotzdem ausführen“** klicken.
   Die Meldung kommt, weil das Programm nicht digital signiert ist.
3. Wählen, ob die App **nur für dich** oder **für alle Benutzer** installiert
   wird. „Nur für dich“ braucht keine Administratorrechte, und Updates laufen
   dann ohne Rückfrage.
4. Speicherort und Startmenü-Ordner übernehmen, bei Bedarf „Desktop-Verknüpfung
   erstellen“ anhaken und **Installieren** klicken.

Python ist im Installationsprogramm enthalten, sonst muss nichts installiert
werden. Das App-Fenster öffnet sich in Edge oder im Standardbrowser.

### Arch Linux, Variante A: install.sh

1. ZIP entpacken und im Terminal in den Ordner `stueck-der-woche` wechseln.
2. `bash install.sh` ausführen. Fehlt Python, installiert die Einrichtung es
   mit `sudo pacman -S python`.

Das Programm landet in `~/.local/share/stueck-der-woche/programm`, „Stück der
Woche“ steht im Anwendungsmenü, und im Terminal startet die App mit
`stueck-der-woche`. Den entpackten Ordner kann man danach löschen.

### Arch Linux, Variante B: pacman-Paket

```
cd stueck-der-woche/paket/arch
makepkg -si
```

Das Paket installiert die App nach `/opt/stueck-der-woche`, mit Eintrag im
Anwendungsmenü und dem Befehl `stueck-der-woche`. Entfernen geht mit
`sudo pacman -R stueck-der-woche`. Bitte nur **eine** der beiden Varianten
nutzen, sonst steht die App zweimal im Menü.

Fehlt der Chromium für den PDF-Export (etwa bei Variante B ohne installierten
Browser), lässt er sich jederzeit in der App laden: Einstellungen → Allgemein →
**„Chromium laden“**.

## Update auf eine neue Version

**In der App:** Gibt es eine neue Version, erscheint oben „Version … ist da“.
„Aktualisieren …“ zeigt die Neuerungen, „Jetzt aktualisieren“ lädt die neue
Version, prüft sie anhand der veröffentlichten Prüfsumme und startet die App
neu. Von Hand suchen kann man unter Einstellungen → Hilfe & Fehler → „Jetzt
nach Updates suchen“, dort lässt sich die automatische Suche auch abschalten.
Die App fragt dabei nur bei GitHub nach der neuesten Version und überträgt
sonst nichts.

Unter Windows lädt die App das neue Installationsprogramm und führt es aus. Das
Fenster bleibt offen und verbindet sich danach mit der neuen Version. Ist die
App für alle Benutzer installiert, fragt Windows nach Administratorrechten.

**Von Hand:** Auf dem Mac das neue `.dmg` öffnen und die App doppelklicken,
unter Windows die neue `Setup.exe` ausführen. Unter Linux die neue Version
entpacken und darin wieder `bash install.sh` ausführen (bei Variante B
`makepkg -si` im neuen Ordner). Eine laufende App wird dabei beendet.

**Blätter, PDFs, Einstellungen und API-Schlüssel bleiben erhalten**, weil sie
getrennt vom Programm liegen. Welche Version wo installiert ist, steht unter
Einstellungen → Hilfe & Fehler.

## Deinstallieren

```
bash ~/.local/share/stueck-der-woche/programm/deinstallieren.sh          # Linux
bash /Applications/Stück\ der\ Woche.app/Contents/Resources/programm/deinstallieren.sh   # macOS
```

Das Skript fragt, ob auch Einstellungen, Schlüssel, Zwischenspeicher und der
Chromium entfernt werden sollen. Auf dem Mac reicht es auch, die App aus
„Programme“ in den Papierkorb zu ziehen.

**Windows:** Einstellungen → Apps → „Stück der Woche“ → Deinstallieren.
Einstellungen und Schlüssel bleiben in `%APPDATA%\StueckDerWoche` liegen. Den
Ordner bei Bedarf selbst löschen.

**Deine Blätter und PDFs werden nie gelöscht.** Der Ordner
`Dokumente/Stück der Woche` kann bei Bedarf selbst gelöscht werden.

## Starten und Beenden

- **macOS:** Cmd+Leertaste, „Stück der Woche“ tippen, Enter. Oder im Finder
  unter „Programme“ doppelklicken bzw. einmal ins Dock ziehen.
- **Arch Linux:** Im Anwendungsmenü „Stück der Woche“ wählen oder im Terminal
  `stueck-der-woche` eingeben.
- **Windows:** Im Startmenü „Stück der Woche“ wählen oder die
  Desktop-Verknüpfung nehmen.

Schließt man das Fenster, beendet sich die App nach ein paar Sekunden. Das
passiert auch, wenn sie 30 Minuten lang nichts vom Fenster hört. Ruhezustand
und ein geschlossenes Terminal stören nicht. Reißt die Verbindung doch einmal
ab, zeigt die App das oben an. Dann die App neu starten, offene Änderungen
werden nachgespeichert.

Die App arbeitet nur mit dem Fenster, das sie selbst geöffnet hat (siehe
„Sicherheit“ unten). Wer die Adresse von Hand eintippt oder ein altes
Lesezeichen nimmt, sieht nur „Dieses Fenster ist nicht mit der App verbunden“.
Dann die App über ihr Symbol öffnen.

Als Tab im normalen Browser startet sie mit `stueck-der-woche --browser`, ohne
Installation im entpackten Ordner mit `./start.sh --browser`.

## Bedienung in Kürze

- **+ Neues Blatt:** Typ wählen (Klassik, Pop/Rock, Jazz, Sonstiges oder ein
  eigener). Der Typ bestimmt Farbe und vorgeschlagene Angaben. Mit dem kleinen
  **+** legst du einen eigenen Typ an, z. B. „Filmmusik“, mit Name, Farbe und
  den Angaben für neue Blätter (z. B. Komponist, Film, Jahr). Außerdem legst
  du fest, ob die Suche wie bei Klassik, Pop/Rock oder Jazz arbeiten soll. Der
  Typ erscheint auch im Filter links.
- **Typen ändern:** Ein Klick auf den farbigen Punkt ändert Name, Farbe und
  Angaben, auch bei den eingebauten Typen. „Standard“ stellt den Ausgangszustand
  wieder her. Neue Angaben gelten nur für neue Blätter. Das × entfernt einen
  Typ, eingebaute werden dabei nur ausgeblendet („Ausgeblendete Typen
  wiederherstellen“ holt sie zurück). Die Blätter bleiben in jedem Fall.
- **Automatisch ausfüllen:** Stück, Person oder Band eingeben, z. B. „Mozart
  Violinkonzert Nr. 5“. Die App sucht gleichzeitig in Wikidata und in der
  deutschen und englischen Wikipedia. Treffer mit den Suchwörtern im Namen
  stehen vorn, Filme oder Orte gleichen Namens fliegen raus. Englische Texte
  werden übersetzt (MyMemory). Nach dem Klick auf einen Treffer erscheinen
  Vorschläge für die Angaben und Bilder von Wikimedia Commons mit Bildquelle
  und Lizenz. Übernommen wird nur, was angehakt ist, und die Texte lassen
  sich vorher ändern. Wikidata ist nicht immer vollständig, also kurz
  drüberschauen.
- Die Trefferliste bleibt beim Blatt gespeichert. Abfragen werden 30 Tage
  zwischengespeichert.
- **Versionen suchen …** (bei „Links und Codes“) sucht gleichzeitig bei
  YouTube, Spotify und Apple Music und zeigt Vorschaubild, Interpret:in,
  Album, Jahr und Dauer. Mit ▶ kann man jede Aufnahme anhören. Bei Klassik ist
  nichts vorausgewählt. Wählst du bei einem Dienst eine Aufnahme, markiert die
  App bei den anderen dieselbe („passt zur Auswahl“). Auf Wunsch kommen die
  Interpret:innen ins Feld „Aufnahme“. Die Codes entstehen beim Übernehmen.
- **Infotext vorschlagen:** Unter dem Infotext auf „Text vorschlagen“ klicken.
  Die KI bekommt die Angaben des Blatts und, falls du „Automatisch ausfüllen“
  genutzt hast, die passenden Wikipedia-Artikel. Der Vorschlag erscheint
  erst in einem eigenen Kasten, „Übernehmen“ ersetzt dann deinen Text. Ein
  Wunsch im Feld daneben („einfacher für Klasse 5“, „mehr zur Wirkung“)
  überarbeitet den vorhandenen Text. Wo die KI unsicher ist, steht es unter
  **„Bitte prüfen“**, nur im Editor und nie auf dem Blatt.
- **Bild fehlt?** Die App sucht auch bei weiteren beteiligten Personen. Unter
  „Bild“ gibt es außerdem „Auf Commons suchen …“.
- Alles wird **automatisch gespeichert**, zusätzlich mit Strg/Cmd + S.
- **Liste links:** Sortieren nach zuletzt bearbeitet, zuletzt angelegt oder
  Titel. Rechts in jeder Zeile steht das Datum.
- **Löschen** verschiebt ein Blatt in den **Papierkorb** unten links. Dort
  kann man es wiederherstellen oder endgültig löschen. Direkt nach dem
  Löschen reicht „Rückgängig“ in der Meldung.
- **Angaben:** Bezeichnung und Inhalt sind frei änderbar. Sortieren am Griff ☰
  (ziehen oder anklicken und Pfeiltasten). „breit“ nutzt die ganze Breite,
  „zeigen“ blendet die Angabe auf dem Blatt ein. Leere Felder erscheinen
  nicht.
- **Infotext:** Der Zähler wird grün bei 80 bis 150 Wörtern. Eine Leerzeile
  beginnt einen neuen Absatz. Darunter lässt sich die Schriftgröße nur für
  dieses Blatt ändern, etwa bei einem langen Text.
- **Bild:** Bild wählen, Ausschnitt mit den Reglern einstellen und die
  Bildquelle eintragen. Füllt das Bild den Rahmen in einer Richtung genau aus,
  lässt es sich dorthin erst nach dem Vergrößern verschieben. **↺
  Zurücksetzen** stellt Ausschnitt und Vergrößerung zurück. Unter **Form des
  Porträts** wählst du per Knopf, wie das Porträt auf diesem Blatt aussieht:
  oben rund, rechteckig, mit abgerundeten Ecken oder als Kreis. „(Standard)“
  steht bei der Form, die für alle Blätter eingestellt ist.
- **Links:** Link einfügen, der Code entsteht automatisch. Den Spotify-Code
  holt die App bei Spotify. Klappt das nicht, macht sie stattdessen einen
  QR-Code zum selben Ziel und sagt das dazu.
- Wird das Blatt zu voll, erscheint über der Vorschau ein Hinweis.
- **PDF digital (A5):** ein Blatt pro PDF, zum Verteilen. Gibt es die Datei
  schon, fragt die App, ob sie ersetzt werden soll.
- **PDF zum Drucken (A4):** zwei A5-Blätter nebeneinander auf A4 quer, mit
  Schnittlinie. Dasselbe Blatt zweimal oder zwei verschiedene.
- **Drucken …** öffnet den Druckdialog des Browsers. Dort direkt drucken oder
  „Als PDF speichern“ wählen. Das geht auch ohne Chromium. Fehlen Farben,
  „Hintergrundgrafiken“ einschalten.

## Schlüssel für YouTube und Spotify

Für „Versionen suchen …“ braucht die App je einen Schlüssel für YouTube und
Spotify, Apple Music geht ohne. Ohne Schlüssel öffnet „im Browser suchen“ die
Suche, und du fügst den Link selbst ein. Die Schlüssel kommen unter
**Einstellungen (Zahnrad) → Musikdienste** hinein und lassen sich dort mit
**Testen** prüfen. Sie bleiben auf deinem Rechner.

In der App steht über jedem Feld eine Anleitung mit Knöpfen, die direkt die
richtige Seite öffnen. Hier dieselben Schritte zum Nachlesen:

### YouTube (kostenlos, ca. 5 Minuten)

1. <https://console.cloud.google.com> öffnen und mit einem Google-Konto anmelden.
2. Oben die Projektauswahl öffnen → **Neues Projekt** → Name z. B.
   „Stück der Woche“ → **Erstellen**. Danach das Projekt auswählen.
3. Links **APIs & Dienste → Bibliothek**, nach **„YouTube Data API v3“**
   suchen und **Aktivieren**.
4. **APIs & Dienste → Anmeldedaten → Anmeldedaten erstellen → API-Schlüssel**.
   Den Schlüssel kopieren.
5. Empfohlen: beim Schlüssel **Bearbeiten** → „API-Einschränkungen“ →
   **Schlüssel einschränken** → nur „YouTube Data API v3“ → Speichern.
6. In der App bei „YouTube-API-Schlüssel“ einfügen und **Testen**.

Das kostenlose Kontingent reicht für etwa 100 Suchen am Tag. Wiederholte
Suchen kommen aus dem Zwischenspeicher und zählen nicht.

### Spotify (mit Spotify Premium, ca. 5 Minuten)

1. <https://developer.spotify.com/dashboard> öffnen und mit dem
   Premium-Konto anmelden. Beim ersten Mal die Entwickler-Bedingungen
   bestätigen.
2. **Create app** klicken und ausfüllen:
   - App name: z. B. „Stück der Woche“
   - App description: z. B. „Übersichtsblätter für den Musikunterricht“
   - Redirect URI: `http://127.0.0.1:47110/callback` eintragen und **Add**
     klicken (wird nicht genutzt, ist aber Pflicht)
   - Bei „Which API/SDKs are you planning to use?“ **Web API** anhaken
   - Bedingungen bestätigen → **Save**
3. In der App auf **Settings** gehen. Dort stehen die **Client ID** und unter
   **View client secret** das **Client secret**.
4. Beides in der App eintragen und **Testen**.

Seit Februar 2026 verlangt Spotify für solche Apps ein aktives Premium-Abo des
Kontos. Endet das Abo, findet die App bei Spotify nichts mehr. YouTube und
Apple Music funktionieren weiter.

## KI-Infotexte einrichten

Das Zahnrad ⚙ neben „Text vorschlagen“ (oder Einstellungen → „KI-Anbindung“)
öffnet die Auswahl des Anbieters. Mit **Testen** prüfst du die Einrichtung.

### Google Gemini (Standard, kostenlos, ca. 2 Minuten)

1. In der App bei „KI-Anbindung“ auf **Google AI Studio öffnen** klicken (oder
   <https://aistudio.google.com/apikey>) und mit einem Google-Konto anmelden.
2. **API-Schlüssel erstellen**. Fragt Google nach einem Projekt, ein neues
   anlegen lassen.
3. Den Schlüssel („AIza…“) in der App einfügen und **Testen**.

Das Modell wählt die App selbst, jeweils das aktuelle „Gemini Flash“. Schaltet
Google ein Modell ab, nimmt sie ein anderes. Im kostenlosen Kontingent darf
Google die Anfragen auswerten. Übertragen werden nur Angaben zum Stück und
Auszüge aus Wikipedia.

### Apple Intelligence (nur Mac, ohne Schlüssel)

Kostenlos und ohne Konto, auf Macs mit Apple-Chip und eingeschalteter Apple
Intelligence. Ob sie bereitsteht, sieht man in „Kurzbefehle“ unter „Galerie“:
Gibt es dort den Bereich „Apple Intelligence“ (z. B. mit „Haiku“), passt es.

Die App braucht dafür einen Kurzbefehl, den man einmal anlegt. Die genaue
Anleitung steht in der App unter „KI-Anbindung“, wenn „Apple Intelligence“
gewählt ist. Kurz:

1. In „Kurzbefehle“ → Galerie → „Apple Intelligence“ den Kurzbefehl **„Haiku“**
   hinzufügen, duplizieren und die Kopie **„Stück der Woche KI“** nennen.
2. Darin die erste Aktion „Nach Text … fragen“ löschen.
3. In **„Cloud-Modell verwenden“** den Text löschen und per Rechtsklick →
   „Variable einfügen“ die **„Kurzbefehleingabe“** einsetzen.
4. „Antwort anzeigen“ durch **„Stoppen und ausgeben“** mit der **„Antwort“**
   ersetzen.
5. In der App **Testen**. Sie zeigt auch, ob sie den Kurzbefehl findet.

Die Texte sind etwas schlichter als bei Gemini oder Claude. Lange
Wikipedia-Auszüge kürzt die App, weil das Modell nur kurze Anfragen verträgt.

### Claude-Abo über Claude Code (Claude Pro/Max)

Läuft über dein Claude-Abo ohne Zusatzkosten und zählt zu dessen
Nutzungslimits.

1. Claude Code installieren, im Terminal:
   `curl -fsSL https://claude.ai/install.sh | bash`
   (auf dem Mac auch `brew install --cask claude-code`)
2. Einmal `claude` im Terminal starten und im Browser mit deinem Claude-Konto
   anmelden. Danach das Terminal schließen.
3. In der App „Claude-Abo (über Claude Code)“ wählen und **Testen**. Findet
   sie `claude` nicht, den Pfad eintragen oder mit „Auswählen …“ suchen (meist
   `~/.local/bin/claude`).

Ist die Umgebungsvariable `ANTHROPIC_API_KEY` gesetzt, nutzt Claude Code diesen
Schlüssel statt des Abos.

Die App startet Claude Code ohne Werkzeuge. Es kann also nur Text schreiben,
aber keine Befehle ausführen, keine Dateien lesen und keine Erweiterungen
nutzen. Anweisungen, die jemand in einen Wikipedia-Artikel schmuggelt, können
so auf deinem Rechner nichts anrichten.

### Claude-API mit Schlüssel

Den Schlüssel gibt es unter <https://console.anthropic.com>. Abgerechnet wird
nach Verbrauch, getrennt vom Abo.

### Andere Dienste, auch kostenlos oder lokal

„Anderer Dienst“ wählen und eine Voreinstellung nehmen. **Modelle laden** holt
die Modelle, die der Dienst gerade anbietet.

- **Google Gemini:** kostenloser Schlüssel unter <https://aistudio.google.com/apikey>
- **Groq:** kostenloser Schlüssel unter <https://console.groq.com/keys>
- **OpenRouter:** Schlüssel unter <https://openrouter.ai/keys>. Modelle mit
  „:free“ im Namen sind kostenlos, aber begrenzt.
- **Mistral:** kostenloser Schlüssel unter <https://console.mistral.ai/api-keys>
- **Ollama / LM Studio:** laufen ganz auf deinem Rechner, ohne Schlüssel und
  ohne Internet. Dafür braucht es ein heruntergeladenes Modell (mehrere GB)
  und einen schnellen Rechner.

Kostenlose Kontingente und Modellnamen ändern sich oft. Manche kostenlosen
Anbieter dürfen die Anfragen zum Training nutzen. Kleine Modelle erfinden eher
etwas, deshalb lohnt sich der Blick auf „Bitte prüfen“ bei jedem Anbieter.

### Aufgabe für die KI anpassen

Im KI-Dialog unter „Aufgabe für die KI (Vorlage) bearbeiten“ lässt sich der
Auftrag ändern, etwa Länge, Ton oder Schwerpunkte. „Standard wiederherstellen“
setzt ihn zurück.

## Wo liegen meine Daten?

Standardmäßig in `Dokumente/Stück der Woche/`:

- `blaetter/`: ein Ordner pro Blatt mit Angaben und Bild
- `PDF/`: die exportierten PDFs
- `papierkorb/`: gelöschte Blätter

Zum Sichern diesen Ordner kopieren.

## Einstellungen

Das Zahnrad oben rechts öffnet die Einstellungen mit sechs Reitern:

- **Allgemein:** Kopfzeile (z. B. „Musik · Name“), hell oder dunkel (die
  Blätter bleiben immer weiß), Ordner für Blätter und PDFs, eigener
  Browser-Pfad und Chromium für den PDF-Export
- **Blatt & Schrift:** Schriften und Schriftgrößen für alle Blätter und die
  Form des Porträts, mit Live-Vorschau. Dabei sind auch gut lesbare Schriften
  wie Atkinson Hyperlegible und Andika (Leseschrift für Kinder).
- **Wikipedia:** Kontakt-E-Mail, „Verbindungen prüfen“, Zwischenspeicher leeren
- **Musikdienste:** Schlüssel für YouTube und Spotify
- **KI-Anbindung:** Anbieter, Modell, Schlüssel, Aufgabe für die KI
- **Hilfe & Fehler:** Version, Fehlerprotokoll, Verbindungen prüfen, Updates

**Speichern** übernimmt die Einstellungen, **Schließen** (oder Esc) schließt
das Fenster. Bei ungespeicherten Änderungen fragt die App vorher nach.

Unter Linux nutzt „Auswählen …“ `kdialog` (KDE) oder `zenity` (GNOME). Fehlt
beides, hilft `sudo pacman -S kdialog` bzw. `sudo pacman -S zenity`, oder man
tippt den Pfad selbst ein.

Bei Problemen bitte die Datei `protokoll.txt` mitschicken (Hilfe & Fehler →
Fehlerprotokoll).

## Hinweise

- **„Wikipedia/Wikidata antwortet gerade nicht“:** Die App versucht es selbst
  noch einmal. Bleibt der Fehler, unter Einstellungen → Wikipedia
  **„Verbindungen prüfen“** klicken und das Ergebnis oder die `protokoll.txt`
  weitergeben. Dort kann man auch eine Kontakt-E-Mail eintragen, um die
  Wikimedia bittet.
- **macOS, Fehler „CERTIFICATE_VERIFY_FAILED“:** Das Python von python.org
  bringt keine Zertifikate mit, die App nimmt dann die von macOS. Kommt der
  Fehler trotzdem, im Finder unter „Programme → Python 3.x“ einmal
  „Install Certificates.command“ doppelklicken.
- **Schriften:** Alle Schriften liegen der App bei. Es wird nichts aus dem
  Internet geladen, Vorschau und PDF sehen auch offline gleich aus.
- **Sicherheit:** Die App läuft nur auf deinem Rechner, von außen ist sie
  nicht erreichbar. Sie antwortet nur dem Fenster, das sie selbst geöffnet hat:
  Beim Start erzeugt sie einen zufälligen Zugangsschlüssel, den nur dieses
  Fenster bekommt. Andere Programme, andere Benutzer und Webseiten kommen so
  nicht an Blätter, Einstellungen und API-Schlüssel. Codes (SVG) und Bilder
  werden vor dem Speichern geprüft. Die Einstellungsdatei mit den Schlüsseln
  kann nur dein Benutzer lesen, im Fehlerprotokoll sind Schlüssel unkenntlich
  gemacht. Jeder Schlüssel geht nur verschlüsselt an seinen eigenen Dienst.
- **Chromium:** Der heruntergeladene Chromium liegt unter
  `~/.config/stueck-der-woche/chromium` (Linux),
  `~/Library/Application Support/StueckDerWoche/chromium` (macOS) bzw.
  `%APPDATA%\StueckDerWoche\chromium` (Windows). Die App erneuert ihn alle zwei
  Monate, wenn die automatische Update-Suche an ist. Zum Entfernen den Ordner
  löschen.
- **Zwischenspeicher:** Abfragen bei Wikipedia, den Musikdiensten und der
  Übersetzung werden zwischengespeichert. Alte Einträge räumt die App beim
  Start weg.

## Lizenz

Stück der Woche steht unter der European Union Public Licence (EUPL) v. 1.2,
siehe `LICENSE`. Copyright © 2026 BeaverMusic.

Die Schriften im Ordner `web/fonts` stehen unter der SIL Open Font License 1.1,
die Urheber stehen in `web/fonts/LIZENZ.txt`.
