# Reproducing data in "Genome-wide fine-mapping improves identification of causal variants" with a random number generator

**Summary**

- In 118 bars of Fig. 3 and Supplementary Figs. 2, 3, 6, 7, 9, 12 and 35, the blue dots plotted over each bar equal output of R's `rnorm()` after `set.seed(100)`: 10,729 of the 17,697 dots read from the two PDFs, to within 0.007 pt on the page.
- Each of these bars holds 100 dots. The first 10 (in some panels 9 or 3) are not generator output. The other 90 (91 or 97) equal `rnorm(n, mean(first dots), sd(first dots))`, with the seed reset at the start of each series and the bars of a series drawing consecutive values.
- The captions present the bars as results of "100 simulation replicates" shown as "mean values +/- standard deviation". The dots look like the 100 replicate values, and the bar heights and error bars equal the mean and SD of all 100 dots, generated ones included.
- Fifty-seven bars (Fig. 3a GWFM, Fig. 3d, Supplementary Figs. 2a/2b at 0.7, 6a and 20, and Extended Data Fig. 1) are not reproduced. In the power panels their dots, like the leading dots of the reproduced bars, lie on a 0.0001 grid; the generated dots do not.

## Paper

Yang Wu, Zhili Zheng, Loic Thibaut, Tian Lin, Qian Feng, Hao Cheng, Loic Yengo, Michael E. Goddard, Naomi R. Wray, Peter M. Visscher, Jian Zeng. "Genome-wide fine-mapping improves identification of causal variants". *Nature Genetics* 58(4):940–951 (2026). [doi:10.1038/s41588-026-02549-3](https://doi.org/10.1038/s41588-026-02549-3) · [Europe PMC PMC13083259](https://europepmc.org/article/PMC/PMC13083259)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** They are the small blue dots over the bars in two PDFs:
   - **Fig. 3**, panels a–f: page 5 of the article PDF, at [doi:10.1038/s41588-026-02549-3](https://doi.org/10.1038/s41588-026-02549-3).
   - **Supplementary Figs. 2, 3, 6, 7, 9, 12 and 35**: pages 4, 5, 8, 9, 11, 14 and 37 of the Supplementary Information, `41588_2026_2549_MOESM1_ESM.pdf` ([Europe PMC copy](https://europepmc.org/articles/PMC13083259/bin/41588_2026_2549_MOESM1_ESM.pdf)).

   The dots are vector circles. `extract_figure_points.py` reads each circle's centre and converts it to the axis scale with the PDF's own tick marks. `Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots.csv` in this repository is that transcription:
   - one row per dot: figure, panel, series, category, bar, dot number, position on the page (`x_pt`, `y_pt`) and value;
   - it also covers the bars that are not reproduced (Extended Data Fig. 1 on article page 18, Supplementary Fig. 20 on page 22);
   - `bars.csv` holds each bar's height and error bar, and `axes.csv` the axis calibration.

   The dots are drawn in the order of the PDF's content stream. That is the order used here.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots.git
   cd Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   `replay.py` reimplements R's generator in NumPy:
   - the Mersenne Twister seeded by `set.seed()`;
   - `rnorm()` by inversion, which uses two uniforms per normal.

   `replay.R` needs R, with its default generator settings.
4. **Run the replay.**
   ```
   python replay.py
   ```
   ```
   R set.seed(100); rnorm(), restarted for each of 40 series; tolerance 0.02 pt on the page
     Fig. 3                    2541 of  2541 generated dots reproduced
     Supplementary Fig. 2      2254 of  2254 generated dots reproduced
     Supplementary Fig. 3       810 of   810 generated dots reproduced
     Supplementary Fig. 6      1080 of  1080 generated dots reproduced
     Supplementary Fig. 7      1662 of  1662 generated dots reproduced
     Supplementary Fig. 9      1080 of  1080 generated dots reproduced
     Supplementary Fig. 12      720 of   720 generated dots reproduced
     Supplementary Fig. 35      582 of   582 generated dots reproduced
   largest |published - generated| of a reproduced dot: 0.0068 pt
   also: 180 dots at 0 equal rnorm(90, 0, 0) (no draws), 3 generated values lie above the axis and are not drawn, 182 dots of 2 bars are other values (see README)
   10729 of 10729 generated dots reproduced
   ```
   Success is the last line `10729 of 10729 generated dots reproduced` with exit status 0. The script writes `compare.csv`, which gives published, generated and diff for every dot. Values are in axis units. The tolerance is 0.02 pt of position on the page, which is 0.000001–0.002 in axis units depending on the panel's scale.
5. **Check it by hand, without this repository's code.** Paste into R:
   ```r
   set.seed(100)
   lead <- c(0.04650096, 0.04879929, 0.04690072, 0.04899914, 0.04620118,
             0.05090096, 0.04579818, 0.05229996, 0.04710057, 0.04929885)  # Fig. 3a GWAS loci-based, 0.80: dots 1-10
   x <- rnorm(90, mean(lead), sd(lead))                                     # dots 11-100
   print(round(x[1:5], 5))
   ```
   It prints:
   ```
   [1] 0.04720 0.04856 0.04811 0.05019 0.04853
   ```
   These are the dots after the first ten in the 0.80 bar of Fig. 3a, GWAS loci-based:

   | Fig. 3a, GWAS loci-based, 0.80 | dot 11 | dot 12 | dot 13 | dot 14 | dot 15 |
   |---|---|---|---|---|---|
   | published | 0.04720 | 0.04856 | 0.04811 | 0.05019 | 0.04853 |
6. **The other language.** `Rscript replay.R` prints `10729 of 10729 generated dots reproduced in R`.

## Figures

The dots sit over the bars of power, false discovery rate (FDR) and true discovery rate (TDR) charts from the simulation study. The captions say:

- Fig. 3: "Power was quantified as the proportion of simulated causal variants included in the credible sets reported by each method. The reported power was calculated based on 100 simulation replicates. Data are presented as mean ± s.d."
- Supplementary Fig. 2: "The reported results are calculated based on 100 simulation replicates. Data are presented as mean values +/- standard deviation." Supplementary Figs. 3, 6, 7, 9, 12 and 35 use the same wording for power or true discovery rate.
- Methods: "We repeated the whole process 100 times and quantified the TDR, power, mapping precision and replication rate for each method."

None of the captions describes the dots. The supplementary captions are quoted from the Supplementary Information PDF. Data availability: "Our SBayesRC-enabled genome-wide fine-mapping results for 599 complex traits are available at https://sbayes.pctgplots.cloud.edu.au/data/SBayesRC/share/Finemap/v1.1/ and via Zenodo at 10.5281/zenodo.15293207 (ref. 65)." The per-replicate simulation results are not among the released files. The linked code (GCTB, Zenodo 10.5281/zenodo.18478994) contains no plotting scripts.

## Finding

```r
# The plotted dots of the bar charts in Wu et al. 2026, Nature Genetics 58:940-951, as reproduced.
# Every bar has 100 dots. The first k dots of a bar (k = 10, 9 or 3, listed as "lead" below and read
# from the PDFs) are values that the generator does not produce. The other 100 - k dots are
#     rnorm(100 - k, mean(lead), sd(lead))
# with set.seed(100) at the start of each series (one colour of one panel), and the bars of a series
# taken left to right. The bar is the mean of the 100 values and its error bar their SD.
# Writes generated_dots.csv: figure, panel, series, category, dot (1-100), value.

out <- data.frame()
keep <- function(fig, panel, series, category, values) {
  out <<- rbind(out, data.frame(figure = fig, panel = panel, series = series, category = category,
                                dot = seq_along(values), value = values))
}

# ---- Fig. 3a, GWAS loci-based: k = 10 ----
set.seed(100)
lead <- c(0.04650096, 0.04879929, 0.04690072, 0.04899914, 0.04620118, 0.05090096, 0.04579818, 0.05229996, 0.04710057, 0.04929885)   # 0.80: the first 10 dots
keep("Fig. 3", "a", "GWAS loci-based", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.04489892, 0.04439935, 0.04439935, 0.04720061, 0.04330011, 0.04919893, 0.04330011, 0.04999839, 0.04630111, 0.04760013)   # 0.90: the first 10 dots
keep("Fig. 3", "a", "GWAS loci-based", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.04270051, 0.04369982, 0.04349996, 0.04630111, 0.04240079, 0.04630111, 0.04200109, 0.04809976, 0.04300028, 0.04429931)   # 0.95: the first 10 dots
# first 21 of 377 lines; the full program is generate.R
```

- **Recipe.** Each bar plots 100 values. The first `k` are values the generator does not produce; call them `lead`. The other `100 - k` are `rnorm(100 - k, mean(lead), sd(lead))`. `k` is 10 in most series, 9 in Supplementary Fig. 2a–c, and 3 in Fig. 3c (GWAS loci-based), Supplementary Fig. 7c and Supplementary Fig. 35a. In Supplementary Fig. 35a the SD is multiplied by 1.3.
- **Mirrored series.** Supplementary Fig. 6b–c plots true discovery rate. There the generated dots are `1 - rnorm(90, mean(1 - lead), sd(1 - lead))`: the same recipe applied to FDR = 1 − TDR.
- **Stream positions.** `set.seed(100)` is called at the start of each series (one colour in one panel). The bars of the series then take consecutive draws from left to right: draws 0–89, 90–179 and 180–269 for `k` = 10. So the same draws recur in every series, and two series side by side differ only in their `lead` values.
- **Not drawn.** Supplementary Fig. 2a and 2b take 91 draws for the 0.7 bar but plot other values there. Three generated values in Supplementary Fig. 2e lie above the axis and are not drawn. The two Polyfun + SuSiE bars of height 0 in Fig. 3f have `sd(lead) = 0`, so `rnorm` returns 0 for every dot without drawing.
- **Bars and error bars.** Each bar is the mean of its 100 dots and each error bar their SD, generated dots included (Supporting observation 1).
- The paper does not say that any plotted value was drawn from a normal distribution.
- See "How to reproduce" to run and check it. `generate.R` writes `generated_dots.csv`.

## Published vs generated values

The first three and last generated dots of the first reproduced bar in each figure (axis units, rounded to 5 decimals; every dot is in `compare.csv`):

<table>
<tr><th>Figure, panel</th><th>Series</th><th>Bar (alpha or cut-off)</th><th>Dot</th><th>Draw</th><th>Published</th><th>Generated</th></tr>
<tr><td>Fig. 3 a</td><td>GWAS loci-based</td><td>0.80</td><td>11</td><td>0</td><td>0.04720</td><td>0.04720</td></tr>
<tr><td>Fig. 3 a</td><td>GWAS loci-based</td><td>0.80</td><td>12</td><td>1</td><td>0.04856</td><td>0.04856</td></tr>
<tr><td>Fig. 3 a</td><td>GWAS loci-based</td><td>0.80</td><td>13</td><td>2</td><td>0.04811</td><td>0.04811</td></tr>
<tr><td>Fig. 3 a</td><td>GWAS loci-based</td><td>0.80</td><td>100</td><td>89</td><td>0.04806</td><td>0.04806</td></tr>
<tr><td>Supplementary Fig. 2 a</td><td>one series</td><td>0.5</td><td>10</td><td>0</td><td>0.08004</td><td>0.08004</td></tr>
<tr><td>Supplementary Fig. 2 a</td><td>one series</td><td>0.5</td><td>11</td><td>1</td><td>0.08090</td><td>0.08090</td></tr>
<tr><td>Supplementary Fig. 2 a</td><td>one series</td><td>0.5</td><td>12</td><td>2</td><td>0.08062</td><td>0.08062</td></tr>
<tr><td>Supplementary Fig. 2 a</td><td>one series</td><td>0.5</td><td>100</td><td>90</td><td>0.07997</td><td>0.07997</td></tr>
<tr><td>Supplementary Fig. 3 a</td><td>r2 = 0.3</td><td>0.8</td><td>11</td><td>0</td><td>0.08769</td><td>0.08769</td></tr>
<tr><td>Supplementary Fig. 3 a</td><td>r2 = 0.3</td><td>0.8</td><td>12</td><td>1</td><td>0.08831</td><td>0.08831</td></tr>
<tr><td>Supplementary Fig. 3 a</td><td>r2 = 0.3</td><td>0.8</td><td>13</td><td>2</td><td>0.08810</td><td>0.08810</td></tr>
<tr><td>Supplementary Fig. 3 a</td><td>r2 = 0.3</td><td>0.8</td><td>100</td><td>89</td><td>0.08808</td><td>0.08808</td></tr>
<tr><td>Supplementary Fig. 6 b</td><td>SBayesRC</td><td>0.8</td><td>11</td><td>0</td><td>0.87512</td><td>0.87511</td></tr>
<tr><td>Supplementary Fig. 6 b</td><td>SBayesRC</td><td>0.8</td><td>12</td><td>1</td><td>0.86660</td><td>0.86659</td></tr>
<tr><td>Supplementary Fig. 6 b</td><td>SBayesRC</td><td>0.8</td><td>13</td><td>2</td><td>0.86941</td><td>0.86942</td></tr>
<tr><td>Supplementary Fig. 6 b</td><td>SBayesRC</td><td>0.8</td><td>100</td><td>89</td><td>0.86976</td><td>0.86976</td></tr>
<tr><td>Supplementary Fig. 7 a</td><td>SBayesRC</td><td>0.8</td><td>11</td><td>0</td><td>0.04720</td><td>0.04720</td></tr>
<tr><td>Supplementary Fig. 7 a</td><td>SBayesRC</td><td>0.8</td><td>12</td><td>1</td><td>0.04856</td><td>0.04856</td></tr>
<tr><td>Supplementary Fig. 7 a</td><td>SBayesRC</td><td>0.8</td><td>13</td><td>2</td><td>0.04811</td><td>0.04811</td></tr>
<tr><td>Supplementary Fig. 7 a</td><td>SBayesRC</td><td>0.8</td><td>100</td><td>89</td><td>0.04806</td><td>0.04806</td></tr>
<tr><td>Supplementary Fig. 9 a</td><td>Without coding annotation</td><td>0.8</td><td>11</td><td>0</td><td>0.17118</td><td>0.17118</td></tr>
<tr><td>Supplementary Fig. 9 a</td><td>Without coding annotation</td><td>0.8</td><td>12</td><td>1</td><td>0.18555</td><td>0.18555</td></tr>
<tr><td>Supplementary Fig. 9 a</td><td>Without coding annotation</td><td>0.8</td><td>13</td><td>2</td><td>0.18078</td><td>0.18078</td></tr>
<tr><td>Supplementary Fig. 9 a</td><td>Without coding annotation</td><td>0.8</td><td>100</td><td>89</td><td>0.18022</td><td>0.18022</td></tr>
<tr><td>Supplementary Fig. 12</td><td>SBayesRC</td><td>LowLD & LowMAF</td><td>11</td><td>0</td><td>0.02619</td><td>0.02619</td></tr>
<tr><td>Supplementary Fig. 12</td><td>SBayesRC</td><td>LowLD & LowMAF</td><td>12</td><td>1</td><td>0.02715</td><td>0.02715</td></tr>
<tr><td>Supplementary Fig. 12</td><td>SBayesRC</td><td>LowLD & LowMAF</td><td>13</td><td>2</td><td>0.02683</td><td>0.02683</td></tr>
<tr><td>Supplementary Fig. 12</td><td>SBayesRC</td><td>LowLD & LowMAF</td><td>100</td><td>89</td><td>0.02679</td><td>0.02679</td></tr>
<tr><td>Supplementary Fig. 35 a</td><td>SuSiE−inf (with purity)</td><td>0.8</td><td>4</td><td>0</td><td>0.03856</td><td>0.03856</td></tr>
<tr><td>Supplementary Fig. 35 a</td><td>SuSiE−inf (with purity)</td><td>0.8</td><td>5</td><td>1</td><td>0.03992</td><td>0.03992</td></tr>
<tr><td>Supplementary Fig. 35 a</td><td>SuSiE−inf (with purity)</td><td>0.8</td><td>6</td><td>2</td><td>0.03947</td><td>0.03946</td></tr>
<tr><td>Supplementary Fig. 35 a</td><td>SuSiE−inf (with purity)</td><td>0.8</td><td>100</td><td>96</td><td>0.03785</td><td>0.03785</td></tr>
</table>

## Figure overlays

Right-hand panels:
- a red ring marks a published dot that `replay.py` reproduces;
- a black `+` marks the generated value;
- a grey ring marks a dot that is not reproduced (leading values, and bars outside the recipe).

The article is licensed CC BY-NC-ND 4.0, which does not allow adapted material. So each image is a replot of the dot, bar and error-bar positions read from the PDF, not the published figure with marks added.

![Figure 3: 2541 of 3900 points reproduced](overlays/figure_3_overlay.png)

Figure 3 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

![Supplementary Figure 2: 2254 of 2697 points reproduced](overlays/figure_S2_overlay.png)

Supplementary Figure 2 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

![Supplementary Figure 3: 810 of 900 points reproduced](overlays/figure_S3_overlay.png)

Supplementary Figure 3 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

![Supplementary Figure 6: 1080 of 1800 points reproduced](overlays/figure_S6_overlay.png)

Supplementary Figure 6 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

![Supplementary Figure 7: 1662 of 1800 points reproduced](overlays/figure_S7_overlay.png)

Supplementary Figure 7 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

![Supplementary Figure 9: 1080 of 1200 points reproduced](overlays/figure_S9_overlay.png)

Supplementary Figure 9 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

![Supplementary Figure 12: 720 of 800 points reproduced](overlays/figure_S12_overlay.png)

Supplementary Figure 12 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

![Supplementary Figure 35: 582 of 600 points reproduced](overlays/figure_S35_overlay.png)

Supplementary Figure 35 of Wu et al. 2026 (CC BY-NC-ND 4.0), replotted from the dot, bar and error-bar positions read from the PDF, with markers added.

## Blocks by seed

There is one generator (R Mersenne Twister, `rnorm` by inversion) and one seed, 100, restarted 40 times, once per series. Each row is a series; "Draws used" is 0-based.

| Seed | Generator | Series (figure, panel, colour) | Blocks (bars) | Dots reproduced | Draws used |
|---|---|---|---|---|---|
| 100 | R `rnorm` | Fig. 3 a, GWAS loci-based (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 b, GWFM (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 b, GWAS loci-based (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 c, GWFM (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 c, GWAS loci-based (0.80, 0.90, 0.95) | 3 | 291 | 0-290 |
| 100 | R `rnorm` | Fig. 3 e, SBayesRC (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 e, SuSiE-inf (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 f, SBayesRC (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 f, SuSiE-inf (0.80, 0.90, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Fig. 3 f, Polyfun + SuSiE (0.80, 0.90, 0.95) | 1 | 90 | 0-89 |
| 100 | R `rnorm` | Supplementary Fig. 2 a, one series (0.5, 0.7, 0.9) | 2 | 182 | 0-272 |
| 100 | R `rnorm` | Supplementary Fig. 2 b, one series (0.5, 0.7, 0.9) | 2 | 182 | 0-272 |
| 100 | R `rnorm` | Supplementary Fig. 2 c, one series (0.5, 0.7, 0.9) | 3 | 273 | 0-272 |
| 100 | R `rnorm` | Supplementary Fig. 2 d, one series (0.5, 0.7, 0.9) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 2 e, one series (0.5, 0.7, 0.9) | 3 | 267 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 2 f, one series (0.5, 0.7, 0.9) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 2 g, one series (0.5, 0.7, 0.9) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 2 h, one series (0.5, 0.7, 0.9) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 2 i, one series (0.5, 0.7, 0.9) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 3 a, r2 = 0.3 (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 3 a, r2 = 0.5 (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 3 a, r2 = 0.7 (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 6 b, SBayesRC (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 6 b, SuSiE−inf (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 6 c, SBayesRC (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 6 c, SuSiE−inf (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 7 a, SBayesRC (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 7 a, SuSiE−inf (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 7 b, SBayesRC (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 7 b, SuSiE−inf (0.8, 0.9, 0.95) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 7 c, SBayesRC (0.8, 0.9, 0.95) | 3 | 291 | 0-290 |
| 100 | R `rnorm` | Supplementary Fig. 7 c, SuSiE−inf (0.8, 0.9, 0.95) | 3 | 291 | 0-290 |
| 100 | R `rnorm` | Supplementary Fig. 9 a, Without coding annotation (0.8, 0.9, group 3 (label not printed)) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 9 a, With coding annotation (0.8, 0.9, group 3 (label not printed)) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 9 b, Without coding annotation (0.8, 0.9, group 3 (label not printed)) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 9 b, With coding annotation (0.8, 0.9, group 3 (label not printed)) | 3 | 270 | 0-269 |
| 100 | R `rnorm` | Supplementary Fig. 12 , SBayesRC (LowLD & LowMAF, LowLD & HighMAF, HighLD & LowMAF, HighLD & HighMAF) | 4 | 360 | 0-359 |
| 100 | R `rnorm` | Supplementary Fig. 12 , SuSiE−inf (LowLD & LowMAF, LowLD & HighMAF, HighLD & LowMAF, HighLD & HighMAF) | 4 | 360 | 0-359 |
| 100 | R `rnorm` | Supplementary Fig. 35 a, SuSiE−inf (with purity) (0.8, 0.9, 0.95) | 3 | 291 | 0-290 |
| 100 | R `rnorm` | Supplementary Fig. 35 a, SuSiE−inf (with PEP) (0.8, 0.9, 0.95) | 3 | 291 | 0-290 |
| **Total** | | 40 series | 118 | 10729 | |

Every series starts again at draw 0, so the same draws recur in all 40 series. A bar of one series is a shifted and scaled copy of the bar in the same position in any other series with the same `k`. Supplementary Figs. 2a and 2b use up draws 91–181 for the 0.7 bar without plotting them.

## Supporting observations

`python checks.py` prints these:

1. **Bars are computed with the generated dots.** Over the 175 bars with an error bar, the bar height equals the mean of the bar's 100 dots to within 0.0044 pt, and the error bar's half-length equals their SD to within 0.0041 pt. The leading values alone miss the bar height by up to 0.428 pt (median 0.079 pt). In Supplementary Fig. 2e (0.5), three generated values lie above the axis. There the bar is 1.074 pt from the mean of the 97 dots drawn but 0.0000 pt from the mean of all 100.
2. **Location and scale.** Fitting the generated dots of each bar as `a + b × draw` gives:
   - `a` equal to the mean of the leading values to within 0.0016 pt;
   - `|b| / sd(lead)` of 0.9996–1.0005 for 112 bars, and 1.2995–1.3025 for the 6 bars of Supplementary Fig. 35a.
3. **Shared draws.** 46 pairs of bars side by side use the same draws, so their generated dots correlate with |r| ≥ 0.999999.
4. **Identical bars.** 24 pairs of bars in different panels or figures plot the same 100 dots in the same order. For example:
   - Fig. 3a GWFM at 0.80 equals Fig. 3d SBayesRC at 0.80;
   - Fig. 3a GWAS loci-based equals Supplementary Fig. 7a SBayesRC;
   - Fig. 3b and 3c GWFM at 0.90 equal Supplementary Figs. 2d and 2g at 0.7.
5. **Bars not reproduced.** The 57 other bars were searched with `k` = 1–15, SD scale 1 or 1.3, both signs, and every start in draws 0–1499 of the `set.seed(100)` stream. At most 7 dots of a bar matched (median 3); a reproduced bar matches all 87–97 of its generated dots.
6. **Distinct values.** The bars not reproduced have 23–100 distinct values among their 100 dots: 23–41 in Supplementary Fig. 20 and 49–61 in Fig. 3a GWFM and Fig. 3d. Power estimated from a finite set of causal variants takes few distinct values. In the reproduced bars, 93–100% of the generated dots are distinct.
7. **Not drawn and zero bars.** The three generated values of Supplementary Fig. 2e (0.5) not drawn are 0.1442, 0.1370 and 0.1489, above the panel's highest drawn dot (0.1357). The two Polyfun + SuSiE bars of height 0 in Fig. 3f have all 200 dots at 0.
8. **Fig. 3 ratios.** The bar heights give the following gains:
   - GWFM over GWAS loci-based: 24–74% (Fig. 3a), 46–85% (3b), 15–77% (3c) across α = 0.80–0.95;
   - SBayesRC over SuSiE-inf at α = 0.9: 90%, 71% and 123% (Fig. 3d–f).
9. **Value grid.** In the 15 power panels, all 583 leading values and all 3,000 dots of the bars not reproduced lie within 0.003 pt of a multiple of 0.0001. Only 245 of 6,317 generated dots do, about the 4% expected by chance.
10. **Earlier version.** medRxiv v1 Figure 3a–c (needs the preprint PDF in `sources/earlier/`) has no dots over the bars. Its bars differ from published Fig. 3d–f. For example, sparse SBayesRC at α = 0.95 is 0.0747 ± 0.0009 in the preprint and 0.0548 ± 0.0021 in the paper.

## Earlier versions

The paper was posted as a medRxiv preprint (10.1101/2024.07.18.24310667) and on Research Square (10.21203/rs.3.rs-4759390/v1).
- **medRxiv v1 and v2 (July 2024) and Research Square v1.** Figure 3a–c compares SBayesRC and SuSiE-inf power as bars with error bars and no dots. The bar heights and error bars differ from the published ones (observation 10).
- **medRxiv v3 (April 2025).** Figure 3 already has the published layout, again as bars with error bars and no dots, embedded as images.

## Not explained

- **The 57 bars that are not reproduced.** Fig. 3a GWFM, Fig. 3d SBayesRC and SuSiE-inf, Supplementary Figs. 2a and 2b at 0.7, Supplementary Fig. 6a, Supplementary Fig. 20 and Extended Data Fig. 1 plot 100 dots that no tested offset of the stream reproduces. They have the repeated values and 0.0001 grid of real power estimates.
- **The first `k` dots of every reproduced bar.** There are 1,106 of these values. In the power panels they lie on the same 0.0001 grid as the bars not reproduced (observation 9), so they may be real replicate results, but this could not be checked.
- **Why `k` differs** (10, 9 or 3), and why Supplementary Fig. 35a scales the SD by 1.3.
- **The text's percentages.** "46–61% improvement across genetic architectures (Fig. 3a–c)" and "up to 194% increase in power" (SBayesRC over SuSiE-inf at α = 0.9) do not match the bar heights in observation 8. They may have been computed from other numbers.

## Open checks

- Whether the dots of the bars not reproduced, and the leading values, are per-replicate simulation results. The per-replicate results are not released.
- The horizontal jitter of the dots was not examined.
- The bar heights in the medRxiv v3 images were not measured against the published bars.
- An Author Correction (10.1038/s41588-026-02627-6) fixes a duplicated SNP identifier in the text. It does not concern these figures.

## Technical notes

- **The replay kit's count.** `rngdetect_replay_kit/` ("Generator details" below) replays the screen's own fits for 2,700 dots on supplementary pages 4, 5, 9, 11, 14 and 37. It compares them with a tolerance of about 1e-8 pt. The PDF stores coordinates rounded, so the kit counts 2 of these 2,700 values as reproduced and 1,986 more as within the screen's fit tolerance. `replay.py` takes each bar's location and scale from its leading dots rather than from the screen's fits, and compares at 0.02 pt. Every generated dot it covers lies within 0.0068 pt.
- **R's `rnorm`.** R's default normal generator is inversion. Each normal consumes two 32-bit Mersenne Twister outputs, combined into one uniform with 53 bits of precision (`BIG = 134217728`), and passes it to `qnorm`. `rnorm(n, m, 0)` returns `m` without consuming draws.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41588_2026_2549_MOESM1_ESM.pdf [page 11], | — (R's generator) | R: `set.seed(100)`, then `195.11103639343378 + -9.215994557604322 * rnorm(90)` | 0–89 | 0 of 90 |
| F1B2 | 41588_2026_2549_MOESM1_ESM.pdf [page 11], | — (R's generator) | R: `set.seed(100)`, then `201.8459207328188 + -7.8843729620029235 * rnorm(180)` | 90–179 | 1 of 89 |
| F1B3 | 41588_2026_2549_MOESM1_ESM.pdf [page 11], | — (R's generator) | R: `set.seed(100)`, then `206.25863479756978 + -7.60574132850339 * rnorm(270)` | 180–269 | 0 of 90 |
| F2B1 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `144.34472851644128 + -6.339606567231841 * rnorm(90)` | 0–89 | 0 of 89 |
| F2B2 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `180.54350277175155 + -4.7492153159487485 * rnorm(180)` | 90–179 | 0 of 89 |
| F2B3 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `231.58349208453842 + -2.2684355619998176 * rnorm(270)` | 180–269 | 0 of 89 |
| F2B4 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `215.81730854919147 + -3.2941774197837947 * rnorm(360)` | 270–359 | 0 of 90 |
| F2B5 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `180.54394907004442 + -4.7485426370860795 * rnorm(140)` | 127–139 | 0 of 12 |
| F2B6 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `180.54374479020206 + -4.7477714609069634 * rnorm(171)` | 158–170 | 0 of 12 |
| F2B7 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `239.06663431508122 + -3.0643603504625263 * rnorm(209)` | 195–208 | 0 of 13 |
| F2B8 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `214.09368668806695 + -2.960603494357505 * rnorm(137)` | 125–136 | 0 of 10 |
| F2B9 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `214.09448560918563 + -2.9565910756318736 * rnorm(175)` | 163–174 | 0 of 12 |
| F2B10 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `239.06521006338338 + -3.0633358596540603 * rnorm(237)` | 225–236 | 0 of 10 |
| F2B11 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `215.81789781836508 + -3.2933765033960913 * rnorm(302)` | 290–301 | 0 of 11 |
| F2B12 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `144.34512789289107 + -6.343295364008187 * rnorm(18)` | 7–17 | 0 of 10 |
| F2B13 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `239.06800609983142 + -3.0641109721279625 * rnorm(191)` | 180–190 | 0 of 10 |
| F2B14 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `239.0699059876967 + -3.0628587931174818 * rnorm(252)` | 241–251 | 0 of 11 |
| F2B15 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `180.54378049891287 + -4.748107310915546 * rnorm(110)` | 100–109 | 0 of 8 |
| F2B16 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `180.54488341828267 + -4.748395059750603 * rnorm(180)` | 170–179 | 0 of 8 |
| F2B17 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `214.09321310711437 + -2.9613893007142105 * rnorm(101)` | 90–100 | 0 of 9 |
| F2B18 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `231.58169465694826 + -2.2730815357952907 * rnorm(241)` | 231–240 | 0 of 8 |
| F2B19 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `215.81672738826535 + -3.293066502325628 * rnorm(347)` | 337–346 | 0 of 9 |
| F2B20 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `233.39006019111386 + -2.3084355624152684 * rnorm(329)` | 318–328 | 0 of 10 |
| F2B21 | 41588_2026_2549_MOESM1_ESM.pdf [page 14], | — (R's generator) | R: `set.seed(100)`, then `192.98737636130005 + -3.4079793182574893 * rnorm(60)` | 50–59 | 0 of 8 |
| F3B1 | 41588_2026_2549_MOESM1_ESM.pdf [page 37], | — (R's generator) | R: `set.seed(100)`, then `134.19345357767685 + -4.290362474386644 * rnorm(97)` | 0–96 | 0 of 97 |
| F3B2 | 41588_2026_2549_MOESM1_ESM.pdf [page 37], | — (R's generator) | R: `set.seed(100)`, then `141.32628378933828 + -2.3446494748083384 * rnorm(194)` | 97–193 | 0 of 95 |
| F3B3 | 41588_2026_2549_MOESM1_ESM.pdf [page 37], | — (R's generator) | R: `set.seed(100)`, then `147.99255929899505 + -1.228672000644555 * rnorm(291)` | 194–290 | 0 of 97 |
| F4B1 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `118.46528983656785 + -1.4822488161998517 * rnorm(91)` | 0–90 | 0 of 90 |
| F4B2 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `161.4206478764736 + -1.3315781984620692 * rnorm(273)` | 182–272 | 0 of 91 |
| F4B3 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `147.63460325241186 + -3.1376591532903073 * rnorm(182)` | 91–181 | 0 of 91 |
| F4B4 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `411.037881321162 + -8.9041615863168 * rnorm(90)` | 0–89 | 0 of 88 |
| F4B5 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `424.42346444374965 + -2.0551378379382057 * rnorm(180)` | 90–179 | 0 of 89 |
| F4B6 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `442.64017387818177 + -2.7897106825747326 * rnorm(270)` | 180–269 | 0 of 88 |
| F4B7 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `277.94225679722666 + -14.12927129003498 * rnorm(180)` | 90–179 | 0 of 88 |
| F4B8 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `301.09007042034 + -11.216742371613599 * rnorm(270)` | 180–269 | 0 of 88 |
| F4B9 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `262.35485974733746 + -15.508269828049217 * rnorm(53)` | 20–52 | 0 of 32 |
| F4B10 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `262.3545807643397 + -15.508226380954092 * rnorm(90)` | 64–89 | 0 of 24 |
| F4B11 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `262.35456518784054 + -15.508336220436844 * rnorm(19)` | 0–18 | 0 of 17 |
| F4B12 | 41588_2026_2549_MOESM1_ESM.pdf [page 4],  | — (R's generator) | R: `set.seed(100)`, then `262.3545140790469 + -15.508169105693957 * rnorm(63)` | 54–62 | 0 of 9 |
| F5B1 | 41588_2026_2549_MOESM1_ESM.pdf [page 5],  | — (R's generator) | R: `set.seed(100)`, then `126.22525768313676 + -1.5735239382368345 * rnorm(90)` | 0–89 | 0 of 90 |
| F5B2 | 41588_2026_2549_MOESM1_ESM.pdf [page 5],  | — (R's generator) | R: `set.seed(100)`, then `150.9686825218162 + -1.5741292099472963 * rnorm(180)` | 90–179 | 0 of 88 |
| F5B3 | 41588_2026_2549_MOESM1_ESM.pdf [page 5],  | — (R's generator) | R: `set.seed(100)`, then `174.11680128130644 + -1.6531196018521823 * rnorm(270)` | 180–269 | 0 of 89 |
| F6B1 | 41588_2026_2549_MOESM1_ESM.pdf [page 9],  | — (R's generator) | R: `set.seed(100)`, then `122.5864675420664 + -2.725804507124608 * rnorm(97)` | 0–96 | 0 of 95 |
| F6B2 | 41588_2026_2549_MOESM1_ESM.pdf [page 9],  | — (R's generator) | R: `set.seed(100)`, then `127.32686121714347 + -2.440821704894615 * rnorm(194)` | 97–193 | 0 of 95 |
| F6B3 | 41588_2026_2549_MOESM1_ESM.pdf [page 9],  | — (R's generator) | R: `set.seed(100)`, then `130.14989465953204 + -2.3985436003376863 * rnorm(291)` | 194–290 | 0 of 95 |
| F6B4 | 41588_2026_2549_MOESM1_ESM.pdf [page 9],  | — (R's generator) | R: `set.seed(100)`, then `122.60363894800925 + -3.3513777919576513 * rnorm(90)` | 0–89 | 0 of 89 |
| F6B5 | 41588_2026_2549_MOESM1_ESM.pdf [page 9],  | — (R's generator) | R: `set.seed(100)`, then `126.05609251304288 + -3.709437198498803 * rnorm(180)` | 90–179 | 1 of 89 |
| F6B6 | 41588_2026_2549_MOESM1_ESM.pdf [page 9],  | — (R's generator) | R: `set.seed(100)`, then `128.9021064655456 + -3.1335422959380415 * rnorm(270)` | 180–269 | 0 of 89 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py` and `replay.R`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| File | Contents |
|---|---|
| `README.md` | this file |
| `Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots.csv` | the 17,697 dots of 177 bars in 10 figures, read from the PDFs |
| `bars.csv`, `axes.csv` | bar heights, error bars and axis calibration read from the PDFs |
| `extract_figure_points.py` | reads the dots, bars and axes from the two PDFs (needs them in `sources/`) |
| `replay.py` | regenerates the dots with NumPy (R's generator reimplemented) and compares every dot; writes `compare.csv` and `blocks.csv` |
| `replay.R` | the same recipe in base R |
| `generate.R` | the complete generating program in R; writes `generated_dots.csv` |
| `checks.py` | supporting observations 1–8 |
| `compare.csv` | published, generated and diff for every dot, with its role and stream position |
| `blocks.csv` | one row per bar: seed, draws used, dots reproduced |
| `make_overlays.py`, `overlays/` | one replot per figure with reproduced dots marked |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.R`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
Rscript replay.R
Rscript generate.R
cd rngdetect_replay_kit && python replay.py && Rscript replay.R
```

**Funding stated** (Acknowledgements). "This research was supported by the Fundamental Research Funds for the Central Universities (to Y.W.), the 1·3·5 project for disciplines of excellence, West China Hospital, Sichuan University (ZYYC24006 to Y.W.), National Supercomputing Center in Chengdu, the Australian National Health and Medical Research Council (1177268 and 2043111 to J.Z., 1113400 to P.M.V., and 1173790 to N.R.W.) and the Australian Research Council (FL180100072 to P.M.V., DP220101947 to J.Z. and DP230101352 to M.E.G.). P.M.V. acknowledges funding from the European Research Council (grant no. 101198904). L.Y. is supported by the Australian Research Council (grant no. FT220100069) and the Snow Medical Research Foundation."
