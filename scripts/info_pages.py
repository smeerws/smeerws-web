"""Personal, contact and local draft legal pages."""
from html import escape as e
from event_pages import read, inquiry, dialog


def about():
    return '''<section class="page-intro"><p class="eyebrow">Über mich</p><h1>DI Susanne<br>Meerwald-Stadler</h1></section>
    <section class="feature-grid about-intro"><div><h2>Künstlerin & Entwicklerin</h2><p>Ich arbeite mit Malerei, Material und digitalen Möglichkeiten. Mich interessiert, was durch Farbe, Bewegung und einen veränderten Blickwinkel entstehen kann.</p></div><figure><img src="assets/images/susanne-meerwald-stadler.webp" alt="Porträt von DI Susanne Meerwald-Stadler" width="1000" height="749"></figure></section>
    <section class="section-rule about-method"><h2>Wie ich arbeite</h2><div class="feature-grid"><p>Manche Arbeiten beginnen intuitiv. Ihre Bedeutung zeigt sich erst später. Andere wachsen aus Materialexperimenten, technischen Versuchen oder einer recherchierten Frage.</p><p>Ich male mit Acryl und Mischtechnik, gestalte Objekte und entwickle Arbeiten mit Augmented und Virtual Reality. Welche Mittel ich einsetze, entscheidet sich an der jeweiligen Idee.</p></div></section>
    <div class="feature-grid section-rule"><section><h2>Entwicklung</h2><p>Ich konzipiere und entwickle Anwendungen mit Augmented und Virtual Reality sowie interaktive Installationen. Beispiele sind die VR-App „Inside Mental Load“ und die Echtzeitanwendung für „Zeitleitung“. Mein Hintergrund liegt in Robotik und User Experience.</p><a class="text-link" href="entwicklung.html">Entwicklung & Projekte ↗</a></section><section><h2>Kunst teilen</h2><p>Ich zeige meine Arbeiten in Ausstellungen und vermittle gestalterische und digitale Möglichkeiten in Workshops. Mit Inside-Salzkammergut organisiere ich auch Ausstellungsprojekte.</p><a class="text-link" href="ausstellungen.html">Ausstellungen entdecken ↗</a><a class="text-link" href="workshops.html">Workshops ansehen ↗</a></section></div>
    <section class="section-rule request-section"><div><h2>Schreiben Sie mir.</h2><a class="text-link" href="kunst.html">Arbeiten ansehen ↗</a></div><a class="text-link" href="kontakt.html">Kontakt aufnehmen ↗</a></section>'''


def contact():
    rows = [
        ('Ein Werk anfragen', 'Bitte nennen Sie den Werktitel und Ihre Fragen. Bei Interesse klären wir die persönliche Übergabe im Raum Salzburg.', 'Werk anfragen', 'Werkanfrage'),
        ('Eine Ausstellung planen', 'Schreiben Sie mir zu Ort, Zeitraum und Ihrem Ausstellungsvorhaben.', 'Ausstellung anfragen', 'Ausstellung anfragen'),
        ('Einen Workshop buchen', 'Für Einrichtungen und Gruppen: Thema, Zielgruppe, Gruppengröße, Wunschort und Termin helfen mir bei Ihrem Angebot.', 'Gruppenangebot anfragen', 'Workshop für eine Gruppe'),
        ('Ein Projekt anfragen', 'Sie planen Software, eine AR- oder VR-Anwendung oder eine interaktive Installation? Beschreiben Sie Ihre Idee, den Einsatzort und den zeitlichen Rahmen.', 'Projekt anfragen', 'Projekt anfragen')]
    items = ''.join(f'<section class="contact-row"><h2>{title}</h2><div><p>{text}</p>{inquiry(label, subject)}</div></section>' for title, text, label, subject in rows)
    return f'''<section class="page-intro"><p class="eyebrow">Kontakt</p><h1>Schreiben Sie mir.</h1><p>Sie interessieren sich für ein Werk, planen eine Ausstellung oder möchten einen Workshop oder ein Projekt anfragen?</p>{inquiry('hello@smeerws.at', 'Anfrage über smeerws')}<p class="material-note">Telefonische Gespräche nach Terminvereinbarung.</p></section>{items}
    <section class="contact-row"><h2>Selbst teilnehmen</h2><div><p>Festgelegte Workshoptermine finden Sie mit Preis und Anmeldeweg in der Terminübersicht. Falls kein passender Termin dabei ist, schreiben Sie mir.</p><a class="text-link" href="workshops.html#termine">Aktuelle Termine ansehen ↗</a>{inquiry('Terminwunsch anfragen', 'Interesse an offenen Workshopterminen')}</div></section>{dialog()}'''


def imprint(source):
    sections = []
    for title, paragraphs in read(source, 'imprint.json'):
        content = []
        for paragraph in paragraphs:
            if paragraph.startswith('E-Mail:'):
                content.append('<p>E-Mail: <a href="mailto:hello@smeerws.at">hello@smeerws.at</a></p>')
            elif paragraph.startswith('Telefon:'):
                content.append('<p>Telefon: <a href="tel:+436767354716">+43 676 7354716</a></p>')
            elif paragraph.startswith('Zugang zu'):
                content.append('<p>Zugang zu den Rechtsvorschriften: <a href="https://www.ris.bka.gv.at/">Rechtsinformationssystem des Bundes</a></p>')
            else:
                content.append(f'<p>{e(paragraph)}</p>')
        sections.append(f'<section><h2>{e(title)}</h2>{"".join(content)}</section>')
    return f'''<article class="legal-page"><p class="eyebrow">Rechtliche Angaben</p><h1>Impressum</h1>{''.join(sections)}<p class="legal-date">Stand: 1. Dezember 2026</p></article>'''


def privacy(source):
    sections = []
    overrides = {
        'Keine Reichweitenmessung und kein Tracking': ['Die hier umgesetzte Website verwendet keine Analyse-, Marketing- oder Trackingdienste. Es findet keine werbliche Profilbildung statt. Schriftarten und Bilder werden mit der Website ausgeliefert; externe Karten, Videos und Social-Media-Inhalte werden nicht automatisch geladen.'],
        'Cookies und lokale Speicherung': ['Die hier umgesetzte Website setzt keine Cookies und verwendet weder Local Storage noch Session Storage. Angaben im Anfragedialog werden nur im geöffneten Browser verarbeitet, um eine E-Mail vorzubereiten. Sie werden nicht an einen Website-Server gesendet.'],
        'Links zu externen Angeboten': ['Videos, AR-Anwendungen, Spiele und externe Anmeldeseiten werden lediglich verlinkt, nicht eingebettet. Erst wenn Sie einen externen Link öffnen, wird eine Verbindung zur Zielseite hergestellt. Dabei können insbesondere Ihre IP-Adresse und technische Verbindungsdaten an deren Anbieter übermittelt werden. Für die Verarbeitung auf der Zielseite gelten die dortigen Datenschutzhinweise. Die Website verwendet keine Klickmessung und unterbindet die Übermittlung der verweisenden Seitenadresse durch die Referrer-Einstellung.'],
        'Workshoptermine und Buchungen': ['Sie können eigene Workshoptermine per E-Mail anfragen oder ein Gruppenangebot anfordern. Die Website bestätigt keine Buchungen und verarbeitet keine Zahlungen. Bei Terminen externer Veranstalter führt der Anmeldelink zu deren Website; Anmeldung und Buchungsabwicklung erfolgen dort. Eine Anfrage ist keine Newsletteranmeldung.'],
    }
    for title, paragraphs in read(source, 'privacy.json')['sections']:
        if title == 'Stand und noch offene Angaben':
            continue
        content = []
        for text in overrides.get(title, paragraphs):
            if text.startswith('['):
                # Preserve actual operational unknowns, rather than inventing providers.
                if title == 'Speicherung von Namenslisten in Google Drive':
                    content.append(f'<aside class="legal-pending">{e(text.strip("[]"))}</aside>')
                elif title in ['Betrieb und Hosting der Website', 'Kontakt und Anfragen per E-Mail']:
                    text = ('Vor Veröffentlichung zu klären: Welche personenbezogenen Daten enthalten die Apache-Protokolle? Wann werden sie tatsächlich gelöscht, auch in Backups? Genannt wurde eine Rotation innerhalb eines Jahres; Rotation allein bestätigt keine Löschung. Die Auftragsverarbeitung und Vertragskette mit Keyweb sowie mögliche weitere technische Empfänger sind noch zu prüfen.' if title == 'Betrieb und Hosting der Website' else 'Vor Veröffentlichung zu ergänzen: konkrete Löschpraxis und Aufbewahrungsfristen für abgeschlossene E-Mail-Anfragen und Backups. Vertrags- und Zugriffsverhältnisse der technischen Betreuung sowie etwaige weitere Empfänger oder Drittlandübermittlungen sind zu prüfen.')
                    content.append(f'<aside class="legal-pending">{e(text)}</aside>')
                continue
            text = text.replace('Für die geplante erste Website-Version ist kein serverseitiges Kontaktformular vorgesehen.', 'Die Website verwendet kein serverseitiges Kontaktformular.')
            text = text.replace('Eine automatisierte Entscheidungsfindung einschließlich Profiling ist für die Website nicht vorgesehen.', 'Die Website verwendet keine automatisierte Entscheidungsfindung einschließlich Profiling.')
            if title == 'Beschwerderecht':
                content.append('<p>Wenn Sie der Ansicht sind, dass die Verarbeitung Ihrer Daten gegen Datenschutzrecht verstößt, können Sie sich bei einer zuständigen Aufsichtsbehörde beschweren. In Österreich ist dies die <a href="https://dsb.gv.at/">Österreichische Datenschutzbehörde</a>.</p>')
            else:
                content.append(f'<p>{e(text)}</p>')
        sections.append(f'<section><h2>{e(title)}</h2>{"".join(content)}</section>')
    return f'''<article class="legal-page"><p class="eyebrow">Rechtliche Angaben / lokaler Entwurf</p><h1>Datenschutz</h1><aside class="legal-pending">Dieser Entwurf beschreibt die lokale Umsetzung. Vor Veröffentlichung müssen die gekennzeichneten Angaben zum Serverbetrieb, E-Mail-Dienst und zur Aufbewahrung ergänzt und die tatsächliche Serverkonfiguration geprüft werden.</aside>{''.join(sections)}<p class="legal-date">Entwurfsstand: 1. Dezember 2026</p></article>'''
