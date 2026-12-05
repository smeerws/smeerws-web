# Vor Veröffentlichung

Stand: 4. Dezember 2026. Der Build ist startklar: kein Vorschauhinweis, kein
`noindex`, `robots.txt` erlaubt Indexierung, Sitemap, 404-Seite und Weiterleitungen
der alten Pelican-Adressen (`website/server/.htaccess`) sind enthalten.
Die Datenschutzerklärung beschreibt den heutigen Betrieb ohne Platzhalter.

## Für den Start (Dezember 2026, bestehendes Keyweb-Hosting)

- Alte Website auf dem Server sichern, bevor sie ersetzt wird.
- Lokal veröffentlichen: `python scripts/veroeffentlichen.py` (baut, prüft,
  Commit in den Branch `live`, Push nach Rückfrage).
- Server: im Webverzeichnis mit `ls -la` nachsehen, was dort liegt, dann
  einmalig `git clone --branch live --single-branch …` und
  `website/server/deploy.sh` mit den echten Ordnernamen anlegen und ausführen.
  Es kopiert nur `dist/` per `rsync --delete`; auf dem Server ist kein Python nötig.
- Apache muss `.htaccess` mit `AllowOverride FileInfo` (und `AuthConfig` für
  `Require`) erlauben, sonst greifen Weiterleitungen und 404-Seite nicht.
- Nach dem Hochladen live prüfen: Startseite, eine alte Adresse (z. B.
  `/pages/about.html` → `/ueber-mich.html`), eine falsche Adresse (404-Seite),
  HTTPS, Netzwerkaufrufe/Cookies im Browser.
- Auf dem Handy „Werk anfragen“ antippen: öffnet sich das E-Mail-Programm?

## Bewusst zurückgestellt

- **AVV mit Keyweb:** derzeit nicht vorhanden. Von der Nutzerin bewusst bis zur
  Neueinrichtung bei Keyweb im Jänner 2027 zurückgestellt. Dann zusammen mit der
  Bestellung abschließen.
- **Log-Frist:** laut Auskunft rotierende Löschung, Erklärung nennt höchstens zwölf
  Monate. Bei der Neueinrichtung kürzer stellen (z. B. 14 Tage) und Text anpassen.
- **Gmail-Weiterleitung und Google Drive:** in der Erklärung offen benannt,
  einschließlich möglicher USA-Übermittlung (EU-US Data Privacy Framework).
  Bei der Neueinrichtung prüfen, ob die Weiterleitung entfallen kann; Gültigkeit
  des Data Privacy Framework vor Veröffentlichung kurz bestätigen.

## Laufend nach dem Start

- Jährliche Lösch-Routine im Jänner: siehe `DATENSCHUTZ-ROUTINE.md`.

## Noch offen, aber kein Hindernis für den Start

- Foto-Credits für Ausstellungsbilder; AR-/VR-Aufnahmen, Videos zu „Zeitleitung“
  und „Was man nicht sieht“, Workshopfotos.
- Cardboardmania: Altersrahmen, Mindestteilnahme, Anmeldeschluss und
  Buchungsbedingungen bestätigen.
- Werkkarten mit QR-Code erst drucken, wenn die Seite unter smeerws.at läuft.

Rechtsquellen für die redaktionelle Prüfung am 1. Dezember 2026:

- WKO: https://www.wko.at/oe/internetrecht/das-korrekte-website-impressum-nicht-fb-eingetr-eu.pdf
- Datenschutzbehörde: https://dsb.gv.at/rechte-pflichten/ihre-rechte-als-betroffene-person
- Datenschutzbehörde: https://dsb.gv.at/faqs/faq

Unternehmensangaben stammen aus den von der Nutzerin bestätigten Dokumenten,
nicht aus einer behaupteten aktuellen externen Registerprüfung. Die
Datenschutzerklärung ist keine Rechtsberatung; eine fachliche Prüfung wird empfohlen.
