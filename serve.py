"""Local preview server for the Quwwat Group website.

    python serve.py            -> http://localhost:5180
    python serve.py --port 8000

A plain static server that tells the browser not to cache, so edits show on a normal reload.
The site itself is static HTML, CSS and JS and needs no server in production (GitHub Pages or any host works).

Developer tool: tools/render-art.html draws the Good Hope illustration (SVG) into WebP pictures and posts
them to  POST /api/save-art?name=<file>,  which writes them into assets/img/good-hope/.
Only the file names in ART_NAMES are accepted, and the server only listens on this computer.
"""
import argparse
import functools
import http.server
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
ART_DIR = ROOT / "assets" / "img" / "good-hope"
ART_NAMES = {"good-hope-dusk.webp", "good-hope-dusk-sm.webp", "good-hope-tall.webp", "thumb-good-hope.webp"}


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".webp": "image/webp", ".svg": "image/svg+xml", ".js": "text/javascript"}

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_POST(self):
        url = urlparse(self.path)
        name = parse_qs(url.query).get("name", [""])[0]
        if url.path != "/api/save-art" or name not in ART_NAMES:
            self.send_error(400, "unknown file name")
            return
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length) if 0 < length <= 8_000_000 else b""
        if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
            self.send_error(400, "expected a WebP image")
            return
        (ART_DIR / name).write_bytes(data)
        print(f"saved {name} ({len(data) // 1024} KB)")
        self.send_response(204)
        self.end_headers()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=5180)
    args = parser.parse_args()
    handler = functools.partial(Handler, directory=str(ROOT))
    with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"Quwwat Group site: http://localhost:{args.port}/")
        server.serve_forever()


if __name__ == "__main__":
    main()
