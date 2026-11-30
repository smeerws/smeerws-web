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
```

Die Ausgabe liegt in `dist/`. Diese Dateien sind generiert und werden nicht
eingecheckt. Die Startseite lässt sich direkt als `dist/index.html` im Browser
öffnen. Für eine lokale HTTP-Vorschau:

```powershell
python -m http.server 8766 --bind 127.0.0.1 --directory dist
```

Dann `http://127.0.0.1:8766/` öffnen. Stoppen mit `Strg+C`.

## Struktur

- `templates/base.html`: gemeinsamer Seitenrahmen, Navigation und Footer
- `templates/home.html`: vollständig umgesetzte Startseite
- `assets/site.css`: responsive Gestaltung, Fokusdarstellung und reduzierte Bewegung
- `assets/site.js`: progressiv erweiterte mobile Navigation
- `assets/images/`: lokale Bilder in mehreren Größen; keine Remote-Assets
- `../scripts/build_site.py`: Build, Seitenmetadaten und Vorschauseiten
- `../scripts/check_site.py`: lokale Links, Sprungziele, Bilder und HTML-Grundstruktur

Die übrigen Routen sind bewusst gekennzeichnete Vorschauseiten für die folgenden
Etappen. Sie sind keine fertig umgesetzten Galerie-, Projekt- oder Rechtsseiten.
Es wurden keine Inhalte der bisherigen Website überschrieben, keine Daten aus
dem internen Werkverzeichnis veröffentlicht und keine Hosting-Einstellungen geändert.

Die neue Ausgabe verwendet kein Tracking, keine externen Fonts, keine eingebetteten
Inhalte, keine Cookies und keinen Browserspeicher. Die Analytics-Konfiguration
der historischen Pelican-Dateien wird vom neuen Build nicht eingelesen.

Vor einer Veröffentlichung müssen Vorschauhinweis, `noindex` und die Sperre in
`robots.txt` bewusst überprüft und die tatsächlichen Hostingbedingungen in den
Rechtstexten berücksichtigt werden. Es gibt derzeit keinen Deploy-Schritt.
