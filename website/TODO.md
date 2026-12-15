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
- Format laut `Template-Artwork/README.md` (Stand 15. Dezember 2026): Werte im Feld,
  Auswahl als Kommentar. Kategorien Malerei/Objekt/Installation/Digital
  (Objekt und Installation → Filter „Objekte & Installationen“), Status mit
  `in Transformation` (Darstellung auf der Website noch klären) und `transformiert` und `Aufgegangen in` (als Link auf das neue Werk) und `Hervorgegangen aus` (Link zurück, z. B. abgepumpt ← oton), Erweiterungen
  als Liste, Blöcke `Ausstellungen` („Gezeigt in“ auf der Werkseite) und
  `Weitere Bilder` mit `|`-getrennten Feldern. Ältere READMEs nutzen noch das
  Fettmarkierungs-Format: melden, nicht raten.
- Story: Die Werkseite zeigt „Zum Werk“ aus dem Feld `story` in `artworks.json`.
  Derzeit von Hand kopiert (erster Abschnitt von `text/story.md`); das Skript
  übernimmt das künftig.
- Bilder: Das Skript erzeugt die Website-Bilder (640/1200/1800 px, WebP) aus dem
  Hauptbild im Werkverzeichnis. Derzeit von Hand (zuletzt Vorstoß nach dem Zuschnitt).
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
