"""toyhttp — a minimal HTTP/1.1 application server built on http.server.

Not a from-scratch socket implementation: it wraps
``http.server.ThreadingHTTPServer`` with a tiny route table so the focus is
on request/response semantics, headers, and JSON bodies rather than socket
plumbing. For raw-socket HTTP see the mini_network_stack lab.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class MiniApp:
    """Route table mapping (METHOD, path) -> handler(headers, body_bytes).

    Handlers return ``(status:int, headers:dict, body:bytes|str)``.
    """

    def __init__(self):
        self.routes = {}

    def route(self, method, path):
        def decorator(fn):
            self.routes[(method.upper(), path)] = fn
            return fn
        return decorator

    def get(self, path):
        return self.route("GET", path)

    def post(self, path):
        return self.route("POST", path)

    def dispatch(self, method, path, headers, body):
        # Strip query string for routing; handlers can read self.path raw.
        bare = path.split("?", 1)[0]
        fn = self.routes.get((method.upper(), bare))
        if fn is None:
            return 404, {"Content-Type": "text/plain"}, b"404 not found"
        try:
            return fn(headers, body)
        except Exception as exc:  # keep the server alive on handler bugs
            return 500, {"Content-Type": "text/plain"}, f"500 {exc}".encode()


def _json_response(obj, status=200):
    body = json.dumps(obj).encode()
    return status, {"Content-Type": "application/json"}, body


def make_handler(app):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        server_version = "ToyHTTP/0.1"

        def _dispatch(self):
            length = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(length) if length else b""
            status, headers, resp = app.dispatch(
                self.command, self.path, dict(self.headers), body
            )
            if isinstance(resp, str):
                resp = resp.encode()
            self.send_response(status)
            for key, value in headers.items():
                self.send_header(key, value)
            self.send_header("Content-Length", str(len(resp)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(resp)

        do_GET = do_POST = do_PUT = do_DELETE = do_PATCH = do_HEAD = _dispatch

        def log_message(self, *args):  # quiet by default
            pass

    return Handler


def serve(app, host="127.0.0.1", port=0):
    """Start app on a daemon thread; returns the ThreadingHTTPServer."""
    server = ThreadingHTTPServer((host, port), make_handler(app))
    import threading

    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def url(server):
    host, port = server.server_address[:2]
    return f"http://{host}:{port}"
