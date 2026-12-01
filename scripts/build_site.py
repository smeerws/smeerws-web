"""Build the local v2 preview using only the Python standard library."""
from html import escape
from pathlib import Path
from shutil import copytree
from string import Template
from art_pages import load_works, gallery, detail
from event_pages import exhibitions, development
from workshop_pages import workshops
from info_pages import about, contact, imprint, privacy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "website"
OUTPUT = ROOT / "dist"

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
        (OUTPUT / filename).write_text(layout(filename, work['title'], f'{work["title"]} · {work["year"]} · {work["medium"]}. Kunst von DI Susanne Meerwald-Stadler.', detail(work)), encoding='utf-8')
    for filename, title, content in [
        ('ueber-mich.html', 'DI Susanne Meerwald-Stadler', about()),
        ('kontakt.html', 'Kontakt', contact()),
        ('impressum.html', 'Impressum', imprint(SOURCE)),
        ('datenschutz.html', 'Datenschutz', privacy(SOURCE)),
    ]:
        (OUTPUT / filename).write_text(layout(filename, title, title + ' – smeerws, DI Susanne Meerwald-Stadler.', content), encoding='utf-8')
    (OUTPUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    print(f"Built {len(list(OUTPUT.glob('*.html')))} local preview pages in {OUTPUT}")


if __name__ == "__main__":
    build()
