"""Draw, for every figure with reproduced dots, which dots the generator reproduces.

The article and its Supplementary Information are under CC BY-NC-ND 4.0, which does not allow
sharing adapted versions of the figures. So the committed images do not contain the published
figures: each is a replot of what extract_figure_points.py read from the PDF (bars, error bars,
y-axis ticks and every dot, at their positions on the page, in PDF points). Left: that replot as
read; right: the same with
  - a red ring around every dot that replay.py reproduces,
  - a black + at the generated value (at the dot's own x position; y from the same axis calibration),
  - a grey ring around every other dot (the leading values of each bar, and the bars not reproduced),
  - a small label over each reproduced bar: the stream positions of its draws.

Writes overlays/figure_<N>_overlay.png. With --local, the same markers are drawn on the rendered PDF
page instead, written to sources/overlays_local/ (not committed; for checking the replot against
the published figure). Needs PyMuPDF (for --local), NumPy and matplotlib. Run replay.py first: it
writes compare.csv and blocks.csv.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
NAME = "Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots"
ZOOM = 6                       # pixels per PDF point
FILES = {"Fig. 3": "figure_3", "Supplementary Fig. 2": "figure_S2", "Supplementary Fig. 3": "figure_S3",
         "Supplementary Fig. 6": "figure_S6", "Supplementary Fig. 7": "figure_S7", "Supplementary Fig. 9": "figure_S9",
         "Supplementary Fig. 12": "figure_S12", "Supplementary Fig. 35": "figure_S35"}
PDFS = {"Fig. 3": ("10.1038--s41588-026-02549-3.pdf", 5)}   # the others are in the Supplementary Information
SUPP_PAGES = {"Supplementary Fig. 2": 4, "Supplementary Fig. 3": 5, "Supplementary Fig. 6": 8,
              "Supplementary Fig. 7": 9, "Supplementary Fig. 9": 11, "Supplementary Fig. 12": 14,
              "Supplementary Fig. 35": 37}


def main(local=False):
    out_dir = HERE / "sources" / "overlays_local" if local else HERE / "overlays"
    out_dir.mkdir(parents=True, exist_ok=True)
    bars = list(csv.DictReader(open(HERE / "bars.csv", encoding="utf-8")))
    axes = list(csv.DictReader(open(HERE / "axes.csv", encoding="utf-8")))
    cmp = {(r["figure"], r["panel"], r["bar"], r["dot"]): r for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))
           if r["dot"]}
    blocks = {(r["figure"], r["panel"], r["bar"]): r for r in csv.DictReader(open(HERE / "blocks.csv", encoding="utf-8"))}
    dots = defaultdict(list)
    for r in csv.DictReader(open(HERE / f"{NAME}.csv", encoding="utf-8")):
        dots[r["figure"]].append(r)
    calib = {(b["figure"], b["panel"], b["bar"]): (float(b["axis_a"]), float(b["axis_b"])) for b in bars}

    for fig, fname in FILES.items():
        fb = [b for b in bars if b["figure"] == fig]
        fd = dots[fig]
        rep, other, gen = [], [], []
        worst = 0.0
        for d in fd:
            x, y = float(d["x_pt"]), float(d["y_pt"])
            c = cmp.get((fig, d["panel"], d["bar"], d["dot"]))
            if c and c["role"] == "generated":
                a, b = calib[(fig, d["panel"], d["bar"])]
                rep.append((x, y))
                gen.append((x, (float(c["generated"]) - a) / b))
                worst = max(worst, abs(float(c["published"]) - float(c["generated"])) / abs(b))
            else:
                other.append((x, y))
        rep, other, gen = np.array(rep), np.array(other), np.array(gen)
        allx = [float(b["bar_x0_pt"]) for b in fb] + [float(b["bar_x1_pt"]) for b in fb]
        ally = [float(d["y_pt"]) for d in fd] + [float(b["baseline_pt"]) for b in fb] + \
               [float(t["tick_y_pt"]) for t in axes if t["figure"] == fig and t["panel"] in {b["panel"] for b in fb}]
        x0, x1 = min(allx) - 30, max(allx) + 12
        y0, y1 = min(ally) - 16, max(ally) + 14
        if x1 - x0 < 330:                       # narrow figures: room for the titles and the legend
            x1 = x0 + 330

        w_in, h_in = (x1 - x0) / 72, (y1 - y0) / 72
        f_, (axl, axr) = plt.subplots(1, 2, figsize=(2 * w_in + 0.2, h_in + 0.75), dpi=ZOOM * 72)
        for ax in (axl, axr):
            if local:
                import fitz
                pdf, pno = PDFS.get(fig, ("41588_2026_2549_MOESM1_ESM.pdf", SUPP_PAGES.get(fig)))
                page = fitz.open(str(HERE / "sources" / pdf))[pno - 1]
                pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=fitz.Rect(x0, y0, x1, y1))
                img = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3]
                ax.imshow(img, extent=[x0, x1, y1, y0], interpolation="lanczos")
            else:
                for b in fb:                    # bars and error bars, as read from the PDF
                    bx0, bx1 = float(b["bar_x0_pt"]), float(b["bar_x1_pt"])
                    top, base = float(b["bar_top_pt"]), float(b["baseline_pt"])
                    ax.add_patch(Rectangle((bx0, top), bx1 - bx0, base - top, facecolor="0.93", edgecolor="0.55", lw=0.3))
                    if b["errbar_low_pt"]:
                        xc = (bx0 + bx1) / 2
                        lo, hi = float(b["errbar_low_pt"]), float(b["errbar_high_pt"])
                        ax.plot([xc, xc], [lo, hi], color="0.2", lw=0.35)
                        for yy in (lo, hi):
                            ax.plot([xc - 1.2, xc + 1.2], [yy, yy], color="0.2", lw=0.35)
                panels = defaultdict(list)
                for b in fb:
                    panels[b["panel"]].append(b)
                for p, pb in panels.items():
                    xl = min(float(b["bar_x0_pt"]) for b in pb) - 3
                    for t in axes:
                        if (t["figure"], t["panel"]) == (fig, p):
                            ty = float(t["tick_y_pt"])
                            ax.plot([xl - 1.5, xl], [ty, ty], color="0.3", lw=0.3)
                            ax.text(xl - 2, ty, t["tick_label"], ha="right", va="center", fontsize=3.2, color="0.3")
                    ticks = [float(t["tick_y_pt"]) for t in axes if (t["figure"], t["panel"]) == (fig, p)]
                    ax.plot([xl, xl], [min(ticks), max(ticks)], color="0.3", lw=0.3)
                    if p:
                        ax.text(xl - 22, min(ticks) - 6, p, fontsize=6, fontweight="bold", va="bottom")
                    for b in pb:
                        ax.text((float(b["bar_x0_pt"]) + float(b["bar_x1_pt"])) / 2, float(b["baseline_pt"]) + 2,
                                b["category"].split(" (")[0], ha="center", va="top", fontsize=2.6, color="0.3",
                                rotation=90 if len(b["category"]) > 5 else 0)
                ax.scatter(np.r_[rep[:, 0], other[:, 0]] if len(other) else rep[:, 0],
                           np.r_[rep[:, 1], other[:, 1]] if len(other) else rep[:, 1],
                           s=0.25, color="#33739f", linewidths=0)
            ax.set_xlim(x0, x1)
            ax.set_ylim(y1, y0)
            ax.set_aspect("equal")
            ax.axis("off")
        what = "page of the PDF" if local else "replot of the positions read from the PDF"
        axl.set_title(f"{fig}\n({what})", fontsize=6)
        axr.set_title(f"{fig}: {len(rep):,} of {len(fd):,} dots reproduced\nby R set.seed(100); rnorm()", fontsize=6)
        if len(other):
            axr.scatter(other[:, 0], other[:, 1], s=1.6, facecolors="none", edgecolors="0.6", linewidths=0.15)
        axr.scatter(rep[:, 0], rep[:, 1], s=1.6, facecolors="none", edgecolors="#d62728", linewidths=0.18)
        axr.scatter(gen[:, 0], gen[:, 1], s=0.5, marker="+", color="black", linewidths=0.12)
        for b in fb:                            # stream positions over each reproduced bar
            bl = blocks.get((fig, b["panel"], b["bar"]))
            if not bl:
                continue
            ys = [float(d["y_pt"]) for d in fd if (d["panel"], d["bar"]) == (b["panel"], b["bar"])]
            label = (f"draws {bl['first_draw']}-{bl['last_draw']}" if bl["first_draw"] != "" else "sd 0, no draws")
            if bl["note"].startswith("draws consumed"):
                label = f"draws {bl['first_draw']}-{bl['last_draw']} used,\nother dots plotted"
            axr.text((float(b["bar_x0_pt"]) + float(b["bar_x1_pt"])) / 2, min(ys) - 1.5, label, ha="center", va="bottom",
                     fontsize=1.9, color="#d62728", rotation=90)
        handles = [Line2D([], [], ls="", marker="o", mfc="none", mec="#d62728", ms=3, label="published dot, reproduced"),
                   Line2D([], [], ls="", marker="+", color="black", ms=3, label="generated value"),
                   Line2D([], [], ls="", marker="o", mfc="none", mec="0.6", ms=3,
                          label="published dot, not reproduced (leading values; other bars)")]
        f_.legend(handles=handles, loc="lower center", ncol=3, fontsize=4.5, frameon=False, bbox_to_anchor=(0.5, 0.02))
        f_.text(0.5, 0.005, f"largest |published - generated| in this figure: {worst:.4f} pt on the page",
                ha="center", va="bottom", fontsize=4, color="0.3")
        f_.subplots_adjust(left=0.005, right=0.995, top=1 - 0.4 / (h_in + 0.75), bottom=0.5 / (h_in + 0.75), wspace=0.02)
        f_.savefig(out_dir / f"{fname}_overlay.png")
        plt.close(f_)
    print("wrote", ", ".join(sorted(p.name for p in out_dir.glob("figure_*_overlay.png"))), "in", out_dir.relative_to(HERE))


if __name__ == "__main__":
    main(local="--local" in sys.argv)
