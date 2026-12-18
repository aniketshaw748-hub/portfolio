"""Serve the site locally the way Vercel does: /cv serves cv.html, /rooms?room=x serves rooms.html.

    python tools/serve.py          -> http://127.0.0.1:8123/
"""
import http.server
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8123


class CleanUrls(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def translate_path(self, path):
        local = super().translate_path(path)
        if not os.path.exists(local) and os.path.exists(local + ".html"):
            return local + ".html"
        return local

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), CleanUrls).serve_forever()
