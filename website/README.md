# Neue Website – lokale Umsetzung

Diese Umsetzung liegt getrennt von der älteren Pelican-Website. Die bestätigten
Gestaltungsentwürfe werden in fünf Etappen als statische Website umgesetzt.
Kein Framework, kein Paketmanager und keine Installation sind zum Bauen nötig.
Die vorbereiteten WebP-Dateien sind im Repository enthalten; Bildoptimierung ist
kein zusätzlicher Build-Schritt.

## Bauen und prüfen

Vom Repository-Verzeichnis aus (Python 3.10 oder neuer):

```powershell
python scripts/build_site.py
python scripts/check_site.py
node --check website/assets/site.js
node scripts/check_navigation.cjs
node --check website/assets/gallery.js
node --check website/assets/inquiry.js
node scripts/check_art.cjs
python scripts/check_events.py
python scripts/check_workshops.py
python scripts/check_info.py
python scripts/check_redirects.py
```

Die Ausgabe liegt in `dist/`. Diese Dateien sind generiert und werden in
`master` nicht eingecheckt. Die Startseite lässt sich direkt als `dist/index.html` im Browser
öffnen. Für eine lokale HTTP-Vorschau:

```powershell
python -m http.server 8766 --bind 127.0.0.1 --directory dist
```

Dann `http://127.0.0.1:8766/` öffnen. Stoppen mit `Strg+C`.

## Veröffentlichen

Änderungen zuerst in `master` committen, dann:

```powershell
python scripts/veroeffentlichen.py
```

Der Befehl baut `dist/` sauber neu, führt alle Prüfungen oben aus und legt das
Ergebnis als Commit „Live aus <master-Kennung>“ in den Branch `live`. Der Branch
enthält nur den Ordner `dist/` und wird über den ignorierten Arbeitsordner
`.live/` befüllt; im Hauptordner wird nie der Branch gewechselt. Vor dem Push
fragt der Befehl nach (`--ohne-push` lässt ihn weg, `--push` fragt nicht).
Bei Änderungen ohne Commit, einem anderen Branch als `master` oder einer
fehlgeschlagenen Prüfung wird nichts veröffentlicht.

Auf dem Server holt `website/server/deploy.sh` den Branch `live` und kopiert
`dist/` per `rsync --delete` ins Webverzeichnis. Zurück auf einen alten Stand:
in `.live/` mit `git revert` einen Gegen-Commit erzeugen und pushen, nicht die
Geschichte umschreiben.

## Struktur

- `templates/base.html`: gemeinsamer Seitenrahmen, Navigation und Footer
- `templates/home.html`: vollständig umgesetzte Startseite
- `assets/site.css`: responsive Gestaltung, Fokusdarstellung und reduzierte Bewegung
- `assets/site.js`: progressiv erweiterte mobile Navigation
- `assets/images/`: lokale Bilder in mehreren Größen; keine Remote-Assets
- `../scripts/build_site.py`: Build, Seitenmetadaten und Vorschauseiten
- `../scripts/check_site.py`: lokale Links, Sprungziele, Bilder und HTML-Grundstruktur

Alle 15 Seiten sind lokal umgesetzt, die Datenschutzerklärung ist ohne
Platzhalter. Die Veröffentlichungsvorbereitung steht in
`VOR-VEROEFFENTLICHUNG.md`, Vorhaben für später in `TODO.md`.
Es wurden keine Inhalte der bisherigen Website überschrieben, keine Daten aus
dem internen Werkverzeichnis ungeprüft veröffentlicht und keine Hosting-Einstellungen geändert.

Die freigegebenen öffentlichen Werkdaten stehen in `data/artworks.json`; weitere
Werke werden erst nach Auswahl und Prüfung ergänzt. Interne Preise werden nicht
automatisch importiert. Ein fehlender Status ist keine Aussage zur Verfügbarkeit.
Das Archiv enthält verkaufte oder transformierte Arbeiten. Ohne JavaScript bleiben
Werklinks und direkte E-Mail-Anfragen nutzbar; Filter erscheinen bei Initialisierung.

Die neue Ausgabe verwendet kein Tracking, keine externen Fonts, keine eingebetteten
Inhalte, keine Cookies und keinen Browserspeicher. Die Analytics-Konfiguration
der historischen Pelican-Dateien wird vom neuen Build nicht eingelesen.

Vor einer Veröffentlichung müssen Vorschauhinweis, `noindex` und die Sperre in
`robots.txt` bewusst überprüft und die tatsächlichen Hostingbedingungen in den
Rechtstexten berücksichtigt werden. Es gibt derzeit keinen Deploy-Schritt.
