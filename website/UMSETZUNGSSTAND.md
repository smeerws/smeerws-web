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

Galerie und fünf Werkseiten sind in Etappe 2 umgesetzt (siehe Ergänzung unten).
Die anderen Folgeseiten sind weiterhin gekennzeichnete Vorschauseiten.
Terminverwaltung, Projekt-Credits und Rechtstexte folgen in den nächsten Etappen.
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

## Etappe 2: Galerie und Werkseiten umgesetzt

Die fünf abgestimmten Arbeiten haben echte HTML-Werkseiten und eine gemeinsame
Galerie. Alle Arbeiten / Malerei / Objekte & Installationen / Digitale Erweiterungen /
Archiv sind direkt auswählbar. Entstehungsjahr ist sichtbar in beide Richtungen
sortierbar; innerhalb eines Jahres wird nach Titel sortiert. Hybride Arbeiten sind
in mehreren Kategorien auffindbar, aber nur einmal in der Gesamtansicht enthalten.
Das Archiv enthält derzeit Stiller Beobachter (verkauft). Für Sehe dich erscheinen
Verfügbar und 1.050 €. Andere Preise und unbestätigte Verfügbarkeiten fehlen bewusst.

Die öffentlichen Daten liegen ausschließlich in website/data/artworks.json. Es gibt
keinen automatischen Import der internen Werkordner. Die übrigen Werke des internen
Verzeichnisses sind noch nicht Bestandteil der ausgewählten Website-Galerie.
Fehlende digitale Ansichten sind als solche erklärt. Fotos bleiben unbeschnitten.

Ein Klick auf Werk anfragen öffnet den werkbezogenen Dialog. Bei verkauften Werken
heißt die Aktion Frage zum Werk. Der Dialog bereitet eine unverbindliche E-Mail vor;
er versendet und speichert keine Daten. Native Dialogbedienung mit Escape und
Fokusrückgabe; ohne Dialogunterstützung oder JavaScript direkter mailto-Link.

Prüfung: 14 Seiten und 368 lokale Verweise erfolgreich; Navigationstests bestanden.
Zusätzliche Tests prüfen Mehrfachkategorien, Archiv, beide Sortierrichtungen,
Duplikatfreiheit, leere Auswahl, E-Mail-Sonderzeichen und Zeilenumbrüche sowie
Preisfreigaben und fehlenden Browserspeicher. JavaScript-Syntax ebenfalls geprüft.
Die Browser-Sichtprüfung bleibt aufgrund der bereits dokumentierten URL-Richtlinie
offen. Kein Deployment, Commit oder Push. Nächster Umsetzungsschritt: Etappe 3.

## Etappe 3: Ausstellungen und Entwicklung umgesetzt

Ausstellungen: Culture Screen und Mental Load mit Plakaten, Werkverweisen und
zugeordneten Fotos; dazu neun frühere Einträge mit verfügbaren Plakaten bzw.
Veranstaltungsmotiven. Mental Load nennt Bad Ischl, Venedig (Palazzo Mora) und Wien.
Kein Katalogbildschirmfoto und keine Linie innerhalb eines Ausstellungsbeitrags.
Rollen entsprechend Nutzerkorrekturen: eigene Beiträge, gemeinsame Organisation,
Gruppenteilnahme, Bauamt Seeham als Einzelausstellung sowie Video-/VR-Beitrag zur
Eröffnung von Liebesfreud und Liebesleid. Elf Ausstellungseinträge insgesamt.

Entwicklung: Bergbauspiel mit Team & Credits, Stickerpass (Originalzuschnitt),
Inside Mental Load, Zeitleitung und Sehe dich. Verknüpfungen zu bestehenden
Werkseiten, keine duplizierten Werkseiten. Eigenanteile ausdrücklich benannt,
Prof. Dr. Sylke Hilberg durchgehend mit Titel, fremde E-Mail-Adressen ausgelassen.
Externe Inhalte sind nur verlinkt; kein Tracking oder externe Medienabrufe.
Direkte Anfragedialoge oben, unten und pro Projekt mit passendem Betreff.

16 zusätzliche lokale WebP-Bilder wurden aus bereits ausgewählten Originalen
verkleinert, ohne neuen Zuschnitt. Herkunft: design/ausstellungen-v1 und
 design/entwicklung-projekte-v1 im Werkverzeichnis. Foto-Credits sind vor
Veröffentlichung noch zuzuordnen. Quellen und frühere Sichtung sind dort in den
Entwurfsnotizen dokumentiert; bestehende Entwurfstexte wurden übertragen.

Prüfungen: 14 HTML-Seiten, 400 lokale Verweise; Kategorien-, Mailto- und
Navigationstests bestanden. check_events.py prüft Rollen, Teamnamen, Projekt- und
Werkverknüpfungen sowie eingebundene Bildauswahl. Keine Browser-Sichtprüfung
aufgrund der dokumentierten URL-Sicherheitsrichtlinie. Noch nicht veröffentlicht;
kein Commit oder Push ausgeführt. Nächste Etappe: Workshops und aktuelle Termine.

## Etappe 4 – 1. Dezember 2026: Workshops und aktuelle Termine umgesetzt

Sechs Hauptangebote aus dem abgestimmten Entwurf in website/data/workshops.json;
Spacemania als Arbeitstitel. Keine unbestätigten Workshopbilder, kein Action
Painting und kein HoloFan als fertiges Angebot. Frühere Bildungswerk-Konditionen,
Ferienhitpreise und vorläufige Teilnehmerpreis-Kalkulationen werden nicht importiert.

Aktuelle Termine stehen vor der Gruppenübersicht in umrandeten Karten. Der
Hinweis Kein passender Termin dabei? ist ein eigener, grau hinterlegter Bereich.
Gruppenangebote sind durch Überschrift, Erklärung und Trennlinie davon getrennt.
Direkte Gruppen- und Terminwunschanfragen im bestehenden E-Mail-Dialog; keine
zusätzlichen Navigationsschritte. Angebote verlinken zum passenden Termin, wenn
einer vorhanden ist, andernfalls zur vollständigen Terminübersicht.

Ein bestätigter Termin in workshop-events.json: Cardboardmania, 4. Jänner 2027,
14–17 Uhr, Atelier Lodenfrei Bad Ischl, 25 Euro pro Person inklusive Materialien.
Veranstalterin DI Susanne Meerwald-Stadler / smeerws, Anmeldung per E-Mail an
hello@smeerws.at. Keine behaupteten freien Plätze oder automatische Zusage.
Die Altersangabe des allgemeinen Gruppenangebots bleibt dort; für den konkreten
Termin ist der Altersrahmen noch zu bestätigen. Ebenso Mindestteilnehmerzahl,
Anmeldeschluss und Buchungsbedingungen vor Veröffentlichung klären, nicht erfinden.

Datenmodell unterstützt eigene E-Mail-Anmeldung sowie konkrete HTTPS-Terminlinks
für Bildungswerk, PH, Ferienhit und weitere Veranstalter. Keine erfundenen
externen Termine. Externe Anmeldungen umgehen den eigenen Dialog. Preise und
Leistungen sind pro Termin hinterlegt. Veraltete oder abgesagte Termine werden
beim nächsten Build aus der aktuellen Übersicht entfernt. Vor Veröffentlichung
und Terminänderungen neu bauen; es gibt keinen laufenden Terminserver.
Die Datumsentscheidung verwendet Wien (CET/CEST), ohne tzdata-Abhängigkeit.

Prüfungen: 14 Seiten, 409 lokale Verweise, Werk-/Kategorie-, Menü- und
Ausstellungsprüfungen erfolgreich. check_workshops.py prüft sechs Angebote,
Termin und Preis, Gruppenanfragen, alle Anmeldewege, abgelaufene Termine,
unsichere externe URLs und Wiener Datumsgrenzen. Browser-Sichtprüfung bleibt
aufgrund der dokumentierten URL-Richtlinie offen. Lokal, ohne Deployment,
Commit oder Push. Nächste Etappe: Über mich, Kontakt und Rechtstexte sowie Gesamtprüfung.

## Etappe 5 – 1. Dezember 2026: Seiten umgesetzt, Betriebsangaben offen

Über mich mit vorhandenem Porträt und abgestimmter Beschreibung als Künstlerin
und Entwicklerin. Kontakt mit sechs direkten Anfragekontexten und Link zu den
aktuellen Workshopterminen. Telefonnummer ausschließlich im Impressum, außerdem
im rechtlichen Verantwortlichenabschnitt des Datenschutzes; Kontaktseite verweist
auf telefonische Terminvereinbarung. Keine private Anschrift außerhalb Rechtstexten.

Impressum mit bestätigten Unternehmensdaten, beiden Gewerben, GISA-Zahlen,
Kammerzugehörigkeit, UID, Behörde, Rechtsvorschriften und Ausrichtung. Keine
Geburtsdaten, WKO-Mitgliedsnummern, Zahlungsinformationen oder Dokumentabbilder.
Datenschutztext beschreibt die lokale Umsetzung und markiert die noch fehlenden
Hosting-/Server-, E-Mail- und Speicherangaben. Nutzerin bestätigt Serverbetrieb;
Betreiber, Standort und tatsächliche Protokollierung noch offen. Rückfrage gestellt.
Keine rechtliche Vollständigkeit des späteren Betriebs behauptet.

Alle 14 Seiten sind jetzt echte HTML-Seiten ohne Etappen-Platzhalter. Lokaler
Vorschauhinweis, noindex und robots-Sperre bleiben erhalten. Alle statischen
Prüfungen bestanden: 414 lokale Verweise, Navigation, Kunstfilter, Anfragen,
Ausstellungsrollen/Credits, Workshoptermine/Anmeldewege und rechtliche Seitendaten.
Browser- und Zielserverprüfung bleiben offen. VOR-VEROEFFENTLICHUNG.md sammelt die
konkreten restlichen Arbeiten. Kein Deployment, Commit oder Push ausgeführt.

## Ergänzung Serverauskunft – 1. Dezember 2026

Nutzerin übermittelt: Hosting und E-Mail auf Keyweb, Server/Backups Deutschland,
Apache-Logs mit Rotation innerhalb eines Jahres, Zugriff durch sie und ihren Mann,
keine zusätzlichen Dienste. Provideranschrift anhand Keyweb-Impressum geprüft.
Datenschutzentwurf ergänzt. Nicht als bestätigt übernommen: personenbezogene
Datenfreiheit, tatsächliche maximale Log-Löschfrist oder bestehender AV-Vertrag.
Offen bleiben Datenfelder, endgültige Löschung inkl. Backups, E-Mail-Löschpraxis
und Vertragskette/AVV. Die früheren offenen Anbieterfragen sind dadurch teilweise
beantwortet. Keine personenbezogene Datenfreiheit aus fehlendem Tracking ableiten.

## Vorgemerkt: lokale Logstatistik

Auf Nutzerwunsch wurde LOGSTATISTIK-VORLAGE.md als separate, nicht aktive Vorlage
angelegt. Noch keine Einbindung in Datenschutzseite und keine Analytics-Aktivierung.
Später auf ausdrücklichen Auftrag und nach Bestätigung von Datenfeldern, IP-Umgang,
Werkzeug, Zugriff, Löschfristen und Rechtsgrundlage einarbeiten.
