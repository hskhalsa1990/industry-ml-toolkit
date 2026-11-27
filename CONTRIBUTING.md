# Contributing
1. `make dev` (installs tooling and the pre-commit hooks).
2. Adding a project to the list: edit `CATALOGUE.md` only; `make quality` must still pass (unique http(s) URLs, <=10 % missing descriptions).
3. Code changes: `make lint typecheck test`. New behaviour needs a test in `tests/`.
4. New language kernel: add `poly_<slug>_kernel.<ext>` + a `polyglot_manifest.json` entry (with its `flat` file name); mark it verified only if `python polyglot_run_all.py <slug>` prints `verified`.
