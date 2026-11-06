#!/usr/bin/env python3
"""Check editable HTML structure, local resources, and HTML fragment links.

Run from any directory: python3 scripts/check_html.py [file-or-directory ...]
This does not validate external websites or replace browser reading checks.
"""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids = set()
        self.stack = []
        self.references = []
        self.errors = []
        self.has_main = False
        self.feed(path.read_text(encoding="utf-8"))
        self.close()
        if self.stack:
            self.errors.append(f"unclosed tags: {self.stack}")
        if not self.has_main:
            self.errors.append("missing main element")

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag not in VOID:
            self.stack.append(tag)
        if tag == "main":
            self.has_main = True
        identifier = attributes.get("id")
        if identifier is not None:
            if identifier in self.ids:
                self.errors.append(f"duplicate ID: {identifier}")
            self.ids.add(identifier)
        for attribute in ("href", "src"):
            if attributes.get(attribute):
                self.references.append(attributes[attribute])

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unexpected closing tag: {tag}")
        else:
            self.stack.pop()

    def handle_startendtag(self, tag, attributes):
        self.handle_starttag(tag, attributes)
        if tag not in VOID:
            self.handle_endtag(tag)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()
    files = set()
    for path in args.paths or [ROOT]:
        files.update(path.rglob("*.html") if path.is_dir() else [path])
    if not files:
        parser.error("no HTML files found")
    pages = {path.resolve(): Page(path.resolve()) for path in sorted(files)}
    errors = []
    for path, page in list(pages.items()):
        errors.extend(f"{path}: {message}" for message in page.errors)
        for reference in page.references:
            url = urlsplit(reference)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.exists():
                errors.append(f"{path}: missing local target: {reference}")
                continue
            if url.fragment and target.suffix == ".html":
                if target not in pages:
                    pages[target] = Page(target)
                    errors.extend(f"{target}: {message}" for message in pages[target].errors)
                if unquote(url.fragment) not in pages[target].ids:
                    errors.append(f"{path}: missing HTML anchor: {reference}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"PASS: {len(files)} HTML files; nesting, unique IDs, local resources and anchors")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
