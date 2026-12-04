# Datenschutz-Routine

Damit die Fristen aus der Datenschutzerklärung eingehalten werden:
**E-Mail-Anfragen 3 Jahre, Geschäftliches 7 Jahre, Workshop-Listen 3 Jahre.**

## Laufend

- **Gmail:** Mails zu Verkauf, Auftrag oder Workshop-Buchung bekommen das Label
  `Geschäftlich`.
- **Google Drive:** Teilnahmelisten in `Workshops <Jahr>` (z. B. `Workshops 2026`),
  alles zu Rechnungen in `Buchhaltung`.

## Jedes Jahr im Jänner (ca. 15 Minuten)

### Gmail

1. In die Suchleiste eingeben, alle auswählen, löschen:
   ```
   older_than:3y -label:Geschäftlich
   ```
2. Dann dasselbe mit:
   ```
   older_than:7y label:Geschäftlich
   ```
3. Papierkorb leeren (sonst bleiben die Mails noch 30 Tage).

### Keyweb-Postfach (hello@smeerws.at)

- Falls dort Kopien liegen bleiben: im Webmail/Mailprogramm nach Datum sortieren
  und nach denselben Regeln löschen.

### Google Drive

- Ordner `Workshops <Jahr>` löschen, der älter als 3 Jahre ist
  (im Jänner 2030 also `Workshops 2026`).
- In `Buchhaltung` löschen, was älter als 7 Jahre ist.
- Papierkorb leeren.

## Hinweise

- Die 7 Jahre zählen steuerlich ab **Ende des Kalenderjahres**: Eine Rechnung von
  März 2026 darf ab Jänner 2034 gelöscht werden. Was genau dazugehört, im Zweifel
  mit der Steuerberatung klären.
- Kalender-Erinnerung „Datenschutz-Aufräumen“ jährlich im Jänner anlegen.
- Ändern sich die Fristen, auch die Datenschutzerklärung anpassen
  (`website/data/privacy.json`).
