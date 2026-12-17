import json, os, sys, threading, unittest, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from atelie_museus.core import DEMO, chart_svg, plan, validate
from atelie_museus.web import I18N, PAGE
from atelie_museus.server import make_server

class CoreTest(unittest.TestCase):
    def test_demo_best_and_facilitators(self):
        r = plan(DEMO)
        self.assertEqual(r["facilitators"], 2)
        self.assertEqual(len(r["projects"]), 6)
        self.assertEqual(r["best"], r["projects"][0]["id"])
        scores = [p["score"] for p in r["projects"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
    def test_steps_sum_to_minutes(self):
        for p in plan(DEMO)["projects"]:
            self.assertEqual(sum(s["minutes"] for s in p["steps"]), 90, p["id"])
    def test_missing_materials_and_ready(self):
        r = plan({"audience": "children", "minutes": 60, "group_size": 10,
                  "materials": ["paper", "magnifier", "pencil"], "themes": ["history"]})
        det = [p for p in r["projects"] if p["id"] == "object-detectives"][0]
        self.assertTrue(det["ready"]); self.assertEqual(det["missing_materials"], [])
        shadow = [p for p in r["projects"] if p["id"] == "shadow-theatre"][0]
        self.assertIn("lamp", shadow["missing_materials"])
    def test_validation(self):
        for bad in [{}, {"minutes": 5}, {"minutes": 60, "audience": "aliens"},
                    {"minutes": 60, "group_size": 0}, {"minutes": 60, "materials": "paper"}]:
            with self.assertRaises(ValueError):
                validate(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("object-detectives", chart_svg())

class I18nTest(unittest.TestCase):
    def test_three_dictionaries_same_keys(self):
        keys = sorted(I18N["en"])
        self.assertEqual(sorted(I18N["pt"]), keys)
        self.assertEqual(sorted(I18N["es"]), keys)
        for lang in ("en", "pt", "es"):
            for k in keys:
                self.assertTrue(I18N[lang][k], f"{lang}.{k}")
    def test_page_selector_localstorage_en_default(self):
        for s in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "ara1314-lang", "localStorage", 'lang="en"']:
            self.assertIn(s, PAGE)
    def test_three_readmes_link_each_other(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            txt = open(os.path.join(root, f), encoding="utf-8").read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f"{f} -> {link}")

class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()
    def test_health_demo_page_and_plan(self):
        status, body = self.get("/api/health")
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1314", "porta": 13140})
        status, body = self.get("/api/demo")
        self.assertEqual(len(json.loads(body)["projects"]), 6)
        status, body = self.get("/")
        self.assertIn('data-lang="es"', body)
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/plan",
            data=json.dumps(DEMO).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(r.status, 200)
        bad = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/plan", data=b"{}")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad)
        self.assertEqual(ctx.exception.code, 400)

if __name__ == "__main__":
    unittest.main()
