"""Run with:  python -m unittest discover -s . -p "test_*.py" -v   (also collected by pytest)"""
import json, subprocess, sys, tempfile, unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import iml_model as model, iml_parser as parser, iml_quality as quality  # noqa: E402,E401

SAMPLE = """intro text
## Accommodation & Food
**Food**
- [A](https://github.com/a/a) - Predict calories.
- [A dup](https://github.com/a/a) - same url again
- [Bad](not-a-link) - no http
## Utilities
#### Electricity
* [B](http://www.Example.com/x) - Forecast demand
- [NoDesc](https://example.org/y)
"""


class ParserTests(unittest.TestCase):
    def test_parse_and_clean(self):
        raw = parser.parse_readme(SAMPLE)
        self.assertEqual(len(raw), 5)
        df = parser.clean(raw)
        self.assertEqual(len(df), 3)                                   # dup + non-http removed
        self.assertEqual(set(df["industry"]), {"Accommodation & Food", "Utilities"})
        self.assertEqual(df.loc[df.title == "B", "domain"].item(), "example.com")
        self.assertEqual(int(df["has_desc"].sum()), 2)
        self.assertEqual(df.loc[df.title == "B", "subsection"].item(), "Electricity")

    def test_ignores_text_before_first_section(self):
        self.assertEqual(len(parser.parse_readme("- [X](https://x.io) - before\n")), 0)


class DataContractTests(unittest.TestCase):
    def test_real_readme_passes_contract(self):
        rep = quality.report(ROOT / "CATALOGUE.md")
        self.assertTrue(rep["passed"], rep["checks"])
        self.assertGreaterEqual(rep["rows_clean"], 400)


class ModelTests(unittest.TestCase):
    def test_train_beats_baseline_and_is_reproducible(self):
        with tempfile.TemporaryDirectory() as d:
            c1 = model.train(ROOT / "CATALOGUE.md", d)
            c2 = model.train(ROOT / "CATALOGUE.md", d)
            self.assertGreater(c1["metrics"]["holdout_accuracy"], 3 * c1["metrics"]["majority_baseline"])
            self.assertEqual(c1["metrics"], c2["metrics"])             # same seed -> same numbers
            out = model.predict("electricity demand forecasting with LSTM", d)
            self.assertEqual(out["top"][0]["industry"], "Utilities")
            self.assertAlmostEqual(sum(t["probability"] for t in out["top"]) <= 1.0 + 1e-9, True)


class CliTests(unittest.TestCase):
    def test_quality_exit_code(self):
        r = subprocess.run([sys.executable, "industry_ml.py", "quality"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(json.loads(r.stdout)["passed"])


class PolyglotTests(unittest.TestCase):
    def test_manifest_is_complete(self):
        man = json.loads((ROOT / "polyglot_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(len(man), 109)
        self.assertEqual(len({m["slug"] for m in man}), 109)
        for m in man:
            self.assertTrue((ROOT / m["flat"]).is_file(), m["slug"])

    def test_python_kernel_matches_numpy(self):
        r = subprocess.run([sys.executable, "poly_python_kernel.py"], cwd=ROOT, capture_output=True, text=True)
        rows = np.array([[float(v) for v in l.split(",")] for l in r.stdout.strip().splitlines()])
        i, j = np.meshgrid(np.arange(21), np.arange(21), indexing="ij")
        ref = np.sin(np.hypot((i - 10) * 0.3, (j - 10) * 0.3)).ravel()
        self.assertEqual(rows.shape, (441, 3))
        self.assertTrue(np.allclose(rows[:, 2], ref, atol=2e-4))


if __name__ == "__main__":
    unittest.main()
