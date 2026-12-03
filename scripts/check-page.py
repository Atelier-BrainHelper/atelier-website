"""Checks one page of the website before a commit.

- Every local file the page points to (src, href, url()) exists.
- Every icon used with <use href="#i-…"> has its <symbol> in the sprite.
- Scripts, stylesheets and fonts only come from the page's own files or
  from the allowed hosts below; links to other sites are fine.

Only the Python standard library is used, so the check runs anywhere.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

# Hosts the page may load resources from (not plain links).
ALLOWED_HOSTS = {"fonts.googleapis.com", "fonts.gstatic.com"}


class PageReader(HTMLParser):
    """Collects what the page loads, what it links to, and its icons."""

    def __init__(self) -> None:
        super().__init__()
        self.loaded: list[str] = []
        self.linked: list[str] = []
        self.symbols: set[str] = set()
        self.used_icons: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {name: value or "" for name, value in attrs}
        if tag in ("script", "img") and "src" in values:
            self.loaded.append(values["src"])
        if tag == "link" and "href" in values:
            if values.get("rel") in ("stylesheet", "icon", "preconnect"):
                if values.get("rel") != "preconnect":
                    self.loaded.append(values["href"])
            else:
                self.linked.append(values["href"])
        if tag == "a" and "href" in values:
            self.linked.append(values["href"])
        if tag == "symbol" and "id" in values:
            self.symbols.add(values["id"])
        if tag == "use" and values.get("href", "").startswith("#"):
            self.used_icons.append(values["href"][1:])

    handle_startendtag = handle_starttag


def main() -> int:
    page = Path(sys.argv[1])
    text = page.read_text(encoding="utf-8")
    reader = PageReader()
    reader.feed(text)
    # Files named in the CSS, such as the grain texture and the fonts.
    reader.loaded += re.findall(r"url\(([^)\"']+)\)", text)

    problems = []
    for address in reader.loaded:
        if address.startswith(("data:", "#")):
            continue
        host = re.match(r"https?://([^/]+)", address)
        if host:
            if host.group(1) not in ALLOWED_HOSTS:
                problems.append(f"loads from a host that isn't allowed: {address}")
        elif not (page.parent / address.split("#")[0]).exists():
            problems.append(f"missing file: {address}")
    for address in reader.linked:
        if address.startswith(("http", "#", "mailto:")):
            continue
        if not (page.parent / address.split("#")[0]).exists():
            problems.append(f"broken link: {address}")
    for icon in sorted(set(reader.used_icons) - reader.symbols):
        problems.append(f"icon not in the sprite: #{icon}")

    for problem in problems:
        print(f"{page}: {problem}")
    if not problems:
        print(f"{page}: {len(reader.loaded)} resources, {len(set(reader.used_icons))} icons, all fine")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
