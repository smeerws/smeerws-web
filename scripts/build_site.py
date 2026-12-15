"""Build the website into dist/ using only the Python standard library."""
import hashlib
import re
from html import escape
from pathlib import Path
from shutil import copy2, copytree
from string import Template
from art_pages import load_works, gallery, detail
from event_pages import exhibitions, development
from workshop_pages import workshops
from info_pages import about, contact, imprint, privacy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "website"
OUTPUT = ROOT / "dist"
SITE_URL = "https://smeerws.at"

NOT_FOUND = '''<section class="page-intro"><p class="eyebrow">Fehler 404</p><h1>Diese Seite gibt es nicht (mehr).</h1>
<p>Die Website wurde neu gestaltet, manche alten Adressen sind deshalb weggefallen.</p>
<p><a class="text-link" href="index.html">Zur Startseite ↗</a> <a class="text-link" href="kunst.html">Kunst ansehen ↗</a> <a class="text-link" href="kontakt.html">Kontakt ↗</a></p></section>'''

NAV = [
    ("Kunst", "kunst.html"),
    ("Ausstellungen", "ausstellungen.html"),
    ("Entwicklung", "entwicklung.html"),
    ("Workshops", "workshops.html"),
    ("Über mich", "ueber-mich.html"),
    ("Kontakt ↗", "kontakt.html"),
]


def layout(filename: str, title: str, description: str, content: str) -> str:
    links = []
    for label, href in NAV:
        is_art = filename in {w['slug'] + '.html' for w in load_works(SOURCE)}
        current = ' aria-current="page"' if href == filename else (' aria-current="location"' if is_art and href == 'kunst.html' else '')
        css = ' class="nav-contact"' if href == "kontakt.html" else ""
        links.append(f'<li{css}><a href="{href}"{current}>{escape(label)}</a></li>')
    template = Template((SOURCE / "templates/base.html").read_text(encoding="utf-8"))
    return template.substitute(
        title=escape(title), description=escape(description, quote=True),
        navigation="<ul>" + "".join(links) + "</ul>", content=content, year="2026",
    )


def add_versions() -> None:
    """Versionsnummer an Bild-, CSS- und JS-Adressen, damit Browser geänderte Dateien neu laden."""
    cache = {}

    def version(match):
        path = match.group(1)
        if path not in cache:
            file = OUTPUT / path
            cache[path] = hashlib.sha256(file.read_bytes()).hexdigest()[:8] if file.is_file() else None
        return f'{path}?v={cache[path]}' if cache[path] else path

    for page in OUTPUT.glob('*.html'):
        html = page.read_text(encoding='utf-8')
        page.write_text(re.sub(r'(assets/[\w./-]+\.(?:webp|png|jpe?g|svg|css|js))(?![\w?])', version, html), encoding='utf-8')


def build() -> None:
    OUTPUT.mkdir(exist_ok=True)
    copytree(SOURCE / "assets", OUTPUT / "assets", dirs_exist_ok=True)
    home = (SOURCE / "templates/home.html").read_text(encoding="utf-8")
    (OUTPUT / "index.html").write_text(layout(
        "index.html", "Kunst, Malerei & digitale Räume",
        "Kunst von DI Susanne Meerwald-Stadler: Malerei, Objekte und digitale Räume. Ausgewählte Werke, Ausstellungen, Entwicklung und Workshops.", home,
    ), encoding="utf-8")
    works = load_works(SOURCE)
    (OUTPUT / 'workshops.html').write_text(layout('workshops.html', 'Workshops & Vorträge', 'Workshops für Gruppen und aktuelle Termine zur Einzelanmeldung mit DI Susanne Meerwald-Stadler.', workshops(SOURCE)), encoding='utf-8')
    for filename, title, content in [('ausstellungen.html', 'Ausstellungen', exhibitions(SOURCE)), ('entwicklung.html', 'Entwicklung & interaktive Projekte', development(SOURCE))]:
        (OUTPUT / filename).write_text(layout(filename, title, title + ' von DI Susanne Meerwald-Stadler.', content), encoding='utf-8')
    (OUTPUT / 'kunst.html').write_text(layout('kunst.html', 'Kunst', 'Ausgewählte Malerei, Objekte, Installationen und digitale Erweiterungen von DI Susanne Meerwald-Stadler.', gallery(works)), encoding='utf-8')
    for work in works:
        filename = work['slug'] + '.html'
        (OUTPUT / filename).write_text(layout(filename, work['title'], f'{work["title"]} · {work["year"]} · {work["medium"]}. Kunst von DI Susanne Meerwald-Stadler.', detail(work, {w['slug']: w['title'] for w in works})), encoding='utf-8')
    for filename, title, content in [
        ('ueber-mich.html', 'DI Susanne Meerwald-Stadler', about()),
        ('kontakt.html', 'Kontakt', contact()),
        ('impressum.html', 'Impressum', imprint(SOURCE)),
        ('datenschutz.html', 'Datenschutz', privacy(SOURCE)),
    ]:
        (OUTPUT / filename).write_text(layout(filename, title, title + ' – smeerws, DI Susanne Meerwald-Stadler.', content), encoding='utf-8')
    not_found = layout('404.html', 'Seite nicht gefunden', 'Diese Seite gibt es auf smeerws.at nicht (mehr).', NOT_FOUND)
    # Die Fehlerseite wird unter beliebigen Adressen ausgeliefert, daher absolute Basis.
    (OUTPUT / '404.html').write_text(not_found.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  <base href="/">\n  <meta name="robots" content="noindex">', 1), encoding='utf-8')
    add_versions()
    copy2(SOURCE / 'server' / '.htaccess', OUTPUT / '.htaccess')
    pages = sorted(p.name for p in OUTPUT.glob('*.html') if p.name != '404.html')
    urls = ''.join(f'  <url><loc>{SITE_URL}/{"" if p == "index.html" else p}</loc></url>\n' for p in pages)
    (OUTPUT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding='utf-8')
    (OUTPUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(pages)} pages (+ 404) in {OUTPUT}")


if __name__ == "__main__":
    build()
