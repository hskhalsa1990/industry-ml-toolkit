#!/usr/bin/env python3
"""Run every kernel whose toolchain is installed and check it against the NumPy reference.

    python polyglot_run_all.py            # run + verify, write polyout_<lang>.csv and polyout_status.json
    python polyglot_run_all.py c java     # only these slugs

The kernel (identical in every language): 21 x 21 grid, x = (i-10)*0.3, y = (j-10)*0.3,
z = sin(sqrt(x^2 + y^2)); print one "x,y,z" row per point (%.1f,%.1f,%.4f).
"""
import json, shlex, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE
TOL = 2e-4          # rounding of the 4th decimal differs slightly between runtimes

def reference() -> np.ndarray:
    i, j = np.meshgrid(np.arange(21), np.arange(21), indexing="ij")
    x, y = (i - 10) * 0.3, (j - 10) * 0.3
    return np.column_stack([x.ravel(), y.ravel(), np.sin(np.hypot(x, y)).ravel()])

def parse(text: str):
    rows = []
    for line in text.strip().splitlines():
        if not line.strip(): continue            # blank separator lines (sed/gnuplot blocks)
        parts = line.replace(" ", ",").split(",")
        try: rows.append([float(p) for p in parts if p != ""])
        except ValueError: return None
    return np.array(rows) if rows and all(len(r) == 3 for r in rows) else None

def main(only):
    ref = reference()
    np.savetxt(OUT / "polyout_reference.csv", ref, fmt="%.1f,%.1f,%.4f", delimiter=",")
    Path("/tmp/ref_kernel.csv").write_text(Path(OUT / "polyout_reference.csv").read_text())
    status = {}
    for m in json.loads((HERE / "polyglot_manifest.json").read_text(encoding="utf-8")):
        slug = m["slug"]
        if only and slug not in only: continue
        if not m["run"]:
            status[slug] = "not-run (no toolchain configured here)"; continue
        first = shlex.split(m["run"].split("&&")[0])[0] if not m["run"].startswith("mkdir") else "tsc"
        if first in ("cd", "mkdir"): first = "pdflatex" if "pdflatex" in m["run"] else first
        if shutil.which(first) is None:
            status[slug] = f"skipped ({first} not installed)"; continue
        cmd = m["run"].format(f=m["file"])
        with tempfile.TemporaryDirectory() as tmp:          # kernels keep their original file name (Java needs Kernel.java)
            shutil.copy(HERE / m["flat"], Path(tmp) / m["file"])
            r = subprocess.run(cmd, shell=True, cwd=tmp, capture_output=True, text=True, timeout=120)
        got = parse(r.stdout)
        if slug == "sed":                                  # formatter: compare against reference with spaces
            ok = got is not None and got.shape == ref.shape and np.allclose(got, ref, atol=TOL)
        else:
            ok = got is not None and got.shape == ref.shape and np.allclose(got, ref, atol=TOL)
        if ok:
            np.savetxt(OUT / f"polyout_{slug}.csv", got, fmt="%.4f", delimiter=",")
            status[slug] = "verified"
        else:
            status[slug] = "FAILED: " + (r.stderr.strip().splitlines() or ["output differs from reference"])[-1][:120]
    (OUT / "polyout_status.json").write_text(json.dumps(status, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, v in status.items(): print(f"{k:14s} {v}")
    print(sum(v == "verified" for v in status.values()), "verified,", len(status), "total")

if __name__ == "__main__":
    main(set(sys.argv[1:]))
