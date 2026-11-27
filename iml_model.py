"""Reproducible text classifier: project title+description -> industry.  Emits a model card with provenance."""
from __future__ import annotations

import json
import platform
import warnings
import time
from pathlib import Path

import joblib
import numpy as np
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline

import iml_parser as parser
import iml_quality as quality

SEED = 42
ABSTAIN_THRESHOLD = 0.40       # human-in-the-loop: below this confidence the prediction is sent to a person


def _pipe():
    return make_pipeline(
        TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1, sublinear_tf=True),
        LogisticRegression(max_iter=3000, C=10.0, random_state=SEED),
    )


def _xy(df):
    return (df["title"] + " " + df["description"]).str.lower(), df["industry"]


def train(readme: str | Path = "CATALOGUE.md", out_dir: str | Path = "models") -> dict:
    t0 = time.time()
    df = parser.load(readme)
    X, y = _xy(df)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=SEED, stratify=y)
    pipe = _pipe().fit(Xtr, ytr)
    pred = pipe.predict(Xte)
    proba = pipe.predict_proba(Xte).max(axis=1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")          # tiny classes (<5 members) cannot fill every CV fold
        cv = cross_val_score(_pipe(), X, y, cv=StratifiedKFold(5, shuffle=True, random_state=SEED), scoring="accuracy")
    card = {
        "intended_use": "Browse/organise a public list of ML projects by industry. NOT for decisions about people.",
        "data": {"readme_sha256": quality.report(readme)["readme_sha256"], "rows": int(len(df)), "classes": int(y.nunique())},
        "metrics": {
            "holdout_accuracy": round(float(accuracy_score(yte, pred)), 4),
            "holdout_macro_f1": round(float(f1_score(yte, pred, average="macro")), 4),
            "cv5_accuracy_mean": round(float(cv.mean()), 4),
            "cv5_accuracy_std": round(float(cv.std()), 4),
            "auto_decided_share_at_threshold": round(float((proba >= ABSTAIN_THRESHOLD).mean()), 4),
            "majority_baseline": round(float(y.value_counts(normalize=True).iloc[0]), 4),
        },
        "abstain_threshold": ABSTAIN_THRESHOLD,
        "seed": SEED,
        "versions": {"python": platform.python_version(), "scikit-learn": sklearn.__version__, "numpy": np.__version__},
        "train_seconds": round(time.time() - t0, 2),
    }
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipe.fit(X, y), out / "industry_classifier.joblib")
    (out / "model_card.json").write_text(json.dumps(card, indent=2), encoding="utf-8")
    return card


def predict(text: str, model_dir: str | Path = "models", k: int = 3) -> dict:
    pipe = joblib.load(Path(model_dir) / "industry_classifier.joblib")
    p = pipe.predict_proba([text.lower()])[0]
    best = np.argsort(p)[::-1][:k]
    top = [{"industry": str(pipe.classes_[i]), "probability": round(float(p[i]), 4)} for i in best]
    return {"top": top, "needs_human_review": bool(top[0]["probability"] < ABSTAIN_THRESHOLD)}
