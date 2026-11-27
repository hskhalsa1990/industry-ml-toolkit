# Industry ML - toolkit, notebook and 109-language polyglot kernel

A flat (no sub-folders) Python project that **parses, validates, models and visualises** a curated list of industry machine-learning projects (`CATALOGUE.md`), plus one small 3D computation written in **109 programming languages**.

Maintainer: **Harpreet Singh** - MIT licence (see `LICENSE`).
`CATALOGUE.md` is a public list that originates from the FirmAI "industry-machine-learning" catalogue; its entries remain credited to their original authors.

![industry overview](industry.png)

## What is inside

| Part | Files |
|---|---|
| Notebook (70 cells: EDA, NLP, ML, computer vision, 3D/2D charts, polyglot) | `industry-ml.ipynb` |
| Tooling (parser, data contract, reproducible model + model card, CLI) | `industry_ml.py`, `iml_parser.py`, `iml_quality.py`, `iml_model.py` |
| Figure generators | `make_3d_extra.py`, `make_charts_v3.py` |
| Polyglot kernel (109 languages) | `poly_<language>_<file>` + `polyglot_manifest.json`, `polyglot_run_all.py`, `POLYGLOT.md`, outputs `polyout_*.csv` |
| Tests | `test_core.py` (7 tests) |
| Packaging / tooling | `pyproject.toml`, `Makefile`, `Dockerfile`, `requirements*.txt`, `.pre-commit-config.yaml`, `ci.yml` |
| Docs | `PROJECT.md`, `POLYGLOT.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CITATION.cff` |
| Images | `fig_*.png` (26 figures) + `industry.png` |

## Quick start

```bash
pip install -r requirements.txt
python industry_ml.py quality                  # data contract on CATALOGUE.md
python -m unittest discover -s . -p "test_*.py" -v
python industry_ml.py train                    # model + models/model_card.json
python industry_ml.py predict "predict electricity demand with LSTM"
python industry_ml.py figures                  # redraw the 3D / 2D sheets
python polyglot_run_all.py                     # run every installed language kernel
jupyter notebook industry-ml.ipynb             # run from this folder
```

Everything lives in one folder, so run all commands from the project root.

## Gallery

### 3D diagrams

**3D surface drawn from the polyglot kernel outputs**

![3D surface drawn from the polyglot kernel outputs](fig_3d_polyglot.png)

**The catalogue data in 3D**

![The catalogue data in 3D](fig_3d_data.png)

**3D maths surfaces**

![3D maths surfaces](fig_3d_math.png)

**3D machine-learning / engineering views**

![3D machine-learning / engineering views](fig_3d_ml_engineering.png)

**More 3D surfaces (Rosenbrock, saddle, sinc, helicoid ...)**

![More 3D surfaces (Rosenbrock, saddle, sinc, helicoid ...)](fig_v3_3d_surfaces.png)

**More 3D data views**

![More 3D data views](fig_v3_3d_data.png)

**3D chart gallery A**

![3D chart gallery A](fig_gallery_3d_a.png)

**3D chart gallery B**

![3D chart gallery B](fig_gallery_3d_b.png)

**MATLAB-style plots A**

![MATLAB-style plots A](fig_matlab_style_a.png)

**MATLAB-style plots B**

![MATLAB-style plots B](fig_matlab_style_b.png)

**ANSYS-style FEA contour plot (drawn with Matplotlib)**

![ANSYS-style FEA contour plot (drawn with Matplotlib)](fig_ansys_style_fea.png)

### 2D charts and polyglot statistics

**2D charts: donut, ridgeline, heatmap, bubble, violin ...**

![2D charts: donut, ridgeline, heatmap, bubble, violin ...](fig_v3_2d_charts.png)

**Polyglot kernel statistics**

![Polyglot kernel statistics](fig_v3_polyglot_charts.png)

**2D chart gallery A**

![2D chart gallery A](fig_gallery_2d_a.png)

**2D chart gallery B**

![2D chart gallery B](fig_gallery_2d_b.png)

**2D chart gallery C**

![2D chart gallery C](fig_gallery_2d_c.png)

**2D chart gallery D**

![2D chart gallery D](fig_gallery_2d_d.png)

**Simulation A**

![Simulation A](fig_simulation_a.png)

**Simulation B**

![Simulation B](fig_simulation_b.png)

### Machine learning

**Model comparison**

![Model comparison](fig_ml_model_comparison.png)

**Confusion matrix**

![Confusion matrix](fig_ml_confusion_matrix.png)

**ROC / precision-recall / regression**

![ROC / precision-recall / regression](fig_ml_roc_pr_regression.png)

**Clustering**

![Clustering](fig_ml_clustering.png)

### Diagrams

**Neural-network diagrams**

![Neural-network diagrams](fig_neural_network_diagrams.png)

**System diagrams**

![System diagrams](fig_system_diagrams.png)

**Graphviz pipeline diagram**

![Graphviz pipeline diagram](fig_graphviz_pipeline.png)

## Honest status

* The data contract, the 7 tests, the training run and the figure scripts were run and pass in the build environment.
* Of the 109 language kernels, 13 were executed and verified against the NumPy reference in the original build (Python, C, C++, Java, JavaScript, TypeScript, Perl, awk, Bash+bc, SQL, LaTeX, x86-64 assembly, sed). The rest are carefully written reference implementations that were **not compiled or run** and may need small fixes. Details: `POLYGLOT.md`.
* `ruff`, `mypy`, the Docker image and the GitHub Actions workflow were configured but **not run** here.
* `ci.yml` sits in the root to keep the project flat. GitHub only runs workflows from `.github/workflows/`, so create that file in the GitHub web UI and paste the content if you want CI.
* Models are `joblib` pickles - only load models you trained yourself (see `SECURITY.md`).

## Credits and licence

MIT licence, (c) 2026 Harpreet Singh. Catalogue entries belong to their original authors. If you use this project, see `CITATION.cff`.
