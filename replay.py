"""Regenerate the plotted dots of the bar charts of Wu et al. 2026 (Nature Genetics) from R's set.seed(100).

Paper: "Genome-wide fine-mapping improves identification of causal variants", Nature Genetics 58(4),
940-951 (2026). https://doi.org/10.1038/s41588-026-02549-3

Every bar of these charts has 100 small dots over it. For the series listed in RECIPE below, the
first k dots of a bar (k = 10, 9 or 3) are values that the generator does not produce, and the
remaining 100 - k dots equal, in the order the PDF draws them,

    rnorm(100 - k, mean(first k dots), scale * sd(first k dots))      (sign +1), or
    mean(first k dots) - (that draw - mean(first k dots))             (sign -1: a mirror image,
                                                                       e.g. 1 - FDR plotted as TDR)

with set.seed(100) once at the start of each series and the bars of the series taken left to right,
so that the draws of one bar follow directly on those of the previous bar. A bar whose first k dots
are all equal (sd 0, the bars of height 0) consumes no draws: R's rnorm() returns the mean without
drawing when sd = 0.

R's generator is implemented here from its documented algorithm (set.seed scrambling, Mersenne
Twister, two uniforms per normal, Wichura's AS241 inverse normal); `Rscript replay.R` gives the same
numbers from R itself. The dots are read from the PDFs by extract_figure_points.py into
<name>.csv; a dot counts as reproduced when it lies within TOL_PT = 0.02 pt (on the page) of the
generated value. Generated values above the top of the y axis are not drawn in the published figure
(R clips points outside the plot region); they are listed in compare.csv as "not drawn".

Run:  python replay.py      (needs only numpy; writes compare.csv and blocks.csv; exits non-zero on
                             any mismatch)
"""

import csv
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NAME = "Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots"
DOTS, BARS, AXES = HERE / f"{NAME}.csv", HERE / "bars.csv", HERE / "axes.csv"
SEED = 100
TOL_PT = 0.02           # tolerance on the page, in points (1 pt = 1/72 inch)

# figure, panel, series (legend text), k = leading dots not generated, scale of the sd, sign,
# categories whose plotted dots are other values although the draws for them are consumed
RECIPE = [
    ("Fig. 3", "a", "GWAS loci-based", 10, 1.0, 1, ()),
    ("Fig. 3", "b", "GWFM", 10, 1.0, 1, ()),
    ("Fig. 3", "b", "GWAS loci-based", 10, 1.0, 1, ()),
    ("Fig. 3", "c", "GWFM", 10, 1.0, 1, ()),
    ("Fig. 3", "c", "GWAS loci-based", 3, 1.0, 1, ()),
    ("Fig. 3", "e", "SBayesRC", 10, 1.0, 1, ()),
    ("Fig. 3", "e", "SuSiE-inf", 10, 1.0, 1, ()),
    ("Fig. 3", "f", "SBayesRC", 10, 1.0, 1, ()),
    ("Fig. 3", "f", "SuSiE-inf", 10, 1.0, 1, ()),
    ("Fig. 3", "f", "Polyfun + SuSiE", 10, 1.0, 1, ()),
    ("Supplementary Fig. 2", "a", "", 9, 1.0, 1, ("0.7",)),
    ("Supplementary Fig. 2", "b", "", 9, 1.0, 1, ("0.7",)),
    ("Supplementary Fig. 2", "c", "", 9, 1.0, 1, ()),
    ("Supplementary Fig. 2", "d", "", 10, 1.0, 1, ()),
    ("Supplementary Fig. 2", "e", "", 10, 1.0, 1, ()),
    ("Supplementary Fig. 2", "f", "", 10, 1.0, 1, ()),
    ("Supplementary Fig. 2", "g", "", 10, 1.0, 1, ()),
    ("Supplementary Fig. 2", "h", "", 10, 1.0, 1, ()),
    ("Supplementary Fig. 2", "i", "", 10, 1.0, 1, ()),
    ("Supplementary Fig. 3", "a", "r2 = 0.3", 10, 1.0, 1, ()),
    ("Supplementary Fig. 3", "a", "r2 = 0.5", 10, 1.0, 1, ()),
    ("Supplementary Fig. 3", "a", "r2 = 0.7", 10, 1.0, 1, ()),
    ("Supplementary Fig. 6", "b", "SBayesRC", 10, 1.0, -1, ()),
    ("Supplementary Fig. 6", "b", "SuSiE\u2212inf", 10, 1.0, -1, ()),
    ("Supplementary Fig. 6", "c", "SBayesRC", 10, 1.0, -1, ()),
    ("Supplementary Fig. 6", "c", "SuSiE\u2212inf", 10, 1.0, -1, ()),
    ("Supplementary Fig. 7", "a", "SBayesRC", 10, 1.0, 1, ()),
    ("Supplementary Fig. 7", "a", "SuSiE\u2212inf", 10, 1.0, 1, ()),
    ("Supplementary Fig. 7", "b", "SBayesRC", 10, 1.0, 1, ()),
    ("Supplementary Fig. 7", "b", "SuSiE\u2212inf", 10, 1.0, 1, ()),
    ("Supplementary Fig. 7", "c", "SBayesRC", 3, 1.0, 1, ()),
    ("Supplementary Fig. 7", "c", "SuSiE\u2212inf", 3, 1.0, 1, ()),
    ("Supplementary Fig. 9", "a", "Without coding annotation", 10, 1.0, 1, ()),
    ("Supplementary Fig. 9", "a", "With coding annotation", 10, 1.0, 1, ()),
    ("Supplementary Fig. 9", "b", "Without coding annotation", 10, 1.0, 1, ()),
    ("Supplementary Fig. 9", "b", "With coding annotation", 10, 1.0, 1, ()),
    ("Supplementary Fig. 12", "", "SBayesRC", 10, 1.0, 1, ()),
    ("Supplementary Fig. 12", "", "SuSiE\u2212inf", 10, 1.0, 1, ()),
    ("Supplementary Fig. 35", "a", "SuSiE\u2212inf (with purity)", 3, 1.3, 1, ()),
    ("Supplementary Fig. 35", "a", "SuSiE\u2212inf (with PEP)", 3, 1.3, 1, ()),
]


# ---------------------------------------------------------------- R's RNG, in NumPy -------
def r_set_seed(seed):
    """R's set.seed(seed) for the default Mersenne-Twister: scramble, then load the state."""
    s = seed & 0xFFFFFFFF
    for _ in range(50):
        s = (69069 * s + 1) & 0xFFFFFFFF
    words = []
    for _ in range(625):
        s = (69069 * s + 1) & 0xFFFFFFFF
        words.append(s)
    key = np.array(words[1:], dtype=np.uint32)   # words[0] is R's dummy[0] (mti), reset to 624
    rs = np.random.RandomState()
    rs.set_state(("MT19937", key, 624, 0, 0.0))
    return rs


def unif_rand(rs, n):
    """n uniforms in (0, 1) as R's unif_rand(): 32-bit word * 2^-32, nudged off 0 and 1."""
    w = rs.randint(0, 2**32, size=n, dtype=np.uint32).astype(np.float64)
    u = w * 2.3283064365386963e-10
    i32 = 2.328306437080797e-10
    return np.where(u <= 0.0, 0.5 * i32, np.where(1.0 - u <= 0.0, 1.0 - 0.5 * i32, u))


def _poly(coefs, x):
    r = 0.0
    for c in reversed(coefs):
        r = r * x + c
    return r


def qnorm(p):
    """Wichura's AS241 (PPND16), as in R's qnorm()."""
    q = p - 0.5
    if abs(q) <= 0.425:
        r = 0.180625 - q * q
        return q * _poly([3.3871328727963666080, 1.3314166789178437745e+2, 1.9715909503065514427e+3,
                          1.3731693765509461125e+4, 4.5921953931549871457e+4, 6.7265770927008700853e+4,
                          3.3430575583588128105e+4, 2.5090809287301226727e+3], r) / \
            _poly([1.0, 4.2313330701600911252e+1, 6.8718700749205790830e+2, 5.3941960214247511077e+3,
                   2.1213794301586595867e+4, 3.9307895800092710610e+4, 2.8729085735721942674e+4,
                   5.2264952788528545610e+3], r)
    r = p if q < 0 else 1.0 - p
    r = np.sqrt(-np.log(r))
    if r <= 5.0:
        r -= 1.6
        val = _poly([1.42343711074968357734, 4.63033784615654529590, 5.76949722146069140550,
                     3.64784832476320460504, 1.27045825245236838258, 2.41780725177450611770e-1,
                     2.27238449892691845833e-2, 7.74545014278341407640e-4], r) / \
            _poly([1.0, 2.05319162663775882187, 1.67638483018380384940, 6.89767334985100004550e-1,
                   1.48103976427480074590e-1, 1.51986665636164571966e-2, 5.47593808499534494600e-4,
                   1.05075007164441684324e-9], r)
    else:
        r -= 5.0
        val = _poly([6.65790464350110377720, 5.46378491116411436990, 1.78482653991729133580,
                     2.96560571828504891230e-1, 2.65321895265761230930e-2, 1.24266094738807843860e-3,
                     2.71155556874348757815e-5, 2.01033439929228813265e-7], r) / \
            _poly([1.0, 5.99832206555887937690e-1, 1.36929880922735805310e-1, 1.48753612908506148525e-2,
                   7.86869131145613259100e-4, 1.84631831751005468180e-5, 1.42151175831644588870e-7,
                   2.04426310338993978564e-15], r)
    return -val if q < 0 else val


def rnorm_std(rs, n):
    """n standard normals as R's default 'Inversion': two uniforms per normal."""
    big = 134217728.0
    out = np.empty(n)
    for k in range(n):
        u1, u2 = unif_rand(rs, 2)
        u = float(int(big * u1)) + u2
        out[k] = qnorm(u / big)
    return out


# ---------------------------------------------------------------- the recipe ---------------
def main():
    dots = defaultdict(list)
    for r in csv.DictReader(open(DOTS, encoding="utf-8")):
        dots[(r["figure"], r["panel"], r["bar"])].append(r)
    bars = list(csv.DictReader(open(BARS, encoding="utf-8")))
    top = defaultdict(float)
    for r in csv.DictReader(open(AXES, encoding="utf-8")):
        top[(r["figure"], r["panel"])] = max(top[(r["figure"], r["panel"])], float(r["tick_label"]))

    out, blocks = [], []
    n_gen = n_ok = n_const = n_hidden = n_other = 0
    per_fig = defaultdict(lambda: [0, 0])
    worst_pt = 0.0
    for fig, panel, series, k, scale, sign, other in RECIPE:
        bs = [b for b in bars if (b["figure"], b["panel"], b["series"]) == (fig, panel, series)]
        assert bs, (fig, panel, series)
        rs = r_set_seed(SEED)                       # set.seed(100) at the start of the series
        pos = 0                                     # stream position (0-based normal draw)
        for b in sorted(bs, key=lambda b: int(b["bar"])):
            ds = dots[(fig, panel, b["bar"])]
            unit = abs(float(b["axis_b"]))          # axis units per point
            tol = TOL_PT * unit
            v = np.array([float(d["value"]) for d in ds])
            lead = v[:k]
            m, s = lead.mean(), lead.std(ddof=1)
            ident = {"figure": fig, "panel": panel, "series": series, "category": b["category"], "bar": b["bar"]}
            for i in range(k):
                out.append({**ident, "dot": i + 1, "role": "leading value (input)", "stream_position": "",
                            "published": repr(float(v[i])), "generated": "", "diff": ""})
            if s == 0:                              # rnorm(n, m, 0) returns m and draws nothing
                gen, first = np.full(100 - k, m), None
            else:
                z = rnorm_std(rs, 100 - k)
                gen = m + sign * scale * s * z
                first = pos
                pos += 100 - k
            if b["category"] in other:              # draws consumed, other values plotted
                n_other += len(v) - k
                for i in range(k, len(v)):
                    out.append({**ident, "dot": i + 1, "role": "not these draws (see README)", "stream_position": "",
                                "published": repr(float(v[i])), "generated": "", "diff": ""})
                blocks.append({**ident, "seed": SEED, "first_draw": first, "last_draw": pos - 1,
                               "dots_reproduced": 0, "note": "draws consumed; plotted dots are other values"})
                continue
            j, ok_bar = 0, 0
            for i in range(k, len(v)):
                while j < len(gen) and abs(v[i] - gen[j]) > tol and gen[j] > top[(fig, panel)]:
                    out.append({**ident, "dot": "", "role": "not drawn (above the axis)",
                                "stream_position": "" if first is None else first + j,
                                "published": "", "generated": repr(float(gen[j])), "diff": ""})
                    n_hidden += 1
                    j += 1
                g = gen[j] if j < len(gen) else float("nan")
                d = v[i] - g
                good = abs(d) <= tol
                role = "constant (sd 0, no draw)" if first is None else "generated"
                out.append({**ident, "dot": i + 1, "role": role,
                            "stream_position": "" if first is None else first + j,
                            "published": repr(float(v[i])), "generated": repr(float(g)),
                            "diff": "0" if d == 0 else f"{d:.2e}"})
                if first is None:
                    n_const += good
                    n_ok += 0
                else:
                    n_gen += 1
                    n_ok += good
                    per_fig[fig][0] += good
                    per_fig[fig][1] += 1
                    ok_bar += good
                    if good:
                        worst_pt = max(worst_pt, abs(d) / unit)
                if not good:
                    print(f"MISMATCH {fig} {panel} {series} {b['category']} dot {i + 1}: {v[i]!r} vs {g!r}")
                j += 1
            while j < len(gen):
                out.append({**ident, "dot": "", "role": "not drawn (above the axis)",
                            "stream_position": "" if first is None else first + j,
                            "published": "", "generated": repr(float(gen[j])), "diff": ""})
                n_hidden += 1
                j += 1
            blocks.append({**ident, "seed": SEED, "first_draw": "" if first is None else first,
                           "last_draw": "" if first is None else pos - 1, "dots_reproduced": ok_bar,
                           "note": "sd of the leading values is 0: no draws" if first is None else ""})

    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    with open(HERE / "blocks.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(blocks[0]))
        w.writeheader()
        w.writerows(blocks)
    print(f"R set.seed({SEED}); rnorm(), restarted for each of {len(RECIPE)} series; tolerance {TOL_PT} pt on the page")
    for fig, (a, n) in per_fig.items():
        print(f"  {fig:24s} {a:5d} of {n:5d} generated dots reproduced")
    print(f"largest |published - generated| of a reproduced dot: {worst_pt:.4f} pt")
    print(f"also: {n_const} dots at 0 equal rnorm(90, 0, 0) (no draws), {n_hidden} generated values lie above the "
          f"axis and are not drawn, {n_other} dots of 2 bars are other values (see README)")
    print(f"{n_ok} of {n_gen} generated dots reproduced")
    sys.exit(0 if n_ok == n_gen else 1)


if __name__ == "__main__":
    main()
