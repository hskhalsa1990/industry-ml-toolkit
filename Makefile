.PHONY: install dev lint format typecheck test quality train figures polyglot docker clean all
PY ?= python3

install:   ; $(PY) -m pip install -r requirements.txt
dev:       ; $(PY) -m pip install -r requirements-dev.txt && pre-commit install
lint:      ; ruff check . && ruff format --check .
format:    ; ruff check --fix . && ruff format .
typecheck: ; mypy
test:      ; $(PY) -m unittest discover -s . -p "test_*.py" -v
quality:   ; $(PY) industry_ml.py quality
train:     ; $(PY) industry_ml.py train
figures:   ; $(PY) industry_ml.py figures
polyglot:  ; $(PY) polyglot_run_all.py
docker:    ; docker build -t industry-ml . && docker run --rm industry-ml
all: quality test train figures
clean:     ; rm -rf models data __pycache__ .mypy_cache .ruff_cache
