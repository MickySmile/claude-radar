import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

os.environ["NO_PROXY"] = os.environ["no_proxy"] = "127.0.0.1,localhost"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import collecter  # noqa: E402
import comparer  # noqa: E402

PAGES = {
    "/ok": "<html><head><style>.x{}</style><script>var piege=1</script></head><body><h1>Changelog</h1><p>Ligne A</p><p>Ligne B</p></body></html>",
    "/ok?page=2": "<p>Ligne C</p>",
    "/court": "<p>x</p>",
}


class Serveur(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/ailleurs":
            self.send_response(301)
            self.send_header("Location", f"http://localhost:{self.server.server_port}/ok")
            self.end_headers()
        elif self.path == "/ici":
            self.send_response(302)
            self.send_header("Location", "/ok")
            self.end_headers()
        elif self.path in PAGES:
            corps = PAGES[self.path].encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(corps)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *a):
        pass


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Serveur)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.srv.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.snap = self.tmp / "snapshots"

    def collecter(self, sources, semaine="2026-S50"):
        f = self.tmp / "sources.yaml"
        f.write_text(json.dumps({"sources": sources}))
        collecter.main(["--semaine", semaine, "--sources", str(f), "--racine", str(self.snap), "--pause", "0"])
        return json.loads((self.snap / semaine / "_collecte.json").read_text())["sources"]


class TestCollecter(Base):
    def test_collectee_sans_scripts_ni_styles(self):
        r = self.collecter([{"id": "a", "url": self.base + "/ok"}])
        self.assertEqual(r["a"]["statut"], "collectee")
        texte = (self.snap / "2026-S50" / "a.md").read_text()
        self.assertIn("methode: script", texte)
        self.assertIn("sha256:", texte)
        self.assertIn("Ligne A", texte)
        self.assertNotIn("piege", texte)
        self.assertNotIn(".x{}", texte)

    def test_pages_suivantes_declarees(self):
        self.collecter([{"id": "a", "url": self.base + "/ok", "pages": 2}])
        self.assertIn("Ligne C", (self.snap / "2026-S50" / "a.md").read_text())

    def test_injoignable_sans_instantane(self):
        r = self.collecter([{"id": "a", "url": self.base + "/absente"}])
        self.assertEqual(r["a"]["statut"], "injoignable")
        self.assertFalse((self.snap / "2026-S50" / "a.md").exists())

    def test_deplacee_vers_autre_domaine_non_suivie(self):
        r = self.collecter([{"id": "a", "url": self.base + "/ailleurs"}])
        self.assertEqual(r["a"]["statut"], "deplacee")
        self.assertIn("localhost", r["a"]["nouvelle_adresse"])
        self.assertFalse((self.snap / "2026-S50" / "a.md").exists())

    def test_redirection_meme_domaine_suivie(self):
        r = self.collecter([{"id": "a", "url": self.base + "/ici"}])
        self.assertEqual(r["a"]["statut"], "collectee")

    def test_tronquee_sans_instantane(self):
        self.collecter([{"id": "a", "url": self.base + "/ok"}], "2026-S49")
        r = self.collecter([{"id": "a", "url": self.base + "/court"}])
        self.assertEqual(r["a"]["statut"], "tronquee")
        self.assertFalse((self.snap / "2026-S50" / "a.md").exists())

    def test_jamais_reecrire(self):
        self.collecter([{"id": "a", "url": self.base + "/ok"}])
        chemin = self.snap / "2026-S50" / "a.md"
        avant = chemin.read_text()
        r = self.collecter([{"id": "a", "url": self.base + "/court"}])
        self.assertEqual(chemin.read_text(), avant)
        self.assertEqual(r["a"]["statut"], "collectee")

    def test_seules_les_adresses_declarees(self):
        lues = []
        vrai = collecter.lire
        collecter.lire = lambda url, pause: (lues.append(url), vrai(url, pause))[1]
        try:
            self.collecter([{"id": "a", "url": self.base + "/ok"}])
        finally:
            collecter.lire = vrai
        self.assertEqual(lues, [self.base + "/ok"])


class TestComparer(Base):
    def comparer(self, semaine="2026-S50"):
        return comparer.comparer(semaine, self.snap, self.tmp / "diffs")

    def test_premiere_collecte(self):
        self.collecter([{"id": "a", "url": self.base + "/ok"}])
        r = self.comparer()
        self.assertTrue(r["a"]["premiere_collecte"])
        self.assertFalse((self.tmp / "diffs" / "2026-S50" / "a.diff").exists())

    def test_differences_comptees(self):
        self.collecter([{"id": "a", "url": self.base + "/ok"}], "2026-S49")
        self.collecter([{"id": "a", "url": self.base + "/ok", "pages": 2}])
        r = self.comparer()
        self.assertEqual((r["a"]["ajoutees"], r["a"]["retirees"]), (1, 0))
        self.assertIn("+Ligne C", (self.tmp / "diffs" / "2026-S50" / "a.diff").read_text())
        self.assertTrue((self.tmp / "diffs" / "2026-S50" / "_diffs.json").exists())

    def test_injoignable_ne_produit_rien(self):
        self.collecter([{"id": "a", "url": self.base + "/ok"}], "2026-S49")
        self.collecter([{"id": "a", "url": self.base + "/absente"}])
        r = self.comparer()
        self.assertEqual(r["a"], {"compare": False, "raison": "injoignable"})
        self.assertFalse((self.tmp / "diffs" / "2026-S50" / "a.diff").exists())


if __name__ == "__main__":
    unittest.main()
