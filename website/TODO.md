# Für später

Stand: 5. Dezember 2026. Nichts davon ist für den Start nötig.

## Werke aus dem Werkverzeichnis übernehmen

- Die Werk-READMEs im Werkverzeichnis bleiben die Quelle der Wahrheit und werden
  weiter von Hand gepflegt. Sie werden **nicht** umgeschrieben.
- Ein lokales Skript liest sie aus (Zeilen wie `**Jahr**: 2024`, Vorlage
  `Template-Artwork`) und erzeugt `website/data/artworks.json` sowie verkleinerte
  Website-Bilder. Weicht ein README vom Format ab, wird das gemeldet, nicht geraten.
- Website-eigene Angaben bleiben in einer von Hand gepflegten Datei im
  Website-Repository: welche Werke online sind, ob der Preis gezeigt wird,
  Alt-Text, Kategorien, Reihenfolge. Interne Preise gelangen nie automatisch
  auf die Website.
- Der Pfad zum Werkverzeichnis wird nicht fest im Code verdrahtet.
- Projekte, Ausstellungen, Workshops, Impressum und Datenschutz bleiben JSON.

Erledigt: Veröffentlichen über den Branch `live` (`scripts/veroeffentlichen.py`,
`website/server/deploy.sh`). Kommt das Werkverzeichnis-Skript dazu, wird es der
erste Schritt im Veröffentlichen-Befehl.

## Prüfungen

- Prüfungen von konkreten Inhalten auf allgemeine Regeln umstellen, z. B.
  „jedes verkaufte Werk ist im Archiv“ statt „Stiller Beobachter ist im Archiv“,
  „genau fünf Projekte“ usw. Spätestens mit der Übernahme aus dem Werkverzeichnis.
- GitHub Actions: bei jedem Push nur die Prüfskripte laufen lassen (ohne Bauen
  oder Veröffentlichen, ohne Geheimnisse). Bei Fehlern kommt eine E-Mail.

## Irgendwann, falls nötig

- Automatischer Build bei GitHub, der `live` befüllt (braucht Lesezugriff auf
  die privaten Werk-Repositories). Am Server ändert sich dadurch nichts.
