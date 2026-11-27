#!/usr/bin/env python3
"""v3: more 3D diagrams + 2D graphs/charts.   python make_charts_v3.py  -> fig_v3_*.png (4 sheets, 28 panels)"""
import json, warnings
from pathlib import Path
import matplotlib
if __name__ == "__main__":
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from matplotlib import cm
import make_3d_extra as base

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent; FIG = ROOT; POLY = ROOT
save = base.save
def a3(fig, r, c, k, t): return base.ax3(fig, r, c, k, t)

def sheet_3d_surfaces():
    fig = plt.figure(figsize=(19, 11))
    g = np.linspace(-2, 2, 90); X, Y = np.meshgrid(g, g)
    a3(fig, 2, 3, 1, "Rosenbrock valley").plot_surface(X, Y, np.log1p((1 - X) ** 2 + 100 * (Y - X ** 2) ** 2), cmap="magma", linewidth=0)
    a3(fig, 2, 3, 2, "monkey saddle").plot_surface(X, Y, X ** 3 - 3 * X * Y ** 2, cmap="coolwarm", linewidth=0)
    r = np.hypot(X, Y) * 3 + 1e-9
    ax = a3(fig, 2, 3, 3, "sinc ('Mexican hat') + floor contour"); Z = np.sin(r) / r
    ax.plot_surface(X, Y, Z, cmap="viridis", linewidth=0, alpha=.9); ax.contourf(X, Y, Z, zdir="z", offset=-.4, cmap="viridis")
    ax = a3(fig, 2, 3, 4, "3D vector field (rotation + lift)")
    q = np.linspace(-1, 1, 6); x, y, z = np.meshgrid(q, q, q)
    ax.quiver(x, y, z, -y, x, 0.3 * np.ones_like(z), length=.25, normalize=True, color=cm.plasma((z.ravel() + 1) / 2))
    ax = a3(fig, 2, 3, 5, "helicoid + catenoid")
    u, v = np.meshgrid(np.linspace(-2, 2, 40), np.linspace(0, 2 * np.pi, 60))
    ax.plot_surface(u * np.cos(v), u * np.sin(v), v / 2, cmap="summer", alpha=.8, linewidth=0)
    ax.plot_surface(np.cosh(u) * np.cos(v) + 4, np.cosh(u) * np.sin(v), u, cmap="autumn", alpha=.8, linewidth=0)
    ax = a3(fig, 2, 3, 6, "Gaussian curvature of a bump (colour)")
    Zb = np.exp(-(X ** 2 + Y ** 2)); Zx, Zy = np.gradient(Zb, g, g); Zxx = np.gradient(Zx, g, axis=1); Zyy = np.gradient(Zy, g, axis=0); Zxy = np.gradient(Zx, g, axis=0)
    K = (Zxx * Zyy - Zxy ** 2) / (1 + Zx ** 2 + Zy ** 2) ** 2
    ax.plot_surface(X, Y, Zb, facecolors=cm.RdBu((K / np.abs(K).max() + 1) / 2), linewidth=0)
    plt.tight_layout(); save(fig, "v3_3d_surfaces")

def sheet_3d_data():
    from sklearn.decomposition import TruncatedSVD
    from sklearn.feature_extraction.text import TfidfVectorizer
    from scipy.stats import gaussian_kde
    d = base.load_projects(); text = d["title"] + " " + d["description"]
    Z = TruncatedSVD(3, random_state=1).fit_transform(TfidfVectorizer(stop_words="english", min_df=2).fit_transform(text.str.lower()))
    fig = plt.figure(figsize=(19, 11))
    gh = d["domain"].eq("github.com").values
    ax = a3(fig, 2, 3, 1, "text space: GitHub (orange) vs other hosts (blue)")
    ax.scatter(*Z[~gh].T, s=10, c="#4c78a8", alpha=.6); ax.scatter(*Z[gh].T, s=6, c="#f28e2b", alpha=.5)
    k = gaussian_kde(Z[:, :2].T); g = np.linspace(Z[:, 0].min(), Z[:, 0].max(), 60); h = np.linspace(Z[:, 1].min(), Z[:, 1].max(), 60)
    GX, GY = np.meshgrid(g, h)
    ax = a3(fig, 2, 3, 2, "KDE density of projects (SV1, SV2)"); ax.plot_surface(GX, GY, k(np.vstack([GX.ravel(), GY.ravel()])).reshape(GX.shape), cmap="inferno", linewidth=0)
    top = d["industry"].value_counts().head(7).index
    ax = a3(fig, 2, 3, 3, "cylinder chart: industries on a ring")
    th = np.linspace(0, 2 * np.pi, len(top), endpoint=False)
    for t, n, c in zip(th, d["industry"].value_counts().head(7), cm.tab10(np.arange(7))):
        ax.bar3d(np.cos(t) * 3, np.sin(t) * 3, 0, .6, .6, n, color=c)
    ax.set_axis_off()
    ax = a3(fig, 2, 3, 4, "cumulative list growth by industry (ordered by README position)")
    for i, ind in enumerate(top):
        idx = np.where(d["industry"].values == ind)[0]; ax.plot(idx, np.full(len(idx), i), np.arange(1, len(idx) + 1), lw=2)
    ax.set_xlabel("README position"); ax.set_ylabel("industry #"); ax.set_zlabel("cumulative")
    ax = a3(fig, 2, 3, 5, "title length × description length × density")
    tl, dw = d["title"].str.len().values, d["desc_words"].values
    H, xe, ye = np.histogram2d(tl, dw, bins=[12, 12]); xs, ys = np.meshgrid(xe[:-1], ye[:-1], indexing="ij")
    ax.bar3d(xs.ravel(), ys.ravel(), 0, np.diff(xe)[0] * .9, np.diff(ye)[0] * .9, H.ravel(), color=cm.viridis(H.ravel() / H.max()))
    ax = a3(fig, 2, 3, 6, "SV1-SV2-SV3 hexagonal ‘tower’ of top industry centroids")
    for i, ind in enumerate(top):
        m = Z[d["industry"].values == ind].mean(0); ax.plot([m[0]] * 2, [m[1]] * 2, [0, m[2] if m[2] > 0 else 0.01 + abs(m[2])], lw=6, color=cm.tab10(i)); ax.scatter(*m, s=80, color=cm.tab10(i), edgecolor="k")
    plt.tight_layout(); save(fig, "v3_3d_data")

def sheet_2d_charts():
    import seaborn as sns
    d = base.load_projects(); top = list(d["industry"].value_counts().head(8).index); s = d[d["industry"].isin(top)]
    fig, ax = plt.subplots(3, 3, figsize=(19, 15)); a = ax.ravel()
    vc = d["industry"].value_counts()
    a[0].pie(vc.head(8).tolist() + [vc.iloc[8:].sum()], labels=[t[:14] for t in vc.head(8).index] + ["other"], wedgeprops=dict(width=.4), startangle=90); a[0].set_title("donut: share of projects")
    for i, ind in enumerate(top):                                  # ridgeline
        v = s.loc[s.industry == ind, "desc_words"]; xs = np.linspace(0, 40, 200)
        if v.std() > 0:
            from scipy.stats import gaussian_kde; y = gaussian_kde(v)(xs); a[1].fill_between(xs, i, i + y / y.max() * .9, alpha=.7)
    a[1].set_yticks(range(8)); a[1].set_yticklabels([t[:14] for t in top], fontsize=7); a[1].set_title("ridgeline: description words")
    ct = pd.crosstab(s.industry, s.domain.where(s.domain.isin(d.domain.value_counts().head(8).index), "other"))
    sns.heatmap(ct, ax=a[2], cmap="mako_r", annot=True, fmt="d", cbar=False, annot_kws={"size": 6}); a[2].set_title("heatmap: industry × domain")
    g = s.groupby("industry").agg(n=("url", "size"), w=("desc_words", "mean"), gh=("domain", lambda x: (x == "github.com").mean()))
    a[3].scatter(g.n, g.w, s=g.gh * 800, c=g.gh, cmap="coolwarm", edgecolor="k", alpha=.8); a[3].set_xlabel("projects"); a[3].set_ylabel("mean words"); a[3].set_title("bubble: size = GitHub share")
    pc = g.copy(); pc = (pc - pc.min()) / (pc.max() - pc.min())
    for r, row in pc.iterrows(): a[4].plot(range(3), row.values, marker="o", alpha=.7)
    a[4].set_xticks(range(3)); a[4].set_xticklabels(["projects", "words", "GitHub"]); a[4].set_title("parallel coordinates")
    srt = g.sort_values("n"); a[5].hlines(range(len(srt)), 0, srt.n, color="#4c78a8"); a[5].plot(srt.n, range(len(srt)), "o", color="#e15759"); a[5].set_yticks(range(len(srt))); a[5].set_yticklabels([t[:14] for t in srt.index], fontsize=7); a[5].set_title("lollipop: projects")
    p = plt.subplot(3, 3, 7, projection="polar"); ang = np.linspace(0, 2 * np.pi, len(g), endpoint=False); p.bar(ang, g.n, width=.6, color=cm.tab10(np.arange(len(g)))); p.set_xticks(ang); p.set_xticklabels([t[:8] for t in g.index], fontsize=6); p.set_title("polar bar")
    a[7].stackplot(np.arange(len(g)), (1 - g.gh), g.gh, labels=["other hosts", "GitHub"], colors=["#9ecae1", "#f28e2b"]); a[7].set_xticks(range(len(g))); a[7].set_xticklabels([t[:8] for t in g.index], rotation=45, fontsize=7); a[7].legend(fontsize=7); a[7].set_title("stacked area: host mix")
    sns.violinplot(data=s, y="industry", x="desc_words", order=top, ax=a[8], cut=0, inner="quartile", color="#b07aa1"); a[8].set_yticklabels([t[:14] for t in top], fontsize=7); a[8].set_title("violin: description words")
    plt.tight_layout(); save(fig, "v3_2d_charts")

def sheet_polyglot_charts():
    man = json.loads((ROOT / "polyglot_manifest.json").read_text(encoding="utf-8"))
    st = json.loads((ROOT / "polyout_status.json").read_text())
    loc = []
    for m in man:
        f = ROOT / m["flat"]; t = f.read_text(encoding="utf-8")
        loc.append((m["name"].split(" (")[0], len([l for l in t.splitlines() if l.strip()]), len(t), m["slug"]))
    d = pd.DataFrame(loc, columns=["lang", "lines", "chars", "slug"]); d["verified"] = d.slug.map(lambda s: st.get(s) == "verified")
    fig, ax = plt.subplots(2, 2, figsize=(19, 12)); a = ax.ravel()
    t = d.sort_values("lines", ascending=False).head(25); a[0].barh(t.lang[::-1], t.lines[::-1], color=np.where(t.verified[::-1], "#59a14f", "#f28e2b")); a[0].set_title("25 longest kernels (green = verified)")
    a[1].hist(d.lines, bins=20, color="#4c78a8"); a[1].axvline(d.lines.median(), color="r", ls="--"); a[1].set_title(f"lines per kernel (median {int(d.lines.median())})")
    a[2].scatter(d.lines, d.chars, c=np.where(d.verified, "#59a14f", "#f28e2b"), s=40, edgecolor="k"); a[2].set_xlabel("non-blank lines"); a[2].set_ylabel("characters"); a[2].set_title("size vs. density")
    a[3].pie([d.verified.sum(), (~d.verified).sum()], labels=["verified by execution", "written, not run here"], colors=["#59a14f", "#f28e2b"], autopct="%1.0f%%", wedgeprops=dict(width=.45)); a[3].set_title("verification coverage")
    plt.tight_layout(); save(fig, "v3_polyglot_charts")

if __name__ == "__main__":
    sheet_3d_surfaces(); sheet_3d_data(); sheet_2d_charts(); sheet_polyglot_charts()
