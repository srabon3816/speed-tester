"""Serve the Speed Tester page to this computer and other devices on the LAN."""

import os
import socket
import threading
import webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

from pathlib import Path


PAGE_PATH = Path(__file__).with_name("index.html")
ADMIN_PAGE_PATH = Path(__file__).with_name("admin.html")
CONFIG_PATH = Path(__file__).with_name("supabase-config.js")
DOWNLOAD_CHUNK = os.urandom(65_536)
PORTS = range(8000, 8011)


class SpeedTestHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *_args):
        pass

    def _add_response_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Speed-Test-Server", "local")

    def _send_page(self, include_body):
        page = PAGE_PATH.read_bytes()
        self.send_response(200)
        self._add_response_headers()
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        if include_body:
            self.wfile.write(page)

    def _send_config(self, include_body):
        config = CONFIG_PATH.read_bytes()
        self.send_response(200)
        self._add_response_headers()
        self.send_header("Content-Type", "application/javascript; charset=utf-8")
        self.send_header("Content-Length", str(len(config)))
        self.end_headers()
        if include_body:
            self.wfile.write(config)

    def _send_admin_page(self, include_body):
        page = ADMIN_PAGE_PATH.read_bytes()
        self.send_response(200)
        self._add_response_headers()
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        if include_body:
            self.wfile.write(page)

    def do_HEAD(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html", "/wifi-speed-test.html"):
            self._send_page(include_body=False)
        elif path == "/admin.html":
            self._send_admin_page(include_body=False)
        elif path == "/supabase-config.js":
            self._send_config(include_body=False)
        else:
            self.send_response(404)
            self._add_response_headers()
            self.send_header("Content-Length", "0")
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self._add_response_headers()
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        request = urlparse(self.path)
        try:
            if request.path in ("/", "/index.html", "/wifi-speed-test.html"):
                self._send_page(include_body=True)
            elif request.path == "/admin.html":
                self._send_admin_page(include_body=True)
            elif request.path == "/supabase-config.js":
                self._send_config(include_body=True)
            elif request.path == "/__down":
                byte_count = int(parse_qs(request.query).get("bytes", ["0"])[0])
                self.send_response(200)
                self._add_response_headers()
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Length", str(byte_count))
                self.end_headers()

                sent = 0
                while sent < byte_count:
                    chunk = DOWNLOAD_CHUNK[:min(len(DOWNLOAD_CHUNK), byte_count - sent)]
                    self.wfile.write(chunk)
                    sent += len(chunk)
            else:
                self.send_response(404)
                self._add_response_headers()
                self.send_header("Content-Length", "0")
                self.end_headers()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

    def do_POST(self):
        try:
            remaining = int(self.headers.get("Content-Length", 0))
            while remaining > 0:
                data = self.rfile.read(min(65_536, remaining))
                if not data:
                    break
                remaining -= len(data)

            self.send_response(200)
            self._add_response_headers()
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"ok")
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass


def lan_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as connection:
            connection.connect(("8.8.8.8", 80))
            return connection.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def main():
    server = None
    for port in PORTS:
        try:
            server = ThreadingHTTPServer(("0.0.0.0", port), SpeedTestHandler)
            break
        except OSError:
            continue

    if server is None:
        raise SystemExit("No free port between 8000 and 8010.")

    print("\nSpeed Tester is running. Keep this window open.")
    print(f"  On this PC:      http://localhost:{server.server_port}")
    print(
        f"  Network address: http://{lan_ip()}:{server.server_port}"
        "   (open this on your phone, same WiFi)"
    )
    print("Press Ctrl+C to stop.\n")
    threading.Timer(
        1,
        lambda: webbrowser.open(f"http://localhost:{server.server_port}"),
    ).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
