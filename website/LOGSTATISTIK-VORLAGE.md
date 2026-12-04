# Vorlage: Statistische Auswertung von Serverprotokollen

Status: vorbereitet, nicht aktiviert und nicht in die Website eingebunden.
Stand: 1. Dezember 2026.

## Textentwurf

Zur statistischen Auswertung der Nutzung dieser Website verwenden wir die auf dem
Webserver anfallenden Zugriffsprotokolle. Damit ermitteln wir beispielsweise,
welche Seiten wie häufig aufgerufen werden und von welchen Websites Zugriffe
kommen, soweit diese Information übermittelt wird. Ziel ist, das Informationsangebot
und die technische Funktion der Website zu verbessern.

Die Auswertung erfolgt mit [PROGRAMM] auf [AUSWERTUNGSORT / BETREIBER]. Dabei
werden [TATSÄCHLICHE DATENFELDER] verarbeitet. IP-Adressen werden
[TATSÄCHLICHE KÜRZUNG / ENTFERNUNG UND ZEITPUNKT]. Zugriff auf die Rohdaten haben
[ZUGRIFFSBERECHTIGTE]; die Berichte sind [ZUGRIFF AUF BERICHTE].

Für diese Auswertung werden keine zusätzlichen Analyse-Cookies gesetzt und keine
externen Analysedienste eingebunden. [NUR BEIBEHALTEN, WENN TECHNISCH BESTÄTIGT.]

Die Rechtsgrundlage ist [RECHTSGRUNDLAGE NACH PRÜFUNG]. Sofern die Verarbeitung auf
Art. 6 Abs. 1 lit. f DSGVO gestützt wird, besteht das berechtigte Interesse in der
bedarfsgerechten Verbesserung des Angebots und der technischen Funktion der
Website. Die Erforderlichkeit und Interessenabwägung sind vorab zu dokumentieren;
das Widerspruchsrecht ist im Abschnitt über Betroffenenrechte zu berücksichtigen.

Die für die Auswertung verwendeten Rohdaten werden nach [FRIST] gelöscht.
Die statistischen Berichte werden nach [FRIST / KRITERIEN] gelöscht.
[BACKUPS UND GEGEBENENFALLS ABWEICHENDE SICHERHEITSPROTOKOLLE ERGÄNZEN.]

## Vor dem Einbinden bestätigen

- Tatsächliche Einrichtung und Werkzeug: z. B. GoAccess, noch nicht ausgewählt.
- Welche Logfelder vorliegen und welche davon die Statistik wirklich benötigt.
- Umgang mit vollständigen IP-Adressen, URL-Parametern und möglichen Kennungen;
  keine personenbezogenen Angaben aus Anfrageinhalten in die Statistik übernehmen.
- Verarbeitung und Berichtsablage einschließlich Zugriffsschutz und Dienstleistern.
- Konkrete Löschfristen für Rohdaten, Auswertungen und Backups; Logrotation allein
  bestätigt keine endgültige Löschung.
- Rechtsgrundlage, gegebenenfalls Interessenabwägung und Einwilligungsbedarf anhand
  der tatsächlichen Technik prüfen. Keine pauschale Einwilligungsfreiheit behaupten.
- Nicht als anonym bezeichnen, sofern Anonymität nicht tatsächlich sichergestellt ist.

## Späteres Einbinden

Erst wenn die Nutzerin die Aktivierung beauftragt und die obigen Angaben geklärt
sind: passenden Text in website/data/privacy.json und gegebenenfalls die Darstellung
in scripts/info_pages.py aufnehmen. Die derzeitige Überschrift und Aussage
Keine Reichweitenmessung und kein Tracking dann anpassen: Eine lokale Statistik
ist ebenfalls eine Nutzungsauswertung. Nur tatsächlich nicht eingesetzte Methoden
als ausgeschlossen nennen. Bestehende Hosting-/Protokollabschnitte auf Widersprüche
prüfen, neu bauen und Datenschutzseite prüfen.

Diese Vorlage installiert oder aktiviert kein Statistikprogramm, ändert keine
Serverkonfiguration und löst keine zusätzliche Datenerhebung aus.
