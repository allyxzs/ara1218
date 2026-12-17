import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from logistica_auto.core import (analyze, chart_svg, checklist, demo_tasks,
                                 priority_score, tier)
from logistica_auto.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestLogistica(unittest.TestCase):
    def test_demo_totals(self):
        s = analyze(demo_tasks())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["top_task"], "Shipping label printing")
        self.assertEqual(s["saveable_hours_per_week"], 31.34)
        self.assertEqual(s["saveable_hours_per_month"], 135.81)
        self.assertEqual(s["coverage_pct"], 76.4)
        self.assertEqual(s["date"], "2026-12-17")

    def test_per_task_math(self):
        s = analyze([{"name": "Labels", "minutesPerRun": 30, "runsPerWeek": 10,
                      "automatablePct": 80, "errorRatePct": 10}])
        r = s["ranking"][0]
        self.assertEqual(r["hours_per_week"], 5.0)
        self.assertEqual(r["saveable_hours_per_week"], 4.0)
        self.assertEqual(r["saveable_hours_per_month"], 17.33)
        self.assertEqual(r["errors_avoidable_per_week"], 0.8)
        self.assertEqual(r["rank"], 1)

    def test_score_and_tier(self):
        self.assertEqual(priority_score(10, 100, 100), 100.0)
        self.assertEqual(priority_score(0, 0, 0), 0.0)
        self.assertEqual(tier(60), "high")
        self.assertEqual(tier(35), "medium")
        self.assertEqual(tier(34.9), "low")

    def test_ranking_order(self):
        s = analyze(demo_tasks())
        scores = [r["score"] for r in s["ranking"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual([r["rank"] for r in s["ranking"]], [1, 2, 3, 4, 5, 6])

    def test_checklist_adapts(self):
        base = {"name": "X", "minutesPerRun": 5, "runsPerWeek": 5,
                "automatablePct": 90, "errorRatePct": 1}
        self.assertNotIn("validate_data", checklist(base))
        self.assertNotIn("keep_human_review", checklist(base))
        hard = dict(base, automatablePct=50, errorRatePct=9)
        self.assertIn("validate_data", checklist(hard))
        self.assertIn("keep_human_review", checklist(hard))
        s = analyze(demo_tasks())
        self.assertEqual(len(s["checklists"]), 3)
        self.assertEqual(s["checklists"][0]["name"], s["top_task"])

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):
            analyze([{"name": "X", "minutesPerRun": 0, "runsPerWeek": 1,
                      "automatablePct": 50, "errorRatePct": 1}])
        with self.assertRaises(ValueError):
            analyze([{"name": "X", "minutesPerRun": 5, "runsPerWeek": 1,
                      "automatablePct": 101, "errorRatePct": 1}])
        with self.assertRaises(ValueError):
            analyze([{"minutesPerRun": 5, "runsPerWeek": 1,
                      "automatablePct": 50, "errorRatePct": 1}])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_tasks()), chart_svg(demo_tasks()))
        self.assertIn("Shipping label printing", chart_svg(demo_tasks()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1218-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        blocks = {}
        for lang in ("en", "pt", "es"):
            m = re.search(r"\n" + lang + r":\{(.*?)\},?\n", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            blocks[lang] = set(re.findall(r"(?<![A-Za-z_])([A-Za-z_]+):\"", m.group(1)))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertGreaterEqual(len(blocks["en"]), 25)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "12180"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/tarefas.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh)["tasks"])
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["saveable_hours_per_week"], 31.34)


if __name__ == "__main__":
    unittest.main()
