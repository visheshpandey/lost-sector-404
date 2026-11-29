"""Local server that mimics GitHub Pages for a project site at /lost-sector-404/:
serves real files (dir -> index.html), and answers every missing path, at any depth,
with 404.html and a real HTTP 404 status."""
import http.server, os, sys
BASE = "/lost-sector-404"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self): self.send(True)
    def do_HEAD(self): self.send(False)
    def send(self, body):
        path = self.path.split("?")[0].split("#")[0]
        if path == BASE:
            self.send_response(301); self.send_header("Location", BASE + "/"); self.end_headers(); return
        f = None
        if path.startswith(BASE + "/"):
            rel = path[len(BASE) + 1:]
            cand = os.path.realpath(os.path.join(ROOT, rel))
            if os.path.isdir(cand) and (rel == "" or rel.endswith("/")):
                cand = os.path.join(cand, "index.html")
            ok = cand.startswith(ROOT + os.sep) and os.path.isfile(cand)
            if ok and not rel.startswith(("tools", ".")):
                f = cand
        status = 200 if f else 404
        data = open(f or os.path.join(ROOT, "404.html"), "rb").read()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        if body: self.wfile.write(data)
    def log_message(self, *a): pass

http.server.HTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8404), H).serve_forever()
