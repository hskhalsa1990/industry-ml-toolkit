# Changelog

## v2
* **`polyglot/`** - the same 3D surface kernel (21x21 grid, z = sin(sqrt(x^2+y^2))) written in 109 languages, with `manifest.json`, `run_all.py` (runs installed toolchains and checks against NumPy) and a status table in `polyglot/README.md`. 13 were executed and verified; the rest are reference implementations that were not run in the build sandbox.
* **`make_3d_extra.py`** - 4 new sheets / 24 new 3D panels in `figures/3d_*.png` (polyglot, data, math, ML + engineering).
* **Notebook** - new sections 16 (polyglot kernel) and 17 (more 3D diagrams); summary renumbered to 18.

## v3
* **`make_charts_v3.py`** - 4 more sheets / 28 panels: 3D surfaces, 3D data views, 2D charts (donut, ridgeline, heatmap, bubble, parallel coordinates, lollipop, polar bar, stacked area, violin) and polyglot statistics (`figures/v3_*.png`).
* Notebook section 18 added; summary is now section 19.

## v4 (industrial-grade tooling)
* `industry_ml` package: shared parser, data-quality contract, reproducible model + model card, CLI (`python -m industry_ml ...`).
* 7 tests (`make test`), `pyproject.toml`, ruff/mypy/pre-commit config, Makefile, Dockerfile, GitHub Actions CI (Python matrix, polyglot, Docker), LICENSE (MIT), CITATION.cff, SECURITY.md, CONTRIBUTING.md, `PROJECT.md` with architecture and honest status table.
* Notebook section 19; summary is now section 20.

## v4.1 (flat layout)
* Whole project flattened: **no sub-folders**. `industry_ml/` -> `industry_ml.py` + `iml_parser.py`/`iml_quality.py`/`iml_model.py`; `polyglot/<lang>/kernel.*` -> `poly_<lang>_kernel.*`; `figures/*.png` -> `fig_*.png`; `assets/industry.png` -> `industry.png`; `tests/test_core.py` -> `test_core.py`; `schemas/projects.schema.json` -> `projects.schema.json`.
* The curated list that the tooling parses moved from `README.md` to `CATALOGUE.md`; `README.md` is now the project front page with all images embedded.
* CLI is now `python industry_ml.py <command>`; the polyglot runner is `python polyglot_run_all.py` (copies each kernel to a temp dir under its original file name, so Java still compiles).
* `ci.yml` sits at the repo root (GitHub needs `.github/workflows/` to run it - see note inside the file).
