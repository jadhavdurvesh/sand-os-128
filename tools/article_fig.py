#!/usr/bin/env python3
"""Second figure for the journal article: per-benchmark modelled slowdown at L=8 (no bit / bit / tag cache 4 and 64 lines, 30-cycle miss),
computed from docs/paper/macro.json and docs/paper/vcache.json (no new measurements). Output: docs/paper/article-fig2.pdf."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(root, "docs/paper/macro.json")))["rows"]
names = ["merge sort", "SpMV", "BFS", "LCS", "stencil", "BST"]
series = [("no bit", "#c0392b", lambda r: 8 * r["macs_noflags"]), ("with bit", "#2e8b57", lambda r: 8 * r["macs_flags"]),
          ("tag cache, 4 lines", "#555555", lambda r: 30 * r["tag_misses"]["4"]), ("tag cache, 64 lines", "#aaaaaa", lambda r: 30 * r["tag_misses"]["64"])]
fig, ax = plt.subplots(figsize=(3.4, 2.1), dpi=300); w = 0.2
for i, (lab, c, f) in enumerate(series):
    ax.bar([k + (i - 1.5) * w for k in range(6)], [100 * f(r) / r["glyphs_cap"] for r in rows], w, color=c, label=lab)
ax.set_xticks(range(6)); ax.set_xticklabels(names, fontsize=6); ax.tick_params(labelsize=6)
ax.set_ylabel("modelled slowdown (%)", fontsize=7); ax.legend(fontsize=5.5, frameon=False, ncol=2, loc="upper left")
ax.set_ylim(0, 270)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(pad=0.3); fig.savefig(os.path.join(root, "docs/paper/article-fig2.pdf"))
