"""Check the .htaccess redirects of the old Pelican site against the new pages."""
import re
from pathlib import Path

from build_site import OUTPUT, SOURCE, build

# Adressen der alten Website, erfasst am 4. Dezember 2026 von https://smeerws.at/
OLD_PAGES = '''/category/acryl-malerei.html /category/acryl-malerei2.html /category/vr-photomalerei.html
/category/vr-modellieren.html /category/vr-werkzeuge.html /category/sammelsurium.html /pages/about.html
/en /en/ /klamm-2018.html /bc2018.html /zansibar-2018.html /dirndlorange.html /dirndlgray.html /vrtools.html
/takeoff-2018.html /fiftymodels.html /night-2018.html /sometimes-2018.html /fua-2018.html /dicke-dame-2017.html
/mensch-2017.html /index2.html /index3.html /stille-wasser-2017.html /verwurzelt-2017.html
/sommergewitter-2016.html /lebensgeister-2016.html /rosenbaum-2016.html /herbstwarm-2016.html
/bergluft-2016.html /wanderer-2015.html /traumwasser-2015.html /stadthitze-2015.html /nacht-2015.html
/lebensgeister-2015.html /look-2015.html /tag/tilt-brush.html /en/index.html /en/index2.html
/en/category/acrylic-painting.html /en/category/acrylic-painting2.html /en/category/vr-photopainting.html
/en/category/vr-sculpting.html /en/category/vr-tools.html /en/category/ragbag.html /en/pages/about.html
/en/klamm-2018.html /en/bc2018.html /en/vrtools.html /en/fiftymodels.html /en/look-2015.html
/en/tag/tilt-brush.html /archives.html /feeds/all.atom.xml'''.split()

EXPECTED = {'/pages/about.html': '/ueber-mich.html', '/en/pages/about.html': '/ueber-mich.html',
            '/klamm-2018.html': '/kunst.html', '/category/acryl-malerei2.html': '/kunst.html',
            '/vrtools.html': '/entwicklung.html', '/en/category/vr-tools.html': '/entwicklung.html',
            '/bc2018.html': '/', '/en': '/', '/en/look-2015.html': '/kunst.html'}


def rules():
    text = (SOURCE / 'server' / '.htaccess').read_text(encoding='utf-8')
    return [(re.compile(m[0]), m[1]) for m in re.findall(r'^\s*RedirectMatch 301 (\S+) (\S+)$', text, re.M)]


def target(path, compiled):
    return next((dest for pattern, dest in compiled if pattern.search(path)), None)


def check():
    build()
    compiled = rules()
    for old in OLD_PAGES:
        dest = target(old, compiled)
        assert dest, f'Alte Adresse ohne Weiterleitung: {old}'
        assert dest == '/' or (OUTPUT / dest.lstrip('/')).is_file(), f'Ziel fehlt: {old} -> {dest}'
    for old, dest in EXPECTED.items():
        assert target(old, compiled) == dest, (old, target(old, compiled), dest)
    for page in OUTPUT.glob('*.html'):
        assert target('/' + page.name, compiled) is None, f'Neue Seite wird umgeleitet: {page.name}'
    for path in ['/', '/assets/site.css', '/sitemap.xml', '/robots.txt']:
        assert target(path, compiled) is None, path
    assert (OUTPUT / '.htaccess').is_file() and (OUTPUT / '404.html').is_file()
    assert '<base href="/">' in (OUTPUT / '404.html').read_text(encoding='utf-8')
    print(f'PASS: {len(OLD_PAGES)} alte Adressen weitergeleitet, keine neue Seite betroffen, 404-Seite vorhanden.')


if __name__ == '__main__':
    check()
