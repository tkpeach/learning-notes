#!/usr/bin/env python3
"""Serve reading pages and explicitly linked materials, without directory listing.

Default: localhost only. Use --lan to allow devices on the same network.
The process does not publish the repository or change any system settings.
"""

import argparse
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGE_ROOTS = {"docs", "topics", "research", "learning-plans", "llm-daily"}


def reading_page(path):
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        return False
    if any(part.startswith(".") for part in relative.parts):
        return False
    return path.is_file() and path.suffix == ".html" and (
        relative.as_posix() == "index.html"
        or relative.parts[0] in PAGE_ROOTS
        or relative.parts[0].isdigit() and len(relative.parts[0]) == 4
    )


class References(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.parent = path.parent
        self.files = set()
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        for name, value in attributes:
            if name not in {"href", "src"} or not value:
                continue
            url = urlsplit(value)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (self.parent / unquote(url.path)).resolve()
            try:
                relative = target.relative_to(ROOT)
            except ValueError:
                continue
            if target.is_file() and not any(part.startswith(".") for part in relative.parts):
                self.files.add(target)


def linked_files():
    files = set()
    for path in ROOT.rglob("*.html"):
        if reading_page(path.resolve()):
            files.update(References(path).files)
    return files


class ReadingHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, attachments, **kwargs):
        self.attachments = attachments
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_head(self):
        requested = unquote(urlsplit(self.path).path).lstrip("/") or "index.html"
        target = (ROOT / requested).resolve()
        if not reading_page(target) and target not in self.attachments:
            self.send_error(404, "Reading file not found")
            return None
        return super().send_head()

    def list_directory(self, path):
        self.send_error(404, "Directory listing is disabled")
        return None

    def guess_type(self, path):
        if Path(path).suffix in {".md", ".cpp", ".rs", ".mlir", ".mir", ".txt"}:
            return "text/plain; charset=utf-8"
        mime = super().guess_type(path)
        return mime + "; charset=utf-8" if mime.startswith("text/") else mime


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lan", action="store_true", help="允许同局域网设备访问")
    parser.add_argument("--port", type=int, default=8765, help="端口，默认 8765")
    args = parser.parse_args()
    host = "0.0.0.0" if args.lan else "127.0.0.1"
    handler = partial(ReadingHandler, attachments=linked_files())
    try:
        server = ThreadingHTTPServer((host, args.port), handler)
    except OSError as error:
        parser.exit(1, f"无法启动阅读服务：{error}\n")
    print(f"本机阅读：http://127.0.0.1:{server.server_port}/", flush=True)
    if args.lan:
        print(f"同局域网设备：http://电脑的局域网IP:{server.server_port}/", flush=True)
    print("按 Ctrl+C 停止服务；新增附件后请重新启动服务。", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
