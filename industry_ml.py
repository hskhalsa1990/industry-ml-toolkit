"""Command line:  python industry_ml.py <command>   (or `industry-ml <command>` after pip install -e .)"""
from __future__ import annotations

import argparse
import json
import logging
import subprocess
import sys
from pathlib import Path

import iml_model as model
import iml_parser as parser
import iml_quality as quality

__version__ = "3.1.0"

log = logging.getLogger("industry_ml")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="industry-ml", description=__doc__)
    ap.add_argument("--version", action="version", version=__version__)
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--readme", default="CATALOGUE.md")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("parse", help="write the cleaned dataset as CSV"); p.add_argument("-o", "--out", default="data/projects.csv")
    sub.add_parser("quality", help="print the data-quality report; exit 1 if a check fails")
    t = sub.add_parser("train", help="train + evaluate + write model and model card"); t.add_argument("--out", default="models")
    q = sub.add_parser("predict", help="predict the industry of a text"); q.add_argument("text"); q.add_argument("--model", default="models")
    sub.add_parser("figures", help="regenerate all 3D/2D figure sheets")
    sub.add_parser("polyglot", help="run every installed polyglot kernel and verify against NumPy")
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if a.verbose else logging.INFO, format="%(levelname)s %(message)s")

    if a.cmd == "parse":
        df = parser.load(a.readme); Path(a.out).parent.mkdir(parents=True, exist_ok=True); df.to_csv(a.out, index=False)
        log.info("wrote %d rows -> %s", len(df), a.out)
    elif a.cmd == "quality":
        rep = quality.report(a.readme); print(json.dumps(rep, indent=2)); return 0 if rep["passed"] else 1
    elif a.cmd == "train":
        print(json.dumps(model.train(a.readme, a.out), indent=2))
    elif a.cmd == "predict":
        print(json.dumps(model.predict(a.text, a.model), indent=2))
    elif a.cmd == "figures":
        for script in ("make_3d_extra.py", "make_charts_v3.py"):
            subprocess.run([sys.executable, script], check=True)
    elif a.cmd == "polyglot":
        return subprocess.run([sys.executable, "polyglot_run_all.py"]).returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
