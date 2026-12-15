"""Public artwork pages. Only reviewed fields from website/data are published."""
import json
import re
from html import escape as e
from urllib.parse import urlencode

LABELS = {'malerei': 'Malerei', 'objekte': 'Objekte & Installationen', 'digital': 'Digitale Erweiterungen'}
STATUS = {'verfuegbar': 'Verfügbar', 'verkauft': 'Verkauft', 'transformiert': 'Transformiert'}


def load_works(source):
    works = json.loads((source / 'data/artworks.json').read_text(encoding='utf-8'))
    assert len({w['slug'] for w in works}) == len(works)
    for w in works:
        assert w['status'] in [None, *STATUS]
        assert set(w['categories']).issubset(LABELS)
        assert w['price'] is None or (w['slug'] == 'sehe-dich' and w['price'] == 1050)
    return sorted(works, key=lambda w: (-w['year'], w['title'].casefold()))


def image(w, lazy=True):
    # Existing derivatives are never stretched beyond the source dimensions.
    sizes = [640, 1200] + ([1800] if w['width'] >= 1800 else [])
    srcset = ', '.join(f'assets/images/{w["slug"]}-{s}.webp {s}w' for s in sizes)
    return f'<img src="assets/images/{w["slug"]}-1200.webp" srcset="{srcset}" sizes="(max-width: 760px) calc(100vw - 48px), 50vw" alt="{e(w["alt"], quote=True)}" width="{w["width"]}" height="{w["height"]}"' + (' loading="lazy"' if lazy else '') + '>'


def status(w):
    return f'<span class="work-status">{STATUS[w["status"]]}</span>' if w['status'] else ''


def gallery(works):
    archived = any(w['status'] in ['verkauft', 'transformiert'] for w in works)
    buttons = [('all', 'Alle Arbeiten'), *LABELS.items(), *([('archiv', 'Archiv')] if archived else [])]
    controls = ''.join(f'<button type="button" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">{e(label)}</button>' for key, label in buttons)
    cards = []
    for w in works:
        cats = ' '.join(w['categories'] + (['archiv'] if w['status'] in ['verkauft', 'transformiert'] else []))
        cards.append(f'''<article class="gallery-card" data-year="{w['year']}" data-title="{e(w['title'], quote=True)}" data-categories="{cats}">
        <a class="artwork-link" href="{w['slug']}.html"><figure>{image(w)}<figcaption><span class="work-title">{e(w['title'])}</span><span aria-hidden="true">↗</span><span class="work-meta">{w['year']} · {e(w['medium'])}</span></figcaption></figure>{status(w)}</a></article>''')
    return f'''<section class="art-index"><p class="eyebrow">DI Susanne Meerwald-Stadler</p><h1>Kunst</h1>
    <p class="art-intro">Malerei, Objekte und digitale Erweiterungen. Entdecken Sie die ausgewählten Arbeiten.</p>
    <div class="gallery-controls" hidden><div class="filter-buttons" role="group" aria-label="Arbeiten filtern">{controls}</div>
    <label class="sort-label">Entstehungsjahr <select id="year-sort"><option value="newest">Neueste zuerst</option><option value="oldest">Älteste zuerst</option></select></label></div>
    <p class="gallery-help">Arbeiten mit digitalen Erweiterungen finden Sie auch in ihrer jeweiligen Materialkategorie.{' Das Archiv zeigt verkaufte oder transformierte Werke.' if archived else ''}</p>
    <p id="gallery-count" role="status" aria-live="polite">{len(works)} Arbeiten</p>
    <div class="gallery-grid">{''.join(cards)}</div><p id="gallery-empty" hidden>In dieser Auswahl sind derzeit keine Arbeiten enthalten.</p></section>
    <script src="assets/gallery.js" defer></script>'''


def detail(w, titles=None):
    label = 'Frage zum Werk' if w['status'] in ['verkauft', 'transformiert'] else 'Werk anfragen'
    subject = f'{label}: {w["title"]}'
    mailto = 'mailto:hello@smeerws.at?' + urlencode({'subject': subject})
    price = '<p class="work-price">1.050 €</p>' if w['price'] else ''
    dimensions = f'<dt>Maße (B × H × T)</dt><dd>{e(w["dimensions"])}</dd>' if w['dimensions'] and re.match(r'\d+ × \d+ × \d+', w['dimensions']) else (f'<dt>Maße (B × H)</dt><dd>{e(w["dimensions"])}</dd>' if w['dimensions'] else '')
    extension = f'<section class="extension-note"><h2>Digitale Erweiterung</h2><p>{e(w["extension"])}</p></section>' if w['extension'] else ''
    story_list = w.get('story') or []
    lead = story_list[0] if story_list else w['text']
    story = '<section class="extension-note work-story"><h2>Zum Werk</h2>' + ''.join(f'<p>{e(t)}</p>' for t in story_list[1:]) + '</section>' if len(story_list) > 1 else ''
    interaction = f'<figcaption class="work-interaction">{e(w["interaction"])}</figcaption>' if w.get('interaction') else ''
    titles = titles or {}
    related = ''.join(f'<dt>{label}</dt><dd><a href="{w[key]}.html">{e(titles.get(w[key], w[key]))}</a></dd>' for key, label in [('origin', 'Hervorgegangen aus'), ('successor', 'Aufgegangen in')] if w.get(key))
    handover = '<p class="material-note">Persönliche Übergabe nach Vereinbarung im Raum Salzburg und im Salzkammergut.</p>' if w['status'] == 'verfuegbar' else ''
    return f'''<article class="work-detail"><a class="text-link" href="kunst.html">← Alle Arbeiten</a>
    <div class="work-detail-grid"><figure>{image(w, False)}{interaction}</figure><div class="work-information"><p class="eyebrow">{w['year']} / {e(' · '.join(LABELS[c] for c in w['categories']))}</p>
    <h1>{e(w['title'])}</h1><p>{e(lead)}</p><dl><dt>Technik</dt><dd>{e(w['medium'])}</dd>{dimensions}{related}<dt>Künstlerin</dt><dd>DI Susanne Meerwald-Stadler</dd></dl>
    {status(w)}{price}<a class="inquiry-link text-link" href="{e(mailto, quote=True)}" data-subject="{e(subject, quote=True)}">{label} ↗</a>{handover}</div></div>{story}{extension}</article>
    <dialog id="work-inquiry" aria-labelledby="inquiry-heading"><form method="dialog" class="dialog-close-form"><button aria-label="Anfrage schließen">Schließen ×</button></form>
    <h2 id="inquiry-heading">{label}: {e(w['title'])}</h2><p>Ihre unverbindliche Anfrage wird in Ihrem E-Mail-Programm vorbereitet. Hier werden keine Angaben versendet oder gespeichert.</p>
    <form id="inquiry-form"><label for="inquiry-name">Ihr Name</label><input id="inquiry-name" name="name" autocomplete="name" maxlength="150">
    <label for="inquiry-message">Ihre Nachricht</label><textarea id="inquiry-message" name="message" rows="5" maxlength="6000" required placeholder="Was möchten Sie zu diesem Werk wissen?"></textarea>
    <p class="material-note">Empfängerin: hello@smeerws.at</p><button class="primary-button" type="submit">Im E-Mail-Programm öffnen ↗</button>
    <p class="material-note">Falls sich kein E-Mail-Programm öffnet, schreiben Sie bitte direkt an <a href="mailto:hello@smeerws.at">hello@smeerws.at</a>.</p></form></dialog>
    <script src="assets/inquiry.js" defer></script>'''
