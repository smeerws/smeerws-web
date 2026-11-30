# Umsetzungsstand – 30. November 2026

## Etappe 1: implementiert, Sichtprüfung noch offen

Die Startseite ist als semantisches HTML mit eigenem responsivem CSS und kleinem
Navigationsskript umgesetzt. Sie ist keine Screenshot-Klickfläche mehr.
Gemeinsames Layout, Metadaten, lokale Bildauslieferung, mobile Navigation,
Footer und E-Mail-Kontakt bilden die Grundlage für die nächsten Etappen.

Bestätigte Gestaltung: Original-Logo; Weiß/Schwarz ohne Neonorange; Überschrift
„Malerei. Objekte. Digitale Räume.“; DI vor dem Namen; Kunst zuerst mit sichtbarer
Entwicklungsarbeit. Die fünf ausgewählten Werke stehen mit echten Bildern auf
der Startseite. „Stiller Beobachter“ ist verkauft. Für „Sehe dich“ gelten
verfügbar und 1.050 Euro; dieser Preis erscheint zunächst auf der Vorschau der
künftigen Werkseite. Andere Preise wurden nicht übernommen.

Der experimentelle Moment ist auf eine kleine Bildbewegung bei Mausinteraktion
begrenzt. Bei reduzierter Bewegung ist sie deaktiviert. Fehlende AR-/VR-/Video-
Darstellungen sind beschriftet, ohne eingebettete Fremdinhalte zu ersetzen.

## Technische Entscheidungen

- Umsetzung im vorhandenen Repository, getrennt von den historischen Pelican-Dateien.
- Statischer Build mit Python-Standardbibliothek, kein Paketmanager oder Serverframework.
- `website/templates` und `website/assets` sind die neuen Quellen; `dist` ist generiert.
- Bilder einmalig aus dem lokalen Werkverzeichnis als WebP exportiert, ohne Beschnitt.
- Kein Tracking, keine Remote-Schriftarten, Cookies oder Browser-Speicherung.
- Kein Deployment, keine Änderungen am Git-Remote und keine Commits erstellt.
- Vorschauhinweis, `noindex` und `robots.txt`-Sperre sichern den Entwurfsstatus ab.

## Prüfergebnisse

- `python scripts/check_site.py`: 14 Vorschauseiten und 322 lokale Verweise geprüft;
  Werkziele, HTML-Sprungziele, Alternativtexte und Bildabmessungen vorhanden.
- `node --check website/assets/site.js`: JavaScript-Syntax gültig.
- `node scripts/check_navigation.cjs`: Menü öffnen/schließen, Escape mit Fokusrückgabe,
  Navigation, Rücksetzen beim Wechsel der Bildschirmgröße und fehlende Elemente geprüft.
- Überschriftsbreite für kleine Bildschirme rechnerisch geprüft und Mindestgröße angepasst.
- Automatische Browser-Sichtprüfung **nicht durchgeführt**: Der Browserzugriff auf
  die lokale Datei wurde von der URL-Sicherheitsrichtlinie blockiert. Kein
  Screenshot und keine erfolgreiche Browserprüfung werden behauptet. Die reale
  Darstellung und Tastaturbedienung sollten vor dem nächsten Gestaltungsschritt
  im Browser auf Desktop und Handy geprüft werden.

## Abgrenzung zu den weiteren Etappen

Alle Folgeseiten sind sichtbar gekennzeichnete Vorschauseiten mit kurzen echten
Basisinformationen. Filter, Terminverwaltung, vollständige Werkseiten,
Projekt-Credits, Rechtstexte und Anfragedialoge sind hier noch nicht umgesetzt.
Die detaillierten bestätigten Inhalte bleiben im Werkverzeichnis unter `design/`
erhalten und werden in den jeweiligen Etappen übertragen.

1. **Etappe 1:** Grundlage und Startseite; Browser-Sichtprüfung nachholen.
2. **Etappe 2:** Galerie mit Mehrfachkategorien, Sortierung nach Entstehungsjahr,
   Archiv, Verfügbarkeit, freigegebenen Preisen, Werkseiten und direkten Anfragen.
3. **Etappe 3:** Ausstellungen sowie Entwicklung und interaktive Projekte, darunter
   Bergbauspiel mit Credits und Stickerpass; korrekte Autorenschaft beachten.
4. **Etappe 4:** Sechs Workshopangebote, eigene/externe Anmeldewege, aktuelle Termine.
   Cardboardmania: 4. Jänner 2027, 14–17 Uhr, Atelier Lodenfrei Bad Ischl,
   25 Euro inklusive Materialien, Veranstalterin smeerws, Anmeldung per E-Mail.
5. **Etappe 5:** Über mich, Kontakt, Impressum, tatsächliche Datenschutzangaben,
   Gesamtprüfung und Veröffentlichung vorbereiten.

Weiter offen: passende Workshopfotos (Neon-Vogel ist ein Schulprojekt und kein
Workshopbild), neuer Titel für Spacemania, Buchungsbedingungen, konkrete
Hosting-/E-Mail-Dienstleister und Speicherfristen. HoloFan-Businessworkshop ist
nur vorgemerkt, kein bestätigtes Hauptangebot.
