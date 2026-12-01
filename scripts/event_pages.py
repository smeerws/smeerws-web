"""Exhibitions and development projects from reviewed local content."""
import json
from html import escape as e
from urllib.parse import urlencode
from art_pages import load_works, image


def read(source, filename):
    return json.loads((source / 'data' / filename).read_text(encoding='utf-8'))


def figure(asset, caption):
    return f'<figure><img src="{asset["src"]}" width="{asset["width"]}" height="{asset["height"]}" alt="{e(caption, quote=True)}" loading="lazy"><figcaption>{e(caption)}</figcaption></figure>'


def inquiry(label, subject):
    href = 'mailto:hello@smeerws.at?' + urlencode({'subject': subject})
    return f'<a class="text-link inquiry-link" href="{e(href, quote=True)}" data-subject="{e(subject, quote=True)}">{e(label)} ↗</a>'


def dialog():
    return '''<dialog id="work-inquiry" aria-labelledby="inquiry-heading"><form method="dialog" class="dialog-close-form"><button aria-label="Anfrage schließen">Schließen ×</button></form>
    <h2 id="inquiry-heading">Anfrage</h2><p>Ihre unverbindliche Anfrage wird in Ihrem E-Mail-Programm vorbereitet. Hier werden keine Angaben versendet oder gespeichert.</p>
    <form id="inquiry-form"><label for="inquiry-name">Ihr Name</label><input id="inquiry-name" name="name" autocomplete="name" maxlength="150">
    <label for="inquiry-message">Ihre Nachricht</label><textarea id="inquiry-message" name="message" rows="5" maxlength="6000" required placeholder="Beschreiben Sie Ihr Vorhaben."></textarea>
    <p class="material-note">Empfängerin: hello@smeerws.at</p><button class="primary-button" type="submit">Im E-Mail-Programm öffnen ↗</button>
    <p class="material-note">Falls sich kein E-Mail-Programm öffnet, schreiben Sie bitte direkt an <a href="mailto:hello@smeerws.at">hello@smeerws.at</a>.</p></form></dialog><script src="assets/inquiry.js" defer></script>'''


def exhibitions(source):
    assets = read(source, 'event-images.json')
    f = lambda key, caption: figure(assets[key], caption)
    rows = []
    for row in read(source, 'exhibitions.json'):
        photo = figure(row['image'], f'{row["caption"]} / {row["title"]}') if row['image'] else ''
        rows.append(f'<article class="exhibition-row">{photo}<div><p class="eyebrow">{e(row["year"])}</p><h3>{e(row["title"])}</h3><p>{e(row["location"])}</p><p class="role-description">{e(row["role"])}</p></div></article>')
    return f'''<section class="page-intro"><p class="eyebrow">Arbeiten im Raum. Begegnungen vor Ort.</p><h1>Ausstellungen</h1>{inquiry('Ausstellung anfragen', 'Ausstellung anfragen')}</section>
    <article class="exhibition-feature" id="culture-screen"><div class="feature-grid"><div><p class="eyebrow">Rückblick / 2026</p><h2>Culture Screen</h2><p class="feature-subtitle">Ein Paravent als Weltbühne</p><p>9. Oktober – 15. November 2026<br>Hotel Austria – Museum der Stadt Bad Ischl</p>
    <h3>Mein Beitrag: Zeitleitung</h3><p>Interaktive Medieninstallation im Kontext des historischen Osaka-Paravents. Eigenständig entwickelt und umgesetzt.</p><a class="text-link" href="zeitleitung.html">Zum Werk ↗</a></div>{f('culture-poster','Fotografiertes Ausstellungsplakat / Culture Screen')}</div>
    <div class="event-photos">{f('culture-work','Zeitleitung in der Ausstellung / 2026')}{f('culture-event','Veranstaltung im Museum der Stadt Bad Ischl')}</div></article>
    <article class="exhibition-feature" id="mental-load"><div class="feature-grid"><div><p class="eyebrow">Rückblick / 2026</p><h2>Mental Load</h2><p class="feature-subtitle">Unsichtbare Arbeit</p><p>Gruppenausstellung</p>
    <ul class="stations"><li>6.–16. Mai 2026 / Bad Ischl: Trinkhalle, Sudhaus und Galerie am Fluss</li><li>9. Mai – 22. November 2026 / Venedig, ECC Venice Biennial, Palazzo Mora</li><li>1.–4. Juli 2026 / Angewandte Festival, Wien</li></ul>
    <h3>Mein Beitrag: Was man nicht sieht</h3><p>Eigenständig entwickelte und umgesetzte Installation mit Silhouette, holografischem Gesicht, Projektion und der VR-Erfahrung „Inside Mental Load“.</p><a class="text-link" href="was-man-nicht-sieht.html">Zum Werk ↗</a></div>{f('mental-poster','Ausstellungsplakat / Mental Load, Bad Ischl 2026')}</div>
    <div class="event-photos">{f('mental-installation','Installation in Bad Ischl')}{f('venice-room','Raumansicht Venedig, Palazzo Mora')}</div></article>
    <section class="past-exhibitions"><h2>Weitere Ausstellungen</h2><p>Meine Rollen: ausstellen, gemeinsam arbeiten und Ausstellungen organisieren.</p>{''.join(rows)}</section>
    <section class="section-rule request-section"><div><h2>Ausstellung anfragen</h2><p>Sie möchten meine Arbeiten zeigen? Ich freue mich über Ihre Anfrage.</p></div>{inquiry('Ausstellung anfragen', 'Ausstellung anfragen')}</section>{dialog()}'''


def credits(source):
    c = read(source, 'game-credits.json')
    roles = [('Fachliche Leitung', c['scientific_lead']), ('Game Direction / Programmierung', c['game_director_programmer']), ('Game Design / Storyboard', ' und '.join(c['game_design_storyboard'])), ('2D-Art', c['2d_artist']), ('3D / VR', c['3d_vr_artist']), ('UX-Beratung / Grubenbuch', c['ux_consulting_grubenbuch']), ('Sound / Musik', ' und '.join(c['sounds_music'])), ('Animation', c['animation'])]
    entries = ''.join(f'<div><dt>{e(role)}</dt><dd>{e(name)}</dd></div>' for role, name in roles)
    return f'<section class="game-credits"><h3>Team & Credits</h3><p>Im Auftrag der {e(c["commissioned_by"])}.</p><dl>{entries}</dl><p class="material-note">Weitere Unterstützung: {e("; ".join(c["additional_support"]))}.</p></section>'


def development(source):
    assets = read(source, 'event-images.json')
    works = {w['slug']: w for w in load_works(source)}
    specs = [
        ('bergbau', '… nach dem Kohlebergbau', 'Digitales Lernspiel', 'Ein Lernspiel für Jugendliche ab 15 Jahren über Kohleabbau, Grubenwasser und Ewigkeitsaufgaben. Drei Kapitel zu je 45 Minuten verbinden das Browserspiel mit dem begleitenden Grubenbuch.', 'Konzeption, Organisation aller Beteiligten, Programmierung und 3D-/VR-Gestaltung. Game Design und Storyboard sowie inhaltliche Abstimmung mit Prof. Dr. Sylke Hilberg.', 'enya', 'Spielfigur Enya / Forum Bergbau und Wasser', 'https://forum-bergbau-wasser.de/lernspiel/index_lernspiel.html', 'Zum Lernspiel'),
        ('stickerpass', 'Stickerpass', 'Maker Faire Salzburg / 2026', 'Ein Stickerpass mit Augmented Reality für die Maker Faire Salzburg 2026. Die Umsetzung verbindet Artivive mit KI-Werkzeugen.', 'Konzeption und Umsetzung mit Artivive und KI-Tools.', 'stickerpass', 'Stickerpass / Maker Faire Salzburg 2026 – Ausschnitt der bereitgestellten Aufnahme', None, None),
        ('inside-mental-load', 'Inside Mental Load', 'Virtual Reality', 'Eine VR-Erfahrung als Teil der Installation „Was man nicht sieht“. Gedanken und Stimmen verdichten sich im Raum.', 'Konzeption und Entwicklung der VR-Anwendung.', 'was-man-nicht-sieht', 'Werkfoto / VR-Ansicht wird ergänzt', 'was-man-nicht-sieht.html', 'Zum Kunstwerk'),
        ('zeitleitung', 'Zeitleitung', 'Interaktion & Echtzeit', 'Eine Kurbel bewegt einen Kartonbaum und beschleunigt den digitalen Verlauf von Licht, Wetter und Jahreszeiten. Material und digitale Landschaft reagieren gemeinsam.', 'Konzeption und Umsetzung der Installation mit Mechanik, Sensorik und Echtzeitanwendung in Unity.', 'zeitleitung', 'Installation / Culture Screen, 2026', 'zeitleitung.html', 'Zum Kunstwerk'),
        ('sehe-dich', 'Sehe dich', 'Augmented Reality', 'Eine zusätzliche Hand erweitert das Gemälde. Die digitale Ebene macht äußere Einflüsse auf eine Beziehung sichtbar.', 'Künstlerisches Konzept und Umsetzung der AR-Erweiterung.', 'sehe-dich', 'Gemälde / AR-Aufnahme wird ergänzt', 'sehe-dich.html', 'Zum Kunstwerk')]
    articles = []
    for slug, title, kind, body, role, photo, caption, href, link in specs:
        visual = figure(assets[photo], caption) if photo in assets else f'<figure>{image(works[photo])}<figcaption>{e(caption)}</figcaption></figure>'
        target = f'<a class="text-link" href="{href}">{link} ↗</a>' if href else '<p class="material-note">Eine Aufnahme der AR-Erweiterung wird hier noch ergänzt.</p>'
        articles.append(f'<article class="project-feature" id="{slug}"><div class="feature-grid"><div><p class="eyebrow">{e(kind)}</p><h2>{e(title)}</h2><p>{e(body)}</p><p class="role-description"><strong>Mein Beitrag:</strong> {e(role)}</p>{target}{inquiry("Ähnliches Projekt anfragen", "Projektanfrage: " + title)}</div>{visual}</div>{credits(source) if slug == "bergbau" else ""}</article>')
    return f'<section class="page-intro"><p class="eyebrow">Entwicklung & interaktive Projekte</p><h1>Ideen entwickeln.<br>Erfahrungen gestalten.</h1><p>Ich entwickle Software und interaktive Anwendungen – mit AR, VR und physischen Elementen, passend zur jeweiligen Idee.</p>{inquiry("Projekt anfragen", "Projekt anfragen")}</section>{"".join(articles)}<section class="section-rule request-section"><div><h2>Ihre Projektidee</h2><p>Schreiben Sie mir zu Ihrem Vorhaben, der Zielgruppe und dem vorgesehenen Rahmen.</p></div>{inquiry("Projekt anfragen", "Projekt anfragen")}</section>{dialog()}'
