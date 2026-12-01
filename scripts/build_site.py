"""Build the local v2 preview using only the Python standard library."""
from html import escape
from pathlib import Path
from shutil import copytree
from string import Template
from art_pages import load_works, gallery, detail
from event_pages import exhibitions, development
from workshop_pages import workshops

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

# Page shells establish the shared layout and destinations for the next stages.
# Keep these visibly marked in this local preview; they are not final content.
PAGES = {
    "kunst.html": ("Kunst", "Malerei, Objekte, Installationen und digitale Erweiterungen.", 2),
    "vorstoss.html": ("Vorstoß", "2024 · Acryl / Mischtechnik · 100 × 100 × 1 cm.", 2),
    "sehe-dich.html": ("Sehe dich", "2024 · Acryl auf Leinwand mit AR · 100 × 100 × 1 cm. Verfügbar · 1.050 €.", 2),
    "zeitleitung.html": ("Zeitleitung", "2026 · Interaktive Medieninstallation mit Karton, Seife, Mechanik und einer Echtzeitanwendung.", 2),
    "was-man-nicht-sieht.html": ("Was man nicht sieht", "2026 · Installation mit Silhouette, holografischem Gesicht, Projektion und VR-Erweiterung.", 2),
    "stiller-beobachter.html": ("Stiller Beobachter", "2026 · Acryl auf Leinwand · 100 × 100 cm · verkauft.", 2),
    "ausstellungen.html": ("Ausstellungen", "Ausstellungen, künstlerische Beiträge und die Organisation gemeinsamer Ausstellungsprojekte.", 3),
    "entwicklung.html": ("Entwicklung & interaktive Projekte", "Ich entwickle Software und interaktive Anwendungen – mit AR, VR und physischen Elementen, passend zur jeweiligen Idee.", 3),
    "workshops.html": ("Workshops & Vorträge", "Für Einrichtungen und Gruppen sowie zu festgelegten Terminen für Einzelpersonen.", 4),
    "ueber-mich.html": ("DI Susanne Meerwald-Stadler", "Künstlerin und Entwicklerin. Meine Arbeitsweisen reichen von intuitiver Malerei über Materialexperimente bis zu recherchierten konzeptionellen Arbeiten.", 5),
}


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
    for filename, (title, text, stage) in PAGES.items():
        if stage in [2, 3, 4]:
            continue
        content = f'''<article class="draft-page">
          <p class="eyebrow">Vorschauseite</p><h1>{escape(title)}</h1>
          <p>{escape(text)}</p>
          <aside class="draft-status">Diese Folgeseite wird in Etappe {stage} umgesetzt. Die aktuelle Etappe umfasst die Startseite und die gemeinsame technische Grundlage.</aside>
          <a class="text-link" href="index.html">Zur Startseite <span aria-hidden="true">↗</span></a>
        </article>'''
        (OUTPUT / filename).write_text(layout(filename, title, text, content), encoding="utf-8")
    works = load_works(SOURCE)
    (OUTPUT / 'workshops.html').write_text(layout('workshops.html', 'Workshops & Vorträge', 'Workshops für Gruppen und aktuelle Termine zur Einzelanmeldung mit DI Susanne Meerwald-Stadler.', workshops(SOURCE)), encoding='utf-8')
    for filename, title, content in [('ausstellungen.html', 'Ausstellungen', exhibitions(SOURCE)), ('entwicklung.html', 'Entwicklung & interaktive Projekte', development(SOURCE))]:
        (OUTPUT / filename).write_text(layout(filename, title, title + ' von DI Susanne Meerwald-Stadler.', content), encoding='utf-8')
    (OUTPUT / 'kunst.html').write_text(layout('kunst.html', 'Kunst', 'Ausgewählte Malerei, Objekte, Installationen und digitale Erweiterungen von DI Susanne Meerwald-Stadler.', gallery(works)), encoding='utf-8')
    for work in works:
        filename = work['slug'] + '.html'
        (OUTPUT / filename).write_text(layout(filename, work['title'], f'{work["title"]} · {work["year"]} · {work["medium"]}. Kunst von DI Susanne Meerwald-Stadler.', detail(work)), encoding='utf-8')
    contact = '''<article class="draft-page"><p class="eyebrow">Kontakt</p>
      <h1>Schreiben Sie mir.</h1>
      <p>Sie interessieren sich für ein Werk, planen eine Ausstellung oder möchten einen Workshop oder ein Projekt anfragen?</p>
      <a class="text-link" href="mailto:hello@smeerws.at">hello@smeerws.at <span aria-hidden="true">↗</span></a>
      <p>Telefonische Gespräche nach Terminvereinbarung.</p>
      <aside class="draft-status">Die vollständige Kontaktseite mit den einzelnen Anfragewegen folgt in Etappe 5.</aside>
    </article>'''
    (OUTPUT / "kontakt.html").write_text(layout("kontakt.html", "Kontakt", "Kontakt zu DI Susanne Meerwald-Stadler, smeerws.", contact), encoding="utf-8")
    for filename, title in [("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")]:
        content = f'''<article class="draft-page"><p class="eyebrow">Rechtliche Angaben / Vorschauseite</p><h1>{title}</h1>
          <p>Die vorbereiteten Rechtstexte werden nach Festlegung der technischen Betriebsbedingungen in Etappe 5 eingebunden und geprüft.</p>
          <aside class="draft-status">Lokale Vorschau, nicht zur Veröffentlichung bestimmt.</aside>
          <a class="text-link" href="kontakt.html">Kontakt <span aria-hidden="true">↗</span></a></article>'''
        (OUTPUT / filename).write_text(layout(filename, title, title + " – lokaler Entwurf", content), encoding="utf-8")
    (OUTPUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    print(f"Built {len(list(OUTPUT.glob('*.html')))} local preview pages in {OUTPUT}")


if __name__ == "__main__":
    build()
