"""Check that the site's required files, JSON and local links are intact."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = [
    "index.html", "404.html", "styles.css", "CNAME", ".nojekyll",
    ".well-known/did.json", ".well-known/did-configuration.json",
]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], {"", "top"}

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value is not None:
                self.links.append((self.getpos()[0], value))
            elif name == "id":
                self.ids.add(value)


errors = [f"{f}: required file is missing" for f in REQUIRED if not (ROOT / f).is_file()]

for path in sorted((ROOT / ".well-known").glob("*.json")):
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {e}")

for path in sorted(ROOT.glob("*.html")):
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    for line, link in page.links:
        url = urlsplit(link)
        where = f"{path.name}:{line}"
        if url.scheme == "http":
            errors.append(f"{where}: insecure link {link}")
        elif url.scheme or url.netloc:
            continue
        elif not url.path:
            if unquote(url.fragment) not in page.ids:
                errors.append(f"{where}: no element with id for {link}")
        else:
            target = ROOT / unquote(url.path).lstrip("/")
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.append(f"{where}: missing file {link}")

print("\n".join(errors) or "Site checks passed")
sys.exit(bool(errors))
