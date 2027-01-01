"""HTTP integration tests on ephemeral localhost port."""
import html
import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen
from http.server import ThreadingHTTPServer
from app import ROOT, Handler

class HTTPTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        cls.url=f"http://127.0.0.1:{cls.server.server_port}/"
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=3)
    def test_get(self):
        with urlopen(self.url,timeout=5) as resp:
            self.assertEqual(resp.status,200)
            self.assertIn("<textarea",resp.read().decode())
    def test_example(self):
        raw=(ROOT/"example.json").read_text(encoding="utf-8")
        expected=(ROOT/"example_report.json").read_text(encoding="utf-8").strip()
        with urlopen(self.url,data=urlencode({"data":raw}).encode(),timeout=5) as resp:
            self.assertIn(html.escape(expected),resp.read().decode())
    def test_invalid_json(self):
        with self.assertRaises(HTTPError) as ctx:
            urlopen(self.url,data=b"data=%7B",timeout=5)
        self.assertEqual(ctx.exception.code,400)
        ctx.exception.close()
