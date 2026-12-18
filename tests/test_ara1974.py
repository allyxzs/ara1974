import json, os, sys, threading, unittest, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from honey_guide.core import plan, DEMO
from honey_guide.grafico import grafico_svg
from honey_guide.web import PAGE
from honey_guide.server import make_server


class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = plan(DEMO)
        self.assertEqual(r["tablespoons"], 23.8)   # 500 / 21
        self.assertEqual(r["kcal"], 1520)
        self.assertEqual(r["crystallization_risk_pct"], 62)  # 45 + 6*2.8
        self.assertEqual(r["risk_band"], "high")
        self.assertEqual(r["pairing_score"], 9)
        self.assertIn("infant", r["warnings"])
        self.assertIn("no_medicinal", r["warnings"])
        self.assertIn("crystallized_normal", r["warnings"])

    def test_acacia_stays_liquid(self):
        r = plan({"variety": "acacia", "jar_g": 250, "storage_temp_c": 22,
                  "months_stored": 2, "use": "tea"})
        self.assertLess(r["crystallization_risk_pct"], 30)
        self.assertEqual(r["risk_band"], "low")
        self.assertEqual(r["pairing_score"], 9)

    def test_heat_and_strong(self):
        r = plan({"variety": "buckwheat", "jar_g": 340, "storage_temp_c": 32,
                  "months_stored": 3, "use": "baking"})
        self.assertIn("heat_damage", r["warnings"])
        self.assertIn("strong_flavor", r["warnings"])
        self.assertEqual(r["liquefy_c"], 40)

    def test_validation(self):
        for bad in ({**DEMO, "variety": "manuka"}, {**DEMO, "jar_g": 0},
                    {**DEMO, "storage_temp_c": 60}, {**DEMO, "use": "medicine"}):
            with self.assertRaises(ValueError):
                plan(bad)


class PageTest(unittest.TestCase):
    def test_i18n_parity_and_selector(self):
        raw = PAGE.split("var I18N=", 1)[1].split(";\nvar FIELDS", 1)[0]
        i18n = json.loads(raw)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = set(i18n["en"])
        self.assertEqual(keys, set(i18n["pt"]))
        self.assertEqual(keys, set(i18n["es"]))
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class ServerTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1974", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r), plan(DEMO))
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/honey",
                data=json.dumps(DEMO).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r), plan(DEMO))
        finally:
            httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
