# Industry ML - toolkit, notebook and polyglot kernel

Maintainer / credits: **Harpreet Singh** (MIT licence, see `LICENSE`).
`CATALOGUE.md` is the curated project list the tooling reads (a public list originating from the FirmAI "industry-machine-learning" catalogue; its entries remain credited to their authors).

## Architecture
```mermaid
flowchart LR
  R[CATALOGUE.md] --> P[iml_parser]
  P --> Q[iml_quality<br/>data contract]
  P --> M[iml_model<br/>train + model card]
  P --> F[make_3d_extra / make_charts_v3<br/>figures]
  K[poly_*  109 kernels] --> V[polyglot_run_all.py<br/>verify vs NumPy]
  V --> F
  M --> C[models/ + model_card.json]
  CLI[industry_ml.py CLI] --> P & Q & M & F & V
```

## Quick start
```bash
make dev            # tools + pre-commit
make all            # quality -> tests -> train -> figures
python industry_ml.py predict "predict electricity demand with LSTM"
docker build -t industry-ml . && docker run --rm industry-ml
```

## Engineering controls
| Area | What is in place | Verified in the build sandbox? |
|---|---|---|
| Single parser | `iml_parser.py` used by CLI, tests, figure scripts | yes |
| Data contract | `industry-ml quality` (row count, unique http(s) URLs, <=10 % missing descriptions), SHA-256 of the input; JSON schema in `projects.schema.json` | checks yes; schema file not machine-validated (no `jsonschema`) |
| Reproducible ML | fixed seed, stratified split, 5-fold CV, baseline comparison, `models/model_card.json` with versions + data hash | yes |
| Human-in-the-loop | predictions below 0.40 confidence flagged `needs_human_review` | yes |
| Tests | 7 unit/integration tests (parser, contract, training determinism, CLI, polyglot manifest + Python kernel) | yes - all pass |
| Packaging | `pyproject.toml`, console script `industry-ml` | editable install checked in a venv |
| Lint / types | ruff + mypy config, pre-commit | configured, **not run** (tools not installed here) |
| CI | GitHub Actions: Python 3.10-3.12 matrix, polyglot toolchain job, Docker job, weekly schedule, read-only permissions | YAML parses; **workflows not executed** |
| Container | non-root `Dockerfile`, `.dockerignore` | **not built** (no Docker here) |
| Security | `SECURITY.md` (pickle warning), no network calls | - |

## Model quality (honest numbers)
20 classes, 464 projects, majority baseline 9.9 %. Hold-out accuracy about 0.60, 5-fold CV about 0.63 +/- 0.04, macro-F1 about 0.51; only about a third of predictions clear the 0.40 confidence bar. Several classes have 2-5 members, so per-class results are noisy - use the model to *suggest* an industry, not to decide.
