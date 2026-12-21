"""Read the small blue dots, the bars and the error bars of the bar charts out of the two PDFs.

Needs PyMuPDF (`pip install pymupdf`) and the two open-access PDFs of the paper saved in sources/:

  sources/10.1038--s41588-026-02549-3.pdf   the article (PMC Open Access copy, PMC13083259)
  sources/41588_2026_2549_MOESM1_ESM.pdf    Supplementary Information

Writes the three CSV files that every other script of this repository reads:

  <name>.csv   one row per plotted dot: figure, panel, series (legend entry), category (x-axis
               label), bar number, dot number (the order in which the PDF draws the dots of a bar),
               PDF x and y (pt), and the value read off the y axis
  bars.csv     one row per bar: its height and the two ends of its error bar, in axis units
  axes.csv     the y-axis ticks of every panel (PDF y in pt and the tick label)

How it works. The figures are base-R bar charts. Each dot is a small filled circle (four Bezier
curves) in colour (0.2, 0.45, 0.65); its centre is the centre of its bounding box. Each y axis is a
column of short horizontal tick marks with a numeric label centred on each tick: value = a + b * y_pt,
fitted by least squares over the ticks of the panel (the largest tick residual is printed). A bar is
a filled rectangle that stands on the 0 tick of an axis. Each dot belongs to the bar whose x range
contains it, in the panel whose y range contains it. The series of a bar is the legend text next to
the legend key of the same colour; its category is the x-axis label under its group of bars.

Run:  python extract_figure_points.py
"""

import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import fitz  # PyMuPDF
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
ARTICLE = "10.1038--s41588-026-02549-3.pdf"
SUPP = "41588_2026_2549_MOESM1_ESM.pdf"
NAME = "Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots"
OUT, BARS, AXES = HERE / f"{NAME}.csv", HERE / "bars.csv", HERE / "axes.csv"

# (pdf, page) -> figure name. Every bar chart of the two PDFs that carries these dots.
PAGES = {
    (ARTICLE, 5): "Fig. 3",
    (ARTICLE, 18): "Extended Data Fig. 1",
    (SUPP, 4): "Supplementary Fig. 2",
    (SUPP, 5): "Supplementary Fig. 3",
    (SUPP, 8): "Supplementary Fig. 6",
    (SUPP, 9): "Supplementary Fig. 7",
    (SUPP, 11): "Supplementary Fig. 9",
    (SUPP, 14): "Supplementary Fig. 12",
    (SUPP, 22): "Supplementary Fig. 20",
    (SUPP, 37): "Supplementary Fig. 35",
}
DOT_FILL = (0.2, 0.45, 0.65)
# Labels that are not text in the PDF, read off the rendered page: the tick labels of Extended Data
# Fig. 1 (bottom to top) and the rotated category labels of Supplementary Fig. 12 (left to right).
TICK_LABELS = {(ARTICLE, 18): ["0.00", "0.01", "0.02", "0.03", "0.04", "0.05"]}
CATEGORIES = {(SUPP, 14): ["LowLD & LowMAF", "LowLD & HighMAF", "HighLD & LowMAF", "HighLD & HighMAF"],
              (ARTICLE, 18): ["0.8", "0.9", "0.95", "0.99"]}
# Legend of Extended Data Fig. 1 (outlines too): the series of the bars of each group, left to right.
SERIES = {(ARTICLE, 18): ["SBayesRC", "SuSiE-inf", "FINEMAP-inf", "SuSiE", "FINEMAP"]}
NUM = re.compile(r"\d+(\.\d+)?")


def rgb(c):
    return tuple(round(float(v), 2) for v in c) if c else None


def axes_of(page, fixed=None):
    """y axes: columns of short horizontal ticks (same right end) with a numeric label each."""
    words = page.get_text("words")
    if fixed:                                   # labels drawn as outlines: one column of ticks
        ys = sorted({round(it[1].y, 4) for d in page.get_drawings() if d["type"] == "s" for it in d["items"]
                     if it[0] == "l" and abs(it[1].y - it[2].y) < 1e-3 and 1.0 < abs(it[1].x - it[2].x) < 8
                     and min(it[1].x, it[2].x) < 200}, reverse=True)
        words = [w for w in words if not NUM.fullmatch(w[4])]
        assert len(ys) == len(fixed), (ys, fixed)
        xr = round(max(max(it[1].x, it[2].x) for d in page.get_drawings() if d["type"] == "s" for it in d["items"]
                       if it[0] == "l" and abs(it[1].y - it[2].y) < 1e-3 and round(it[1].y, 4) == ys[0]
                       and 1.0 < abs(it[1].x - it[2].x) < 8), 1)
        g = [(xr, y, float(lab), lab) for y, lab in zip(ys, fixed)]
        y = np.array([t[1] for t in g]); v = np.array([t[2] for t in g])
        b, a = np.polyfit(y, v, 1)
        return [{"x": xr, "ticks": sorted(g, key=lambda t: t[1]), "a": a, "b": b, "ytop": y.min(), "ybot": y.max(),
                 "y0": (0 - a) / b, "resid": float(np.abs(a + b * y - v).max())}]
    ticks = []
    for d in page.get_drawings():
        if d["type"] != "s":
            continue
        for it in d["items"]:
            if it[0] == "l" and abs(it[1].y - it[2].y) < 1e-3 and 1.0 < abs(it[1].x - it[2].x) < 8:
                x0, x1 = sorted((it[1].x, it[2].x))
                lab = [w for w in words if NUM.fullmatch(w[4]) and abs((w[1] + w[3]) / 2 - it[1].y) < 1.0
                       and x0 - 25 < w[2] <= x0 + 0.5]
                if lab:
                    ticks.append((round(x1, 1), it[1].y, float(lab[0][4]), lab[0][4]))
    by = defaultdict(list)
    for t in ticks:
        by[t[0]].append(t)
    out = []
    for xr, ts in by.items():
        ts = sorted(set(ts), key=lambda t: t[1])
        if len(ts) < 3:
            continue
        gaps = np.diff([t[1] for t in ts])
        step = np.median(gaps)
        groups = [[ts[0]]]
        for a, b in zip(ts, ts[1:]):
            (groups.append([b]) if b[1] - a[1] > 1.5 * step else groups[-1].append(b))
        for g in groups:
            if len(g) < 3:
                continue
            y = np.array([t[1] for t in g])
            v = np.array([t[2] for t in g])
            b, a = np.polyfit(y, v, 1)
            out.append({"x": xr, "ticks": g, "a": a, "b": b, "ytop": y.min(), "ybot": y.max(),
                        "y0": (0 - a) / b, "resid": float(np.abs(a + b * y - v).max())})
    return out


def main():
    for f in (ARTICLE, SUPP):
        if not (SRC / f).exists():
            sys.exit(f"missing sources/{f}: save the open-access PDF there first (see README)")
    dot_rows, bar_rows, axis_rows = [], [], []
    for (pdf, pno), fig in PAGES.items():
        page = fitz.open(str(SRC / pdf))[pno - 1]
        words = page.get_text("words")
        drawings = page.get_drawings()
        axes = axes_of(page, TICK_LABELS.get((pdf, pno)))
        # panel letters: single bold-size lower-case letters; the nearest one above-left of the axis
        letters = [w for w in words if re.fullmatch(r"[a-l]", w[4]) and (w[3] - w[1]) > 9]
        for ax in axes:
            cand = [w for w in letters if w[1] < ax["ytop"] and 0 <= ax["x"] - w[0] < 70
                    and ax["ytop"] - w[3] < 70]
            ax["panel"] = min(cand, key=lambda w: (ax["ytop"] - w[3]) + abs(ax["x"] - w[0]))[4] if cand else ""
        axes.sort(key=lambda ax: (round(ax["ytop"] / 50), ax["x"]))
        # filled rectangles: bars stand on an axis' 0 line; the others (small, same colours) are legend keys
        rects = [(d["rect"], rgb(d["fill"])) for d in drawings
                 if d["type"] in ("f", "fs") and d.get("fill") and rgb(d["fill"]) != (1.0, 1.0, 1.0)
                 and ([it[0] for it in d["items"]] == ["re"]          # a bar or a legend key
                      or ([it[0] for it in d["items"]] == ["l", "l"] and d["rect"].height == 0))]   # a bar of height 0
        bars, keys = [], []
        for r, fill in rects:
            on = [ax for ax in axes if abs(r.y1 - ax["y0"]) < 0.6 and r.x0 > ax["x"] and ax["ytop"] - 30 < r.y0]
            if on and r.width > 4 and (r.height > 0 or r.width < 30):
                ax = min(on, key=lambda ax: r.x0 - ax["x"])
                bars.append({"rect": r, "fill": fill, "axis": ax})
            elif 3 < r.width < 12 and 3 < r.height < 12:
                keys.append((r, fill))
        legend = {}
        for r, fill in keys:
            line = sorted([w for w in words if abs((w[1] + w[3]) / 2 - (r.y0 + r.y1) / 2) < 3 and 0 < w[0] - r.x1 < 80],
                          key=lambda w: w[0])
            text, last = [], r.x1
            for w in line:
                if w[0] - last > (15 if not text else 8):
                    break
                text.append(w[4])
                last = w[2]
            if text:
                legend.setdefault(fill, " ".join(text))
        # error bars: vertical line segments
        vsegs = []
        for d in drawings:
            if d["type"] == "s":
                for it in d["items"]:
                    if it[0] == "l" and abs(it[1].x - it[2].x) < 1e-3 and abs(it[1].y - it[2].y) > 0.02:
                        vsegs.append((it[1].x, min(it[1].y, it[2].y), max(it[1].y, it[2].y)))
        dots = [((d["rect"].x0 + d["rect"].x1) / 2, (d["rect"].y0 + d["rect"].y1) / 2) for d in drawings
                if d["type"] == "fs" and d["rect"].width < 2 and rgb(d["fill"]) == DOT_FILL]
        # bar groups (bars side by side) and their category labels under the axis
        for ax in axes:
            bs = sorted([b for b in bars if b["axis"] is ax], key=lambda b: b["rect"].x0)
            groups = []
            for b in bs:
                if groups and abs(b["rect"].x0 - groups[-1][-1]["rect"].x1) < 0.6:
                    groups[-1].append(b)
                else:
                    groups.append([b])
            labs = [w for w in words if NUM.fullmatch(w[4]) and 0 < w[1] - ax["y0"] < 14 and (w[3] - w[1]) < 12]
            for gi, g in enumerate(groups, 1):
                x0, x1 = g[0]["rect"].x0, g[-1]["rect"].x1
                lab = [w[4] for w in labs if x0 <= (w[0] + w[2]) / 2 <= x1]
                if (pdf, pno) in CATEGORIES:
                    lab = [CATEGORIES[(pdf, pno)][gi - 1]]
                for j, b in enumerate(g):
                    b["category"] = lab[0] if lab else f"group {gi} (label not printed)"
                    if (pdf, pno) in SERIES:
                        b["series"] = SERIES[(pdf, pno)][j]
                    b["group"] = gi
            for bi, b in enumerate(bs, 1):
                b["bar"] = bi
        for k, ax in enumerate(axes):
            print(f"{fig} p{pno} panel {ax['panel'] or '-'}: {len(ax['ticks'])} ticks, value = {ax['a']:.6f} + "
                  f"{ax['b']:.8f} * y, largest tick residual {ax['resid']:.2e}")
            for t in ax["ticks"]:
                axis_rows.append({"figure": fig, "pdf": pdf, "page": pno, "panel": ax["panel"],
                                  "tick_y_pt": f"{t[1]:.4f}", "tick_label": t[3]})
        assigned = defaultdict(list)
        lost = 0
        for i, (x, y) in enumerate(dots):
            c = [b for b in bars if b["rect"].x0 - 0.3 <= x <= b["rect"].x1 + 0.3
                 and b["axis"]["ytop"] - 40 <= y <= b["axis"]["y0"] + 8]
            if len(c) != 1:
                lost += 1
                continue
            assigned[id(c[0])].append((x, y))
        if lost:
            print(f"  {fig}: {lost} dots not assigned to exactly one bar")
        for b in sorted(bars, key=lambda b: (axes.index(b["axis"]), b["bar"])):
            ax = b["axis"]
            val = lambda yy: ax["a"] + ax["b"] * yy
            pts = assigned.get(id(b), [])
            xc = (b["rect"].x0 + b["rect"].x1) / 2
            eb = [s for s in vsegs if abs(s[0] - xc) < 0.05 and s[1] >= ax["ytop"] - 25 and s[2] <= ax["y0"] + 0.5]
            eb = min(eb, key=lambda s: abs((s[1] + s[2]) / 2 - b["rect"].y0)) if eb else None
            series = b.get("series") or legend.get(b["fill"], "")
            common = {"figure": fig, "panel": ax["panel"], "series": series, "category": b["category"],
                      "bar": b["bar"]}
            bar_rows.append({**common, "pdf": pdf, "page": pno, "n_dots": len(pts),
                             "bar_x0_pt": f"{b['rect'].x0:.3f}", "bar_x1_pt": f"{b['rect'].x1:.3f}",
                             "bar_top_pt": f"{b['rect'].y0:.4f}", "baseline_pt": f"{b['rect'].y1:.4f}",
                             "height": f"{val(b['rect'].y0):.6g}",
                             "errbar_low": f"{val(eb[2]):.6g}" if eb else "",
                             "errbar_high": f"{val(eb[1]):.6g}" if eb else "",
                             "errbar_low_pt": f"{eb[2]:.4f}" if eb else "", "errbar_high_pt": f"{eb[1]:.4f}" if eb else "",
                             "axis_a": repr(float(ax["a"])), "axis_b": repr(float(ax["b"]))})
            for j, (x, y) in enumerate(pts, 1):
                dot_rows.append({**common, "dot": j, "x_pt": f"{x:.4f}", "y_pt": f"{y:.4f}", "value": repr(float(val(y)))})
    for path, rows in ((OUT, dot_rows), (BARS, bar_rows), (AXES, axis_rows)):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    print(f"wrote {OUT.name}: {len(dot_rows)} dots on {len(bar_rows)} bars of {len(PAGES)} figures; "
          f"wrote {BARS.name} and {AXES.name}")


if __name__ == "__main__":
    main()
