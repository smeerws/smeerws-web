"""Werkkarten (Ausstellungsschilder) für die eigenen Werke erzeugen.

Liest die Werke aus website/data/artworks.json und schreibt eine Druckseite
mit A6-Karten (quer), vier Karten pro A4-Blatt (quer), mit Schnittlinien.

Aufruf vom Repository-Verzeichnis aus:

    python scripts/werkkarten.py                      # alle Werke
    python scripts/werkkarten.py sehe-dich vorstoss   # nur diese Werke
    python scripts/werkkarten.py --ohne-qr            # ohne QR-Codes

Danach druck/werkkarten.html im Browser öffnen und drucken
(Querformat, Ränder: keine, Skalierung 100 %) oder als PDF speichern.
"""
import argparse
import base64
import json
from html import escape
from pathlib import Path

from qr import qr_svg

BASE_URL = 'https://smeerws.at'
ARTIST = 'DI Susanne Meerwald-Stadler'
EMAIL = 'hello@smeerws.at'
CARDS_PER_PAGE = 4

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'website' / 'data' / 'artworks.json'
LOGO = ROOT / 'website' / 'assets' / 'images' / 'logo-smeerws.png'
DEFAULT_OUTPUT = ROOT / 'druck' / 'werkkarten.html'


def price_line(work):
    status = work.get('status')
    if status == 'verkauft':
        return 'Verkauft'
    if status == 'transformiert':
        return ''
    if work.get('price'):
        return f"{work['price']:,.0f} €".replace(',', '.')
    return 'Preis auf Anfrage'


def hint_line(work):
    if 'digital' not in work.get('categories', []):
        return ''
    if 'objekte' in work['categories']:
        return 'Interaktive Arbeit – mehr dazu über den QR-Code'
    return 'Mit digitaler Erweiterung – mehr dazu über den QR-Code'


def card(work, logo_src, with_qr):
    e = escape
    meta = ' · '.join(e(str(v)) for v in (work.get('medium'), work.get('dimensions')) if v)
    price = price_line(work)
    hint = hint_line(work)
    inquiry = f'<p class="inquiry">Anfragen: {EMAIL}</p>' if price and price != 'Verkauft' else ''
    qr = ''
    if with_qr:
        url = f"{BASE_URL}/{work['slug']}.html"
        qr = f'<figure class="qr">{qr_svg(url)}<figcaption>Mehr zum Werk</figcaption></figure>'
    return f'''<article class="card">
  <header><img class="logo" src="{logo_src}" alt="smeerws"><span class="artist">{e(ARTIST)}</span></header>
  <div class="body">
    <h2>{e(work['title'])}</h2>
    <p class="year">{e(str(work.get('year', '')))}</p>
    <p class="meta">{meta}</p>
    {f'<p class="hint">{e(hint)}</p>' if hint else ''}
  </div>
  <footer><div>{f'<p class="price">{e(price)}</p>' if price else ''}{inquiry}</div>{qr}</footer>
</article>'''


CSS = '''
@page { size: A4 landscape; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { font-family: Arial, Helvetica, sans-serif; color: #141414; background: #e9e9e9;
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.help { max-width: 297mm; margin: 10mm auto 0; font-size: 14px; line-height: 1.5; }
.sheet { width: 297mm; height: 210mm; margin: 10mm auto; background: #fff;
         display: grid; grid-template-columns: 148.5mm 148.5mm; grid-template-rows: 105mm 105mm;
         box-shadow: 0 2px 12px rgba(0,0,0,.15); page-break-after: always; break-after: page; }
.card, .blank { outline: 0.2mm dashed #b5b5b5; outline-offset: -0.1mm; }
.card { padding: 9mm 10mm 8mm; display: flex; flex-direction: column; overflow: hidden; }
.card header { display: flex; justify-content: space-between; align-items: flex-start; }
.logo { width: 21mm; height: auto; }
.artist { font-size: 7.5pt; letter-spacing: .06em; text-transform: uppercase; color: #626262; }
.body { margin-top: 5mm; }
h2 { font-size: 21pt; line-height: 1.05; margin: 0; letter-spacing: -.01em; }
.year { font-size: 11pt; margin: 1.5mm 0 0; }
.meta { font-size: 9.5pt; line-height: 1.35; margin: 2.5mm 0 0; color: #333; }
.hint { font-size: 8.5pt; margin: 2mm 0 0; padding-left: 2.5mm; border-left: 0.6mm solid #141414; }
.card footer { margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end; gap: 6mm; }
.price { font-size: 14pt; font-weight: bold; margin: 0; }
.inquiry { font-size: 8pt; margin: 1mm 0 0; color: #626262; }
.qr { margin: 0; width: 24mm; text-align: center; }
.qr svg { width: 24mm; height: 24mm; display: block; }
.qr figcaption { font-size: 6.5pt; margin-top: 0.5mm; color: #626262; }
@media print {
  body { background: #fff; }
  .help { display: none; }
  .sheet { margin: 0; box-shadow: none; }
}
'''


def build(works, with_qr):
    logo_src = 'data:image/png;base64,' + base64.b64encode(LOGO.read_bytes()).decode('ascii')
    cards = [card(w, logo_src, with_qr) for w in works]
    cards += ['<div class="blank"></div>'] * (-len(cards) % CARDS_PER_PAGE)
    sheets = ''.join('<section class="sheet">' + ''.join(cards[i:i + CARDS_PER_PAGE]) + '</section>'
                     for i in range(0, len(cards), CARDS_PER_PAGE))
    return f'''<!DOCTYPE html>
<html lang="de">
<head><meta charset="utf-8"><title>Werkkarten · smeerws</title><style>{CSS}</style></head>
<body>
<p class="help"><strong>{len(works)} Werkkarten.</strong> Drucken mit Strg+P: Querformat,
Ränder „Keine“, Skalierung 100 %. Oder „Als PDF speichern“ für die Druckerei.
Entlang der gestrichelten Linien schneiden.</p>
{sheets}
</body>
</html>
'''


def main():
    parser = argparse.ArgumentParser(description='Werkkarten zum Ausdrucken erzeugen.')
    parser.add_argument('werke', nargs='*', help='Kurznamen der Werke (z. B. sehe-dich). Leer = alle.')
    parser.add_argument('--ohne-qr', action='store_true', help='Karten ohne QR-Code erzeugen.')
    parser.add_argument('--ausgabe', type=Path, default=DEFAULT_OUTPUT, help='Zieldatei (HTML).')
    args = parser.parse_args()

    works = json.loads(DATA.read_text(encoding='utf-8'))
    if args.werke:
        by_slug = {w['slug']: w for w in works}
        unknown = [s for s in args.werke if s not in by_slug]
        if unknown:
            parser.error(f"Unbekannt: {', '.join(unknown)}. Vorhanden: {', '.join(by_slug)}")
        works = [by_slug[s] for s in args.werke]

    args.ausgabe.parent.mkdir(parents=True, exist_ok=True)
    args.ausgabe.write_text(build(works, not args.ohne_qr), encoding='utf-8')
    print(f'{len(works)} Werkkarten geschrieben: {args.ausgabe}')


if __name__ == '__main__':
    main()
