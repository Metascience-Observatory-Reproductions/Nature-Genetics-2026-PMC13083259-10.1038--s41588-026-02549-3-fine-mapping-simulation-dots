"""Consistency checks on the dots, bars and error bars read from the two PDFs (no generator needed for
1-4 and 7; 5 and 6 use the same NumPy port of R's generator as replay.py).

Run:  python checks.py     (after python extract_figure_points.py has written the CSV files)
"""

import csv
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

import replay

HERE = Path(__file__).resolve().parent
dots = defaultdict(list)
for r in csv.DictReader(open(replay.DOTS, encoding="utf-8")):
    dots[(r["figure"], r["panel"], r["bar"])].append(r)
bars = list(csv.DictReader(open(replay.BARS, encoding="utf-8")))
recipe = {(f, p, s): (k, sc, sg, oth) for f, p, s, k, sc, sg, oth in replay.RECIPE}
key = lambda b: (b["figure"], b["panel"], b["series"])
name = lambda b: f"{b['figure']} {b['panel']} {b['series'] or '(one series)'} {b['category']}".replace("  ", " ")


def ypt(b):
    return np.array([float(d["y_pt"]) for d in dots[(b["figure"], b["panel"], b["bar"])]])


def val(b):
    return np.array([float(d["value"]) for d in dots[(b["figure"], b["panel"], b["bar"])]])


print(f"{len(bars)} bars with {sum(len(v) for v in dots.values())} dots in "
      f"{len({b['figure'] for b in bars})} figures; {len(replay.RECIPE)} series ({sum(key(b) in recipe for b in bars)} bars) "
      f"follow the recipe in replay.py\n")

# 1. Bar heights and error bars are the mean and SD of all plotted dots, not of the leading values only
cmp = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
hidden = defaultdict(list)       # generated values above the axis, not drawn (from replay.py)
for r in cmp:
    if r["role"].startswith("not drawn"):
        hidden[(r["figure"], r["panel"], r["bar"])].append(float(r["generated"]))
d_mean, d_sd, d_mean_lead, d_sd_lead, special = [], [], [], [], []
for b in bars:
    v = val(b)
    if len(v) < 2 or not b["errbar_low"]:
        continue
    unit = abs(float(b["axis_b"]))
    half = (float(b["errbar_high"]) - float(b["errbar_low"])) / 2
    h = hidden.get((b["figure"], b["panel"], b["bar"]), [])
    if h:
        special.append((name(b), len(v), len(h), abs(float(b["height"]) - v.mean()) / unit,
                        abs(float(b["height"]) - np.r_[v, h].mean()) / unit,
                        abs(half - v.std(ddof=1)) / unit, abs(half - np.r_[v, h].std(ddof=1)) / unit))
        v = np.r_[v, h]
    d_mean.append(abs(float(b["height"]) - v.mean()) / unit)
    d_sd.append(abs(half - v.std(ddof=1)) / unit)
    if key(b) in recipe and b["category"] not in recipe[key(b)][3]:
        k = recipe[key(b)][0]
        d_mean_lead.append(abs(float(b["height"]) - v[:k].mean()) / unit)
        d_sd_lead.append(abs(half - v[:k].std(ddof=1)) / unit)
print(f"1. Bars: over the {len(d_mean)} bars with an error bar, the bar height is the mean of the bar's 100 values "
      f"to within {max(d_mean):.4f} pt and the half-length of the error bar is their SD to within {max(d_sd):.4f} pt. "
      f"For the {len(d_mean_lead)} bars of the recipe, the mean of the leading values alone misses the bar height by up to "
      f"{max(d_mean_lead):.3f} pt (median {np.median(d_mean_lead):.3f}) and their SD misses the error bar by up to "
      f"{max(d_sd_lead):.3f} pt (median {np.median(d_sd_lead):.3f}).")
for t in special:
    print(f"   {t[0]}: {t[1]} dots drawn and {t[2]} generated values above the axis (not drawn). The bar height is "
          f"{t[3]:.3f} pt from the mean of the drawn dots and {t[4]:.4f} pt from the mean of all {t[1] + t[2]} values; the "
          f"error bar is {t[5]:.3f} pt from the SD of the drawn dots and {t[6]:.4f} pt from the SD of all {t[1] + t[2]}.")

# 2. The leading k values set the mean and SD of the generated dots: fitted location and scale
loc, scl = defaultdict(list), defaultdict(list)
z_all = replay.rnorm_std(replay.r_set_seed(100), 2000)
for b in bars:
    if key(b) not in recipe or b["category"] in recipe[key(b)][3]:
        continue
    k, sc, sg, _ = recipe[key(b)]
    v = val(b)
    if v[:k].std(ddof=1) == 0:
        continue
    pos = [int(r["stream_position"]) for r in cmp if (r["figure"], r["panel"], r["bar"]) == (b["figure"], b["panel"], b["bar"])
           and r["role"] == "generated"]
    zz = z_all[pos]
    A = np.c_[np.ones(len(zz)), zz]
    a_fit, b_fit = np.linalg.lstsq(A, v[k:k + len(zz)], rcond=None)[0]
    loc[sc].append(abs(a_fit - v[:k].mean()) / abs(float(b["axis_b"])))
    scl[sc].append(abs(b_fit) / v[:k].std(ddof=1))
for sc in sorted(loc):
    print(f"2. Fitting dots = a + b * draw to each bar's generated dots (scale {sc} series, {len(loc[sc])} bars): a equals "
          f"the mean of the bar's leading values to within {max(loc[sc]):.4f} pt, and |b| / SD(leading values) is "
          f"{min(scl[sc]):.4f}-{max(scl[sc]):.4f}.")

# 3. Bars side by side that use the same draws: their generated dots move together exactly
pos_of = defaultdict(list)
for r in cmp:
    if r["role"] == "generated":
        pos_of[(r["figure"], r["panel"], r["bar"])].append(int(r["stream_position"]))
rs = []
for b1, b2 in combinations([b for b in bars if (b["figure"], b["panel"], b["bar"]) in pos_of], 2):
    p1, p2 = pos_of[(b1["figure"], b1["panel"], b1["bar"])], pos_of[(b2["figure"], b2["panel"], b2["bar"])]
    if (b1["figure"], b1["panel"], b1["category"]) == (b2["figure"], b2["panel"], b2["category"]) and p1 == p2:
        k1, k2 = recipe[key(b1)][0], recipe[key(b2)][0]
        rs.append(np.corrcoef(val(b1)[k1:k1 + len(p1)], val(b2)[k2:k2 + len(p2)])[0, 1])
print(f"3. {len(rs)} pairs of bars side by side (same panel and category) use the same draws; their generated dots "
      f"correlate with |r| >= {min(abs(r) for r in rs):.6f}" + (f" ({sum(r < 0 for r in rs)} of them negatively, mirrored series)." if any(r < 0 for r in rs) else "."))

# 4. Several bars plot the same 100 dots in the same order
same = []
for b1, b2 in combinations(bars, 2):
    v1, v2 = val(b1), val(b2)
    if len(v1) == len(v2) > 0 and v1.std() > 0 and np.abs(v1 - v2).max() < 1e-4 * max(1, abs(v1).max()):
        same.append((name(b1), name(b2)))
print(f"4. Bars that plot the same dots in the same order (|difference| < 1e-4 of the scale): {len(same)} pairs:")
for a, b in same:
    print(f"     {a}  =  {b}")

# 5. Bars not reproduced: best fit of the recipe with any k (1-15), scale (1, 1.3), sign and stream start (0-1499)
others = [b for b in bars if key(b) not in recipe or b["category"] in recipe[key(b)][3]]
print(f"5. The {len(others)} bars not in the recipe, tried with every k = 1-15, scale 1 or 1.3, sign +/- and start "
      f"0-1499 of the set.seed(100) stream (dots within {replay.TOL_PT} pt):")
win = np.lib.stride_tricks.sliding_window_view
best_all = []
for b in others:
    y = ypt(b)
    if y.std() == 0:
        continue
    best = (0, 0)
    for k in range(2, 16):
        m, s = y[:k].mean(), y[:k].std(ddof=1)
        n = len(y) - k
        W = win(z_all[:1500 + n], n)[:1500]
        for sc in (1.0, 1.3):
            for sg in (1, -1):
                hit = (np.abs(m - sg * sc * s * W - y[k:]) <= replay.TOL_PT).sum(axis=1).max()  # y axis points down
                best = max(best, (int(hit), n))
    best_all.append((best[0], name(b), len(np.unique(np.round(val(b), 6))), len(y)))
print(f"     best: {max(t[0] for t in best_all)} dots of a bar (median {int(np.median([t[0] for t in best_all]))}); "
      f"the reproduced bars match all 87-97 generated dots with this tolerance (replay.py).")
grp = defaultdict(list)
for t in best_all:
    grp[t[1].rsplit(" ", 1)[0]].append(t)
for g, ts in sorted(grp.items()):
    print(f"     {g:48s} {len(ts)} bar{"s" if len(ts) != 1 else ""}: best {max(t[0] for t in ts)} dots; {min(t[2] for t in ts)}-{max(t[2] for t in ts)} "
          f"distinct values among 100 dots")

# 6. Distinct values: the dots of the bars not reproduced repeat values; the generated dots do not
dist_rep = [len(np.unique(np.round(val(b)[recipe[key(b)][0]:], 6))) / (len(val(b)) - recipe[key(b)][0])
            for b in bars if key(b) in recipe and b["category"] not in recipe[key(b)][3] and val(b).std() > 0]
print(f"6. Distinct values: in the reproduced bars, {100 * min(dist_rep):.0f}-{100 * max(dist_rep):.0f}% of the generated "
      f"dots are distinct; in the {len(best_all)} bars not reproduced, {min(t[2] for t in best_all)}-"
      f"{max(t[2] for t in best_all)} of 100 dots are distinct.")

# 7. Values the generator makes that are not drawn; bars of height 0
for r in [r for r in cmp if r["role"].startswith("not drawn")]:
    drawn = max(float(x["published"]) for x in cmp if (x["figure"], x["panel"]) == (r["figure"], r["panel"]) and x["published"])
    print(f"7. Not drawn: {r['figure']} {r['panel']} {r['category']}, draw {r['stream_position']}: generated "
          f"{float(r['generated']):.4f}; the highest dot drawn in the panel is {drawn:.4f}.")
zero = [b for b in bars if val(b).std() == 0 and len(val(b))]
print(f"   Bars of height 0: {', '.join(name(b) for b in zero)}: all {sum(len(val(b)) for b in zero)} dots lie at "
      f"{max(abs(val(b)).max() for b in zero):.1e}, i.e. 0.")

# 8. The text's percentages, recomputed from the bar heights of Fig. 3
H = {(b["figure"], b["panel"], b["series"], b["category"]): float(b["height"]) for b in bars}
print("8. Fig. 3 bar heights: GWFM over GWAS loci-based, and SBayesRC over SuSiE-inf (percent more power):")
for p, s1, s2 in (("a", "GWFM", "GWAS loci-based"), ("b", "GWFM", "GWAS loci-based"), ("c", "GWFM", "GWAS loci-based"),
                  ("d", "SBayesRC", "SuSiE-inf"), ("e", "SBayesRC", "SuSiE-inf"), ("f", "SBayesRC", "SuSiE-inf")):
    print(f"     Fig. 3{p}: " + ", ".join(f"alpha {c}: {100 * (H[('Fig. 3', p, s1, c)] / H[('Fig. 3', p, s2, c)] - 1):.1f}%"
                                         for c in ("0.80", "0.90", "0.95")))

# 9. Power values on a 0.0001 grid: the leading values and the bars not reproduced are; the generated dots are not
POWER = [("Fig. 3", p) for p in "abcdef"] + [("Supplementary Fig. 2", p) for p in "adg"] + \
        [("Supplementary Fig. 3", "a"), ("Supplementary Fig. 7", "a"), ("Supplementary Fig. 7", "b"),
         ("Supplementary Fig. 7", "c"), ("Supplementary Fig. 35", "a"), ("Supplementary Fig. 20", "")]
GRID, NEAR = 1e-4, 0.003      # grid step (axis units) and closeness on the page (pt)
cnt = {"leading": [0, 0], "generated": [0, 0], "not reproduced": [0, 0]}
spacing = []
for b in bars:
    v = val(b)
    if (b["figure"], b["panel"]) not in POWER or len(v) == 0 or v.std() == 0:
        continue
    unit = abs(float(b["axis_b"]))
    spacing.append(GRID / unit)
    off = np.abs(v / GRID - np.round(v / GRID)) * GRID / unit          # distance to the grid, in pt
    if key(b) in recipe and b["category"] not in recipe[key(b)][3]:
        k = recipe[key(b)][0]
        parts = (("leading", off[:k]), ("generated", off[k:]))
    else:
        parts = (("not reproduced", off),)
    for p, o in parts:
        cnt[p][0] += int((o <= NEAR).sum())
        cnt[p][1] += len(o)
print(f"9. Power panels ({len(POWER)} panels; a step of {GRID} is {min(spacing):.3f}-{max(spacing):.3f} pt on the page): "
      f"dots within {NEAR} pt of a multiple of {GRID}: leading values {cnt['leading'][0]} of {cnt['leading'][1]}, "
      f"bars not reproduced {cnt['not reproduced'][0]} of {cnt['not reproduced'][1]}, generated dots "
      f"{cnt['generated'][0]} of {cnt['generated'][1]} (by chance about {2 * NEAR / np.median(spacing):.0%}).")

# 10. Earlier version: medRxiv v1 (10.1101/2024.07.18.24310667v1, PMC11275676.1), Figure 3a-c on page 32 shows
#     SBayesRC vs SuSiE-inf power as bars with error bars and no dots. Runs only if the PDF is in sources/earlier/.
PRE = Path(__file__).resolve().parent / "sources" / "earlier" / "PMC11275676.1.pdf"
if PRE.exists():
    import re
    import fitz
    pg = fitz.open(PRE)[31]
    drw = pg.get_drawings()
    labels = [(float(s["text"]), (s["bbox"][1] + s["bbox"][3]) / 2, s["bbox"][0])
              for blk in pg.get_text("dict")["blocks"] for ln in blk.get("lines", []) if ln["dir"] == (0.0, -1.0)
              for s in ln["spans"] if re.fullmatch(r"0\.\d\d", s["text"])]
    dot_fills = sum(1 for x in drw if x.get("fill") and x["rect"].width < 2 and x["rect"].height < 2 and x["rect"].y1 < 205)
    print(f"10. medRxiv v1 Figure 3a-c (page 32): {dot_fills} small filled marks over the bars; bar +/- error bar vs published Fig. 3d-f:")
    for pre_p, pub_p, (x0, x1) in (("a", "d", (60, 230)), ("b", "e", (230, 380)), ("c", "f", (380, 560))):
        lab = [(v, y) for v, y, x in labels if x0 < x < x1]
        A = np.polyfit([y for v, y in lab], [v for v, y in lab], 1)
        rects = sorted([x for x in drw if x.get("fill") and x["rect"].width > 10 and x["rect"].height > 1
                        and 90 < x["rect"].y0 < 205 and x0 < x["rect"].x0 < x1], key=lambda x: x["rect"].x0)
        vert = [(it[1].x, min(it[1].y, it[2].y), max(it[1].y, it[2].y)) for x in drw if x.get("fill") is None
                and len(x["items"]) == 1 and x["items"][0][0] == "l" for it in x["items"]
                if abs(it[1].x - it[2].x) < 0.01 and abs(it[1].y - it[2].y) > 0.3 and 90 < min(it[1].y, it[2].y) < 200
                and x0 < it[1].x < x1]
        out = []
        for i, r in enumerate(rects):
            cx = (r["rect"].x0 + r["rect"].x1) / 2
            e = [v for v in vert if abs(v[0] - cx) < 0.5][0]
            meth = "SBayesRC" if r["fill"][0] > 0.9 else "SuSiE-inf"
            cat = ("0.80", "0.90", "0.95")[i // 2]
            pub = [b for b in bars if (b["figure"], b["panel"], b["series"], b["category"]) == ("Fig. 3", pub_p, meth, cat)][0]
            out.append(f"{meth} {cat}: {np.polyval(A, r['rect'].y0):.4f} +/- {(np.polyval(A, e[1]) - np.polyval(A, e[2])) / 2:.4f}"
                       f" (published {float(pub['height']):.4f} +/- {(float(pub['errbar_high']) - float(pub['errbar_low'])) / 2:.4f})")
        print(f"     v1 Fig. 3{pre_p} / published Fig. 3{pub_p}: " + "; ".join(out))
else:
    print("10. (medRxiv v1 PDF not in sources/earlier/: skipped)")
