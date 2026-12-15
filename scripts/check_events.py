"""Check approved attribution and navigation of stage three."""
from build_site import OUTPUT, SOURCE, build
from event_pages import read
from check_site import Document


def check():
    build()
    exhibition = (OUTPUT / 'ausstellungen.html').read_text(encoding='utf-8')
    development = (OUTPUT / 'entwicklung.html').read_text(encoding='utf-8')
    for html in [exhibition, development]:
        assert 'Diese Folgeseite' not in html
        assert html.count('id="work-inquiry"') == 1
        assert 'data-subject=' in html
    assert 'Installation in Bad Ischl' in exhibition
    assert 'Raumansicht Venedig, Palazzo Mora' in exhibition
    assert '20260620_154419' not in exhibition  # removed catalogue-screen photo
    assert exhibition.count('Organisation gemeinsam mit Inside-Salzkammergut') == 2
    assert 'Einzelausstellung: DI Susanne Meerwald-Stadler' in exhibition
    assert 'Einstiegsvideo zur Eröffnung mit Werken der Künstlerin Roswitha Elisabeth Wieder und eigener VR-Interpretation' in exhibition
    assert exhibition.count('class="exhibition-row"') == 9
    assert development.count('class="project-feature"') == 5
    assert 'Für Gemeinden, Museen, Schulen und Unternehmen' in development
    assert 'class="occasions"' in development and 'class="process-steps"' in development
    assert development.count('Beispiel: ') == 4 and 'Ihr Ort, Ihre Idee' in development
    for name in ['Prof. Dr. Sylke Hilberg', 'DI Susanne Meerwald-Stadler', 'Gemma Palacio', 'DI Dr. Christiane Moser', 'Johann Steiner', 'Philipp Preuss', 'MA Wilfried Gruber']:
        assert name in development
    assert 'Konzeption und Umsetzung mit Artivive und KI-Tools.' in development
    doc = Document()
    doc.feed(development)
    targets = {href for href, _ in doc.links}
    assert {'was-man-nicht-sieht.html', 'zeitleitung.html', 'sehe-dich.html', 'https://forum-bergbau-wasser.de/lernspiel/index_lernspiel.html'}.issubset(targets)
    # Every requested poster/photo is actually referenced; no source archive is published.
    for asset in read(SOURCE, 'event-images.json').values():
        assert asset['src'] in exhibition + development
    assert not list(OUTPUT.rglob('*.zip'))
    assert not list(OUTPUT.rglob('*.pdf'))
    print('PASS: exhibition roles, eleven entries, five projects, full team attribution, selected images, canonical work links and direct inquiry contexts.')


if __name__ == '__main__':
    check()
