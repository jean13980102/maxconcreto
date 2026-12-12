#!/usr/bin/env python3
"""Servidor local que imita as URLs limpas da Vercel.
Uso: python tools/serve.py   -> http://localhost:8127"""
import functools, http.server, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = int(os.environ.get("PORT", 8127))


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = super().translate_path(path).rstrip("\\/")
        if not os.path.isfile(p) and os.path.isfile(p + ".html"):
            return p + ".html"
        return p


handler = functools.partial(Handler, directory=str(ROOT))
print(f"Site em http://localhost:{PORT}")
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler).serve_forever()

