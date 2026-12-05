"""NetPulse local server. Run:  python server.py   then open the address it prints."""
import os, socket, threading, webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "wifi-speed-test.html")
CHUNK = os.urandom(65536)

class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Cache-Control", "no-store")
    def do_HEAD(self):
        u = urlparse(self.path)
        if u.path in ("/", "/index.html", "/wifi-speed-test.html"):
            data = open(PAGE, "rb").read()
            self.send_response(200)
            self._cors()
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
        else:
            self.send_response(404)
            self._cors()
            self.send_header("Content-Length", "0")
            self.end_headers()
    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.send_header("Content-Length", "0"); self.end_headers()
    def do_GET(self):
        u = urlparse(self.path)
        try:
            if u.path in ("/", "/index.html", "/wifi-speed-test.html"):
                data = open(PAGE, "rb").read()
                self.send_response(200); self._cors()
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data))); self.end_headers()
                self.wfile.write(data)
            elif u.path == "/__down":
                n = int(parse_qs(u.query).get("bytes", ["0"])[0])
                self.send_response(200); self._cors()
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Length", str(n)); self.end_headers()
                sent = 0
                while sent < n:
                    part = CHUNK[: min(len(CHUNK), n - sent)]
                    self.wfile.write(part); sent += len(part)
            else:
                self.send_response(404); self._cors(); self.send_header("Content-Length", "0"); self.end_headers()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass
    def do_POST(self):
        try:
            left = int(self.headers.get("Content-Length", 0))
            while left > 0:
                got = self.rfile.read(min(65536, left))
                if not got: break
                left -= len(got)
            self.send_response(200); self._cors(); self.send_header("Content-Length", "2"); self.end_headers()
            self.wfile.write(b"ok")
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

def lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]; s.close(); return ip
    except OSError:
        return "127.0.0.1"

def main():
    for port in range(8000, 8011):
        try:
            srv = ThreadingHTTPServer(("0.0.0.0", port), Handler); break
        except OSError:
            continue
    else:
        raise SystemExit("No free port between 8000 and 8010.")
    print("\nNetPulse is running. Keep this window open.")
    print(f"  On this PC:      http://localhost:{port}")
    print(f"  Network address: http://{lan_ip()}:{port}   (open this on your phone, same WiFi)")
    print("Press Ctrl+C to stop.\n")
    threading.Timer(1, lambda: webbrowser.open(f"http://localhost:{port}")).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: pass

if __name__ == "__main__":
    main()
