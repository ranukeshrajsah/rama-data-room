import http.client
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import toyhttp


class TestToyHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = toyhttp.MiniApp()

        @cls.app.get("/hello")
        def hello(headers, body):
            return 200, {"Content-Type": "text/plain"}, "hi there"

        @cls.app.get("/json")
        def js(headers, body):
            return toyhttp._json_response({"ok": True, "q": headers.get("X-Q")})

        @cls.app.post("/echo")
        def echo(headers, body):
            return toyhttp._json_response({"echo": body.decode(), "n": len(body)})

        cls.server = toyhttp.serve(cls.app, port=0)
        cls.base = toyhttp.url(cls.server)
        cls.port = cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def request(self, method, path, body=None, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        conn.request(method, path, body=body, headers=headers or {})
        resp = conn.getresponse()
        data = resp.read()
        conn.close()
        return resp.status, dict(resp.getheaders()), data

    def test_get_text(self):
        status, _, data = self.request("GET", "/hello")
        self.assertEqual(status, 200)
        self.assertEqual(data, b"hi there")

    def test_get_json_with_header(self):
        status, hdrs, data = self.request("GET", "/json", headers={"X-Q": "42"})
        self.assertEqual(status, 200)
        self.assertIn("application/json", hdrs.get("Content-Type", ""))
        self.assertEqual(json.loads(data), {"ok": True, "q": "42"})

    def test_post_echo(self):
        status, _, data = self.request("POST", "/echo", body=b"ping")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(data), {"echo": "ping", "n": 4})

    def test_404(self):
        status, _, _ = self.request("GET", "/nope")
        self.assertEqual(status, 404)

    def test_query_string_routes_to_bare_path(self):
        status, _, data = self.request("GET", "/json?x=1")
        self.assertEqual(status, 200)

    def test_handler_exception_is_500(self):
        @self.app.get("/boom")
        def boom(headers, body):
            raise RuntimeError("kaboom")

        status, _, data = self.request("GET", "/boom")
        self.assertEqual(status, 500)
        self.assertIn(b"kaboom", data)


if __name__ == "__main__":
    unittest.main()
