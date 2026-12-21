# Regenerate the plotted dots of the bar charts in base R (same recipe and tolerance as replay.py).
# For each series: set.seed(100); then for each bar, left to right, with lead = its first k dots:
#   dots k+1..100 = rnorm(100 - k, mean(lead), scale * sd(lead))   (mirrored about mean(lead) when sign = -1)
# Run:  Rscript replay.R     (reads the CSV files written by extract_figure_points.py; exits non-zero on any mismatch)

name <- "Nature-Genetics-2026-PMC13083259-10.1038--s41588-026-02549-3-fine-mapping-simulation-dots"
dots <- read.csv(paste0(name, ".csv"), check.names = FALSE, stringsAsFactors = FALSE, encoding = "UTF-8")
bars <- read.csv("bars.csv", check.names = FALSE, stringsAsFactors = FALSE, encoding = "UTF-8")
axes <- read.csv("axes.csv", check.names = FALSE, stringsAsFactors = FALSE, encoding = "UTF-8")
dots$panel[is.na(dots$panel)] <- ""; bars$panel[is.na(bars$panel)] <- ""; axes$panel[is.na(axes$panel)] <- ""
dots$series[is.na(dots$series)] <- ""; bars$series[is.na(bars$series)] <- ""
tol_pt <- 0.02
m <- "\u2212"   # the minus sign in the supplementary legends ("SuSiE\u2212inf")

# figure, panel, series, k, scale, sign, category whose plotted dots are other values ("" = none)
recipe <- read.table(text = paste(
  "'Fig. 3'|a|GWAS loci-based|10|1|1|",
  "'Fig. 3'|b|GWFM|10|1|1|", "'Fig. 3'|b|GWAS loci-based|10|1|1|",
  "'Fig. 3'|c|GWFM|10|1|1|", "'Fig. 3'|c|GWAS loci-based|3|1|1|",
  "'Fig. 3'|e|SBayesRC|10|1|1|", "'Fig. 3'|e|SuSiE-inf|10|1|1|",
  "'Fig. 3'|f|SBayesRC|10|1|1|", "'Fig. 3'|f|SuSiE-inf|10|1|1|", "'Fig. 3'|f|Polyfun + SuSiE|10|1|1|",
  "'Supplementary Fig. 2'|a||9|1|1|0.7", "'Supplementary Fig. 2'|b||9|1|1|0.7", "'Supplementary Fig. 2'|c||9|1|1|",
  "'Supplementary Fig. 2'|d||10|1|1|", "'Supplementary Fig. 2'|e||10|1|1|", "'Supplementary Fig. 2'|f||10|1|1|",
  "'Supplementary Fig. 2'|g||10|1|1|", "'Supplementary Fig. 2'|h||10|1|1|", "'Supplementary Fig. 2'|i||10|1|1|",
  "'Supplementary Fig. 3'|a|r2 = 0.3|10|1|1|", "'Supplementary Fig. 3'|a|r2 = 0.5|10|1|1|",
  "'Supplementary Fig. 3'|a|r2 = 0.7|10|1|1|",
  "'Supplementary Fig. 6'|b|SBayesRC|10|1|-1|", "'Supplementary Fig. 6'|b|SuSiE#inf|10|1|-1|",
  "'Supplementary Fig. 6'|c|SBayesRC|10|1|-1|", "'Supplementary Fig. 6'|c|SuSiE#inf|10|1|-1|",
  "'Supplementary Fig. 7'|a|SBayesRC|10|1|1|", "'Supplementary Fig. 7'|a|SuSiE#inf|10|1|1|",
  "'Supplementary Fig. 7'|b|SBayesRC|10|1|1|", "'Supplementary Fig. 7'|b|SuSiE#inf|10|1|1|",
  "'Supplementary Fig. 7'|c|SBayesRC|3|1|1|", "'Supplementary Fig. 7'|c|SuSiE#inf|3|1|1|",
  "'Supplementary Fig. 9'|a|Without coding annotation|10|1|1|", "'Supplementary Fig. 9'|a|With coding annotation|10|1|1|",
  "'Supplementary Fig. 9'|b|Without coding annotation|10|1|1|", "'Supplementary Fig. 9'|b|With coding annotation|10|1|1|",
  "'Supplementary Fig. 12'||SBayesRC|10|1|1|", "'Supplementary Fig. 12'||SuSiE#inf|10|1|1|",
  "'Supplementary Fig. 35'|a|SuSiE#inf (with purity)|3|1.3|1|", "'Supplementary Fig. 35'|a|SuSiE#inf (with PEP)|3|1.3|1|",
  sep = "\n"), sep = "|", quote = "'", colClasses = "character", comment.char = "",
  col.names = c("figure", "panel", "series", "k", "scale", "sign", "other"))
recipe$series <- gsub("#", m, recipe$series)

n_gen <- 0; n_ok <- 0
for (r in seq_len(nrow(recipe))) {
  rc <- recipe[r, ]
  k <- as.integer(rc$k); scale <- as.numeric(rc$scale); sgn <- as.numeric(rc$sign)
  bs <- bars[bars$figure == rc$figure & bars$panel == rc$panel & bars$series == rc$series, ]
  bs <- bs[order(bs$bar), ]
  stopifnot(nrow(bs) > 0)
  top <- max(axes$tick_label[axes$figure == rc$figure & axes$panel == rc$panel])
  set.seed(100)
  for (i in seq_len(nrow(bs))) {
    b <- bs[i, ]
    v <- dots$value[dots$figure == b$figure & dots$panel == b$panel & dots$bar == b$bar]
    tol <- tol_pt * abs(b$axis_b)
    lead <- v[1:k]
    gen <- rnorm(100 - k, mean(lead), scale * sd(lead))
    if (sgn < 0) gen <- 2 * mean(lead) - gen
    if (b$category == rc$other) next          # draws consumed, other values plotted
    j <- 1
    for (d in (k + 1):length(v)) {
      while (j <= length(gen) && abs(v[d] - gen[j]) > tol && gen[j] > top) j <- j + 1   # above the axis: not drawn
      ok <- j <= length(gen) && abs(v[d] - gen[j]) <= tol
      if (sd(lead) > 0) { n_gen <- n_gen + 1; n_ok <- n_ok + ok }
      if (!ok) cat(sprintf("MISMATCH %s %s %s %s dot %d\n", b$figure, b$panel, b$series, b$category, d))
      j <- j + 1
    }
  }
}
cat(sprintf("%d of %d generated dots reproduced in R\n", n_ok, n_gen))
quit(status = if (n_ok == n_gen) 0 else 1)
