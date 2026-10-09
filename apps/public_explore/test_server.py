import importlib.util
import threading
import unittest
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('public_server', ROOT / 'server.py')
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)

class IsolationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.http = ThreadingHTTPServer(('127.0.0.1', 0), partial(server.PublicHandler, directory=str(server.STATIC)))
        cls.thread = threading.Thread(target=cls.http.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f'http://127.0.0.1:{cls.http.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.http.shutdown()
        cls.http.server_close()
        cls.thread.join()

    def test_assets_and_security_headers(self):
        for path in ['/', '/app.js', '/model.js', '/style.css', '/vendor/leaflet/leaflet.js']:
            with self.subTest(path=path), urlopen(self.url + path) as response:
                self.assertEqual(response.status, 200)
                self.assertEqual(response.headers['X-Content-Type-Options'], 'nosniff')
                self.assertIn("frame-ancestors 'none'", response.headers['Content-Security-Policy'])
                self.assertTrue(response.read())

    def test_private_files_and_apis_are_unreachable(self):
        for path in ['/../server.py', '/%2e%2e/server.py', '/.git/config', '/data/private/', '/api/caves', '/server.py', '/vendor/']:
            with self.subTest(path=path), self.assertRaises(HTTPError) as error:
                urlopen(self.url + path)
            self.assertEqual(error.exception.code, 404)

if __name__ == '__main__':
    unittest.main()
