"""Local HTTP server: 127.0.0.1:13140 only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import DEMO, plan
from .web import PAGE

PORT = 13140

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path.startswith("/api/health"):
            self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1314", "porta": PORT}))
        elif self.path.startswith("/api/demo"):
            self._send(200, "application/json", json.dumps(plan(DEMO)))
        elif self.path == "/" or self.path.startswith("/index"):
            self._send(200, "text/html; charset=utf-8", PAGE)
        else:
            self._send(404, "application/json", json.dumps({"error": "not found"}))
    def do_POST(self):
        if not self.path.startswith("/api/plan"):
            return self._send(404, "application/json", json.dumps({"error": "not found"}))
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            brief = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, "application/json", json.dumps(plan(brief)))
        except Exception as exc:
            self._send(400, "application/json", json.dumps({"error": str(exc)}))

def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

def serve():
    print(f"ARA 1314 Museum Atelier at http://127.0.0.1:{PORT}")
    make_server().serve_forever()
