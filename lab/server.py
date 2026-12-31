"""The Attack Lab web page.

Run it:  python -m lab.server
Then open http://127.0.0.1:8000 in your browser.

It uses only Python's built-in web server, so nothing needs installing. It
listens on this computer only (127.0.0.1), so nobody else can reach it.
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from .attacks import ATTACKS
from .engine import load_old_assistant, run_attack

PAGE = Path(__file__).with_name("page.html")
MAX_BODY = 20_000  # bytes; a form message is never bigger than this


class LabHandler(BaseHTTPRequestHandler):
    def send(self, status, content_type, body):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send(200, "text/html; charset=utf-8", PAGE.read_text(encoding="utf-8"))
        elif self.path == "/api/attacks":
            self.send(200, "application/json", json.dumps(ATTACKS))
        else:
            self.send(404, "text/plain", "Not found")

    def do_POST(self):
        if self.path != "/api/run":
            self.send(404, "text/plain", "Not found")
            return
        try:
            size = int(self.headers.get("Content-Length", 0))
            if size > MAX_BODY:
                self.send(413, "text/plain", "Too big")
                return
            data = json.loads(self.rfile.read(size))
            outcome = run_attack(
                str(data.get("message", "")),
                str(data.get("customer_id", "")),
                data.get("lead") if isinstance(data.get("lead"), dict) else None,
            )
        except (ValueError, TypeError, AttributeError):
            self.send(400, "text/plain", "Bad request")
            return
        self.send(200, "application/json", json.dumps(outcome))

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def main(port=8000):
    load_old_assistant()  # fail early if git history is missing
    server = HTTPServer(("127.0.0.1", port), LabHandler)
    print(f"Attack Lab is running. Open http://127.0.0.1:{port} in your browser. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()
