"""Static checks for the public build (legal pages, contact data, no tracking)."""
from build_site import OUTPUT, build


def check():
    build()
    pages = {p.name: p.read_text(encoding='utf-8') for p in OUTPUT.glob('*.html')}
    for name, html in pages.items():
        assert 'Diese Folgeseite' not in html, name
        assert 'href="impressum.html"' in html and 'href="datenschutz.html"' in html
        if name != '404.html':
            assert 'noindex' not in html, name
        assert 'preview-note' not in html and 'Lokale Vorschau' not in html, name
        assert 'Entwurf' not in html and '[VOR VER' not in html, name
        assert '<iframe' not in html
        assert 'content="no-referrer"' in html
        assert '179254' not in html and '16.05.1980' not in html
        if name != 'impressum.html' and name != 'datenschutz.html':
            assert 'Schießstandstraße' not in html
    imprint = pages['impressum.html']
    for value in ['ATU74843468', '32038675', '38679445', '5061 Elsbethen', 'nicht im Firmenbuch', 'Wirtschaftskammer Salzburg', 'UBIT', 'Freizeit- und Sportbetriebe', 'tel:+436767354716']:
        assert value in imprint
    assert pages['kontakt.html'].count('data-subject=') == 6
    assert 'workshops.html#termine' in pages['kontakt.html']
    assert 'susanne-portraet-holzmann.webp' in pages['ueber-mich.html']
    privacy = pages['datenschutz.html']
    assert 'legal-pending' not in privacy
    assert 'Keyweb AG' in privacy and 'Zugriffsprotokolle' in privacy and 'zwölf Monaten' in privacy
    assert 'Google Ireland Limited' in privacy and 'Teilnahmelisten' in privacy
    for path in (OUTPUT / 'assets').glob('*.js'):
        source = path.read_text(encoding='utf-8')
        for token in ['fetch(', 'localStorage', 'sessionStorage', 'document.cookie', 'XMLHttpRequest']:
            assert token not in source, path
    print('PASS: all pages implemented, legal links everywhere, public contact/business data, six inquiry contexts, no embedded services or JS storage; privacy policy without open placeholders.')


if __name__ == '__main__':
    check()
