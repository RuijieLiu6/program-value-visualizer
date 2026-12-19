"""Serve Program Value Visualizer locally.

index.html and money-book.html are whole pages since the Toolkit family look and are served as they are.
A page without a doctype (the earlier form, written for claude.ai, which wraps a page in a
<!doctype html> skeleton when it publishes it) still gets that skeleton here, so it runs in standards mode.

Usage: python3 scripts/serve_local.py [port]   then open http://localhost:8020/
"""
import http.server, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8020
HEAD = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<style>:root{color-scheme:light}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>'
        '</head><body>')


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def do_GET(self):
        page = self.path.split("?")[0]
        pages = {"/": "index.html", "/index.html": "index.html", "/money-book.html": "money-book.html"}
        if page in pages:
            text = (ROOT / pages[page]).read_text(encoding="utf-8")
            whole = text.lstrip()[:9].lower() == "<!doctype"
            body = (text if whole else HEAD + text + "</body></html>").encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
