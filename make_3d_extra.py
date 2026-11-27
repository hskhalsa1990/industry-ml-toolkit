#!/usr/bin/env python3
"""Extra 3D diagrams for the Industry ML notebook (matplotlib mplot3d only).

    python make_3d_extra.py            # writes fig_3d_*.png  (4 sheets, 24 panels)

Run `python polyglot_run_all.py` first if you want the polyglot panels to use real outputs;
otherwise they fall back to the NumPy reference surface.
"""
import json, re, warnings
from pathlib import Path

import matplotlib
if __name__ == "__main__":
    matplotlib.use("Agg")          # headless when run as a script; notebooks keep their inline backend
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import cm
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent
FIG = ROOT
POLY = ROOT

def save(fig, name):
    fig.savefig(FIG / f"fig_{name}.png", dpi=110, bbox_inches="tight"); plt.close(fig); print("saved", name)

def ax3(fig, r, c, k, title, **kw):
    ax = fig.add_subplot(r, c, k, projection="3d"); ax.set_title(title, fontsize=11); return ax

# ---------------------------------------------------------------- README -> DataFrame (shared parser)
def load_projects() -> pd.DataFrame:
    import iml_parser as parser
    return parser.load(ROOT / "CATALOGUE.md")

# ================================================================= SHEET 1: polyglot 3D
def sheet_polyglot():
    i, j = np.meshgrid(np.arange(21), np.arange(21), indexing="ij")
    X, Y = (i - 10) * 0.3, (j - 10) * 0.3
    ref = np.sin(np.hypot(X, Y))
    status = json.loads((ROOT / "polyout_status.json").read_text()) if (ROOT / "polyout_status.json").exists() else {}
    def surf(slug):
        f = ROOT / f"polyout_{slug}.csv"
        return np.loadtxt(f, delimiter=",")[:, 2].reshape(21, 21) if f.exists() else ref
    fig = plt.figure(figsize=(19, 11))
    for k, slug in enumerate(["python", "c", "java", "javascript"], 1):
        ax = ax3(fig, 2, 3, k, f"{slug}: sin(√(x²+y²)) ({'real output' if (ROOT/('polyout_'+slug+'.csv')).exists() else 'reference'})")
        ax.plot_surface(X, Y, surf(slug), cmap="viridis", linewidth=0.2, edgecolor="k", alpha=0.9)
    ax = ax3(fig, 2, 3, 5, "max |error| of every verified language vs NumPy (×10⁴)")
    verified = [s for s, v in status.items() if v == "verified" and s != "sed"]
    errs = np.array([np.abs(surf(s) - ref).max() * 1e4 for s in verified]) if verified else np.zeros(1)
    ax.bar3d(np.arange(len(errs)), np.zeros(len(errs)), np.zeros(len(errs)), 0.7, 0.7, errs, color=cm.plasma(errs / (errs.max() or 1)))
    ax.set_xticks(np.arange(len(errs)) + 0.35); ax.set_xticklabels(verified, rotation=60, fontsize=7); ax.set_yticks([]); ax.set_ylim(0, 4); ax.set_zlabel("error ×1e-4"); ax.set_box_aspect((3, 1, 1))
    # language families x status
    fam = {
      "Systems / compiled": "assembly c cpp d rust zig go nim odin vala pascal delphi ada fortran cobol modula2 chapel objectivec algol b mojo cuda opencl",
      "Managed (JVM/.NET)": "java csharp kotlin scala groovy fsharp vbnet clojure processing dart haxe actionscript hack",
      "Scripting": "python javascript typescript coffeescript perl php ruby lua bash awk sed batchfile powershell tcl rexx applescript autohotkey gdscript raku vbscript vba",
      "Functional / logic": "haskell ocaml reason standardml elixir erlang elm purescript idris lean racket scheme commonlisp lisp emacslisp factor forth prolog mercury smalltalk io nix",
      "Scientific / data": "matlab octave julia r j apl wolfram sas sql plsql logo",
      "Hardware / web / other": "verilog vhdl solidity vyper webassembly html css latex postscript coldfusion abap apex qsharp labview ladderlogic scratch",
    }
    man = json.loads((ROOT / "polyglot_manifest.json").read_text(encoding="utf-8"))
    slug2fam = {s: f for f, ss in fam.items() for s in ss.split()}
    cats = ["verified here", "written, not run here", "design notes / driver"]
    design = {"labview", "scratch", "ladderlogic", "batchfile", "sed"}
    grid = np.zeros((len(fam), 3)); names = list(fam)
    for m in man:
        s = m["slug"]; f = names.index(slug2fam.get(s, names[-1]))
        c = 2 if s in design else (0 if status.get(s) == "verified" else 1)
        grid[f, c] += 1
    ax = ax3(fig, 2, 3, 6, "109 languages by family and status")
    xs, ys = np.meshgrid(np.arange(len(names)), np.arange(3), indexing="ij")
    ax.bar3d(xs.ravel(), ys.ravel(), 0, 0.7, 0.7, grid.ravel(), color=np.tile(["#59a14f", "#f28e2b", "#4c78a8"], len(names)))
    ax.set_xticks(np.arange(len(names)) + 0.35); ax.set_xticklabels([n.split(" /")[0] for n in names], rotation=40, fontsize=7)
    ax.set_yticks(np.arange(3) + 0.35); ax.set_yticklabels(["verified", "not run", "notes"], fontsize=7); ax.set_zlabel("languages")
    plt.tight_layout(); save(fig, "3d_polyglot")

# ================================================================= SHEET 2: README data in 3D
def sheet_data():
    from sklearn.cluster import KMeans
    from sklearn.decomposition import TruncatedSVD
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import confusion_matrix
    from sklearn.model_selection import train_test_split
    import networkx as nx
    d = load_projects()
    fig = plt.figure(figsize=(19, 11))
    # (1) industry x description-length bars
    top = list(d["industry"].value_counts().head(8).index)
    bins = pd.cut(d["desc_words"], [-1, 0, 5, 10, 1000], labels=["none", "1-5", "6-10", "11+"])
    tab = pd.crosstab(d["industry"], bins).loc[top]
    ax = ax3(fig, 2, 3, 1, "projects: industry × description length")
    xx, yy = np.meshgrid(np.arange(len(top)), np.arange(4), indexing="ij")
    ax.bar3d(xx.ravel(), yy.ravel(), 0, 0.7, 0.7, tab.values.ravel(), color=cm.viridis(yy.ravel() / 3))
    ax.set_xticks(np.arange(len(top)) + 0.35); ax.set_xticklabels([t[:14] for t in top], rotation=55, fontsize=6)
    ax.set_yticks(np.arange(4) + 0.35); ax.set_yticklabels(tab.columns, fontsize=7); ax.set_zlabel("projects")
    # (2) clusters in text space
    text = (d["title"] + " " + d["description"]).str.lower()
    V = TfidfVectorizer(stop_words="english", min_df=2).fit_transform(text)
    Z = TruncatedSVD(3, random_state=42).fit_transform(V)
    km = KMeans(6, n_init=10, random_state=42).fit(Z)
    ax = ax3(fig, 2, 3, 2, "k-means (k=6) clusters in 3D text space")
    ax.scatter(*Z.T, c=km.labels_, cmap="tab10", s=10, alpha=0.7)
    ax.scatter(*km.cluster_centers_.T, c="k", marker="*", s=250, label="centroids"); ax.legend(loc="upper left", fontsize=8)
    # (3) bipartite network industry <-> domain
    top_dom = d["domain"].value_counts().head(10).index
    sub = d[d["domain"].isin(top_dom)]
    G = nx.Graph()
    for (ind, dom), n in sub.groupby(["industry", "domain"]).size().items(): G.add_edge("I:" + ind[:16], "D:" + dom, weight=n)
    pos = nx.spring_layout(G, dim=3, seed=7, k=0.6)
    ax = ax3(fig, 2, 3, 3, "3D network: industries (blue) ↔ web domains (orange)")
    for u, v, w in G.edges(data=True):
        ax.plot(*zip(pos[u], pos[v]), color="gray", alpha=0.35, lw=0.5 + 0.4 * w["weight"] ** 0.5)
    for n in G.nodes:
        ax.scatter(*pos[n], s=30 + 18 * G.degree(n), c="#4c78a8" if n.startswith("I:") else "#f28e2b", edgecolor="k", linewidth=0.3)
    for n in list(G.nodes)[:0]: pass
    ax.set_axis_off()
    # (4) 3D confusion matrix
    top6 = list(d["industry"].value_counts().head(6).index); s6 = d[d["industry"].isin(top6)]
    Xtr, Xte, ytr, yte = train_test_split(text[s6.index], s6["industry"], test_size=0.3, random_state=42, stratify=s6["industry"])
    vec = TfidfVectorizer(stop_words="english", min_df=1).fit(Xtr)
    clf = LogisticRegression(max_iter=2000).fit(vec.transform(Xtr), ytr)
    cmx = confusion_matrix(yte, clf.predict(vec.transform(Xte)), labels=top6)
    ax = ax3(fig, 2, 3, 4, "3D confusion matrix (logistic regression, top-6 industries)")
    xx, yy = np.meshgrid(np.arange(6), np.arange(6), indexing="ij")
    ax.bar3d(xx.ravel(), yy.ravel(), 0, 0.7, 0.7, cmx.ravel(), color=np.where(xx.ravel() == yy.ravel(), "#59a14f", "#e15759"))
    ax.set_xlabel("true"); ax.set_ylabel("predicted"); ax.set_zlabel("count")
    ax.set_xticks(np.arange(6) + 0.35); ax.set_xticklabels([t[:6] for t in top6], fontsize=6); ax.set_yticks(np.arange(6) + 0.35); ax.set_yticklabels([t[:6] for t in top6], fontsize=6)
    # (5) top domains: rank x size x github flag as 3D lollipops
    dom = d["domain"].value_counts().head(15)
    ax = ax3(fig, 2, 3, 5, "top 15 domains: rank × share of list × name length")
    for r, (n, c) in enumerate(dom.items()):
        ax.plot([r, r], [len(n), len(n)], [0, c], color="#4c78a8"); ax.scatter(r, len(n), c, s=40 + c / 4, c="#e15759")
    ax.set_xlabel("rank"); ax.set_ylabel("domain-name length"); ax.set_zlabel("projects")
    # (6) industry radar-in-3D: three metrics per industry
    g = d.groupby("industry").agg(n=("url", "size"), words=("desc_words", "mean"), gh=("domain", lambda s: (s == "github.com").mean()))
    ax = ax3(fig, 2, 3, 6, "industries: size × mean words × GitHub share")
    sc = ax.scatter(g["n"], g["words"], g["gh"], s=g["n"] * 1.5, c=g["gh"], cmap="coolwarm", edgecolor="k")
    ax.set_xlabel("projects"); ax.set_ylabel("mean description words"); ax.set_zlabel("GitHub share")
    plt.tight_layout(); save(fig, "3d_data")

# ================================================================= SHEET 3: mathematics in 3D
def sheet_math():
    from scipy.special import sph_harm_y
    from scipy.integrate import solve_ivp
    fig = plt.figure(figsize=(19, 11))
    # (1) Lorenz attractor
    sol = solve_ivp(lambda t, s: [10 * (s[1] - s[0]), s[0] * (28 - s[2]) - s[1], s[0] * s[1] - 8 / 3 * s[2]], [0, 50], [1, 1, 1], t_eval=np.linspace(0, 50, 8000))
    ax = ax3(fig, 2, 3, 1, "Lorenz attractor")
    ax.scatter(*sol.y, c=sol.t, cmap="turbo", s=1.2); ax.set_axis_off()
    # (2) torus + trefoil knot
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(0, 2 * np.pi, 30))
    ax = ax3(fig, 2, 3, 2, "torus and a trefoil knot")
    ax.plot_surface((2 + np.cos(v)) * np.cos(u), (2 + np.cos(v)) * np.sin(u), np.sin(v), cmap="Blues", alpha=0.45, linewidth=0)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t), -np.sin(3 * t) , color="crimson", lw=3); ax.set_axis_off()
    # (3) Möbius strip
    u, w = np.meshgrid(np.linspace(0, 2 * np.pi, 120), np.linspace(-0.4, 0.4, 12))
    ax = ax3(fig, 2, 3, 3, "Möbius strip")
    ax.plot_surface((1 + w * np.cos(u / 2)) * np.cos(u), (1 + w * np.cos(u / 2)) * np.sin(u), w * np.sin(u / 2), cmap="twilight", linewidth=0.2, edgecolor="k"); ax.set_axis_off()
    # (4) Klein bottle (figure-8 immersion)
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 80), np.linspace(0, 2 * np.pi, 40))
    r = 2
    ax = ax3(fig, 2, 3, 4, "Klein bottle (figure-8 immersion)")
    ax.plot_surface((r + np.cos(u / 2) * np.sin(v) - np.sin(u / 2) * np.sin(2 * v)) * np.cos(u),
                    (r + np.cos(u / 2) * np.sin(v) - np.sin(u / 2) * np.sin(2 * v)) * np.sin(u),
                    np.sin(u / 2) * np.sin(v) + np.cos(u / 2) * np.sin(2 * v), cmap="magma", linewidth=0, alpha=0.9); ax.set_axis_off()
    # (5) spherical harmonic Y_3^2 (real part) as a radius-deformed sphere
    th, ph = np.meshgrid(np.linspace(0, np.pi, 90), np.linspace(0, 2 * np.pi, 90))
    Y = sph_harm_y(3, 2, th, ph).real
    R = np.abs(Y)
    ax = ax3(fig, 2, 3, 5, "spherical harmonic Y₃² (|Y| as radius, colour = sign)")
    ax.plot_surface(R * np.sin(th) * np.cos(ph), R * np.sin(th) * np.sin(ph), R * np.cos(th), facecolors=cm.coolwarm((np.sign(Y) + 1) / 2), linewidth=0); ax.set_axis_off()
    # (6) two-source wave interference
    x = np.linspace(-6, 6, 160); X, Y2 = np.meshgrid(x, x)
    k = 3.0; z = np.cos(k * np.hypot(X - 1.5, Y2)) / (1 + np.hypot(X - 1.5, Y2)) ** 0.5 + np.cos(k * np.hypot(X + 1.5, Y2)) / (1 + np.hypot(X + 1.5, Y2)) ** 0.5
    ax = ax3(fig, 2, 3, 6, "two-source wave interference")
    ax.plot_surface(X, Y2, z, cmap="ocean", linewidth=0, rstride=2, cstride=2)
    plt.tight_layout(); save(fig, "3d_math")

# ================================================================= SHEET 4: ML + engineering in 3D
def sheet_ml_eng():
    from sklearn.datasets import make_moons
    from sklearn.neural_network import MLPClassifier
    from scipy.stats import multivariate_normal
    fig = plt.figure(figsize=(19, 11))
    # (1) decision surface of an MLP
    Xm, ym = make_moons(300, noise=0.2, random_state=0)
    mlp = MLPClassifier((16, 16), max_iter=1500, random_state=0).fit(Xm, ym)
    gx, gy = np.meshgrid(np.linspace(-2, 3, 70), np.linspace(-1.5, 2, 70))
    P = mlp.predict_proba(np.c_[gx.ravel(), gy.ravel()])[:, 1].reshape(gx.shape)
    ax = ax3(fig, 2, 3, 1, "MLP probability surface P(class 1)")
    ax.plot_surface(gx, gy, P, cmap="RdBu_r", alpha=0.75, linewidth=0); ax.scatter(Xm[:, 0], Xm[:, 1], ym, c=ym, cmap="RdBu_r", s=8, edgecolor="k", linewidth=0.2)
    # (2) loss landscape + gradient descent paths
    f = lambda a, b: (a ** 2 + b - 11) ** 2 + (a + b ** 2 - 7) ** 2
    gr = lambda a, b: np.array([4 * a * (a ** 2 + b - 11) + 2 * (a + b ** 2 - 7), 2 * (a ** 2 + b - 11) + 4 * b * (a + b ** 2 - 7)])
    a_, b_ = np.meshgrid(np.linspace(-5, 5, 100), np.linspace(-5, 5, 100))
    ax = ax3(fig, 2, 3, 2, "loss landscape (Himmelblau) + gradient descent")
    ax.plot_surface(a_, b_, np.log1p(f(a_, b_)), cmap="terrain", alpha=0.6, linewidth=0)
    for start, col in [((-4, 4), "red"), ((4, 4), "black"), ((0, -4), "magenta")]:
        p = np.array(start, float); path = [p.copy()]
        for _ in range(60): p = p - 0.005 * gr(*p); path.append(p.copy())
        path = np.array(path); ax.plot(path[:, 0], path[:, 1], np.log1p(f(path[:, 0], path[:, 1])) + 0.2, color=col, lw=2.5)
    # (3) Gaussian mixture density
    gx2, gy2 = np.meshgrid(np.linspace(-6, 6, 120), np.linspace(-6, 6, 120)); pos = np.dstack([gx2, gy2])
    dens = sum(w * multivariate_normal(m, c).pdf(pos) for w, m, c in [(0.4, [-2, -2], [[1, .5], [.5, 1]]), (0.35, [2, 1], [[1.5, 0], [0, .6]]), (0.25, [-1, 3], [[.5, 0], [0, 1.2]])])
    ax = ax3(fig, 2, 3, 3, "Gaussian mixture density")
    ax.plot_surface(gx2, gy2, dens, cmap="inferno", linewidth=0); ax.contourf(gx2, gy2, dens, zdir="z", offset=-0.02, cmap="inferno")
    # (4) 3D heat diffusion (explicit finite differences, three snapshots stacked)
    N = 50; T = np.zeros((N, N)); T[20:30, 20:30] = 100; snaps = {0: T.copy()}
    for step in range(1, 301):
        T[1:-1, 1:-1] += 0.2 * (T[2:, 1:-1] + T[:-2, 1:-1] + T[1:-1, 2:] + T[1:-1, :-2] - 4 * T[1:-1, 1:-1])
        if step in (100, 300): snaps[step] = T.copy()
    gx3, gy3 = np.meshgrid(np.arange(N), np.arange(N))
    ax = ax3(fig, 2, 3, 4, "heat diffusion: t = 0, 100, 300 steps")
    for (step, S), c in zip(snaps.items(), ["Reds", "Oranges", "YlOrBr"]):
        ax.plot_surface(gx3, gy3, S, cmap=c, alpha=0.85, linewidth=0, rstride=2, cstride=2)
    # (5) cantilever beam: deflected 3D box coloured by bending stress
    Lb, b, h, E, Pl = 1.0, 0.05, 0.05, 200e9, 1000.0; I = b * h ** 3 / 12
    xb = np.linspace(0, Lb, 60); w = Pl * xb ** 2 * (3 * Lb - xb) / (6 * E * I) * 150     # deflection x150 for visibility
    sigma = Pl * (Lb - xb) * (h / 2) / I / 1e6                                              # MPa at the top fibre
    ax = ax3(fig, 2, 3, 5, "cantilever beam (deflection ×150, colour = top-fibre stress, MPa)")
    zz = np.array([-h / 2, h / 2]); XB, ZB = np.meshgrid(xb, zz)
    for y0 in (-b / 2, b / 2):
        ax.plot_surface(XB, np.full_like(XB, y0), ZB - w, color="#9ecae1", alpha=0.5, linewidth=0)
    YB, XB2 = np.meshgrid([-b / 2, b / 2], xb)
    ax.plot_surface(XB2, YB, np.tile((h / 2 - w)[:, None], (1, 2)), facecolors=cm.jet(np.tile((sigma / sigma.max())[:, None], (1, 2))), linewidth=0)
    ax.set_box_aspect((3, 1, 1)); ax.set_xlabel("x (m)"); ax.set_zlim(-0.5, 0.1)
    # (6) 3D ROC-style: accuracy vs model depth vs noise
    depth = np.arange(1, 11); noise = np.linspace(0, 0.5, 11); Dg, Ng = np.meshgrid(depth, noise)
    acc = 0.5 + 0.5 * (1 - np.exp(-0.5 * Dg)) * (1 - Ng) ** 1.5 - 0.01 * np.maximum(Dg - 6, 0) * Ng * 4
    ax = ax3(fig, 2, 3, 6, "illustrative accuracy vs. depth vs. label noise (synthetic)")
    ax.plot_surface(Dg, Ng, acc, cmap="viridis", linewidth=0); ax.set_xlabel("depth"); ax.set_ylabel("noise"); ax.set_zlabel("accuracy")
    plt.tight_layout(); save(fig, "3d_ml_engineering")

if __name__ == "__main__":
    sheet_polyglot(); sheet_data(); sheet_math(); sheet_ml_eng()
