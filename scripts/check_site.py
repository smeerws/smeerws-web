"""Check navigation, artwork targets, accessibility basics and local-only assets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build_site import OUTPUT, build


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.images = []
        self.headings = []
        self.descriptions = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, f"Duplicate ID: {attrs['id']}"
            self.ids.add(attrs["id"])
        if tag == "h1":
            self.headings.append(attrs)
        if tag == "meta" and attrs.get("name") == "description":
            self.descriptions.append(attrs["content"])
        if tag == "img":
            self.images.append(attrs)
            assert attrs.get("alt"), f"Missing image alternative: {attrs}"
            assert attrs.get("width") and attrs.get("height"), "Image dimensions missing"
        if tag == "a" and "href" in attrs:
            self.links.append((attrs["href"], "link"))
        if tag in {"img", "script"} and "src" in attrs:
            self.links.append((attrs["src"], "asset"))
        if tag == "link" and "href" in attrs:
            self.links.append((attrs["href"], "asset"))
        if "srcset" in attrs:
            self.links.extend((value.strip().split()[0], "asset") for value in attrs["srcset"].split(","))


def check():
    build()
    docs = {}
    for path in OUTPUT.glob("*.html"):
        doc = Document()
        doc.feed(path.read_text(encoding="utf-8"))
        assert len(doc.headings) == 1, f"Expected one H1: {path.name}"
        assert len(doc.descriptions) == 1 and doc.descriptions[0]
        docs[path.name] = doc
    checked = 0
    for name, doc in docs.items():
        for url, kind in doc.links:
            ref = urlsplit(url)
            if ref.scheme:
                assert kind != "asset", f"Remote asset found in {name}: {url}"
                assert ref.scheme in {"mailto", "https", "tel"}
                continue
            target = (OUTPUT / unquote(ref.path)).resolve() if ref.path else OUTPUT / name
            assert target.is_relative_to(OUTPUT.resolve()), f"Reference leaves build: {url}"
            assert target.is_file(), f"Broken target in {name}: {url}"
            if ref.fragment:
                assert ref.fragment in docs[target.name].ids, f"Broken anchor: {name} -> {url}"
            checked += 1
    home = docs["index.html"]
    assert len(home.images) == 8, "Expected logo, five artworks, portrait and footer logo"
    assert {"vorstoss.html", "sehe-dich.html", "zeitleitung.html", "was-man-nicht-sieht.html", "stiller-beobachter.html"}.issubset({url for url, _ in home.links})
    js = (OUTPUT / "assets/site.js").read_text(encoding="utf-8")
    assert not any(token in js for token in ["fetch(", "localStorage", "document.cookie", "XMLHttpRequest"])
    print(f"PASS: {len(docs)} pages, {checked} local references, all artwork targets and alternative texts.")


if __name__ == "__main__":
    check()
