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
keep("Fig. 3", "a", "GWAS loci-based", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3b, GWFM: k = 10 ----
set.seed(100)
lead <- c(0.04370003, 0.04920096, 0.0523999, 0.04920096, 0.04660062, 0.04210058, 0.04950121, 0.05009984, 0.04370003, 0.04860042)   # 0.80: the first 10 dots
keep("Fig. 3", "b", "GWFM", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03790072, 0.04359993, 0.04460079, 0.04200045, 0.03909982, 0.03550051, 0.04190035, 0.0416001, 0.03790072, 0.04319962)   # 0.90: the first 10 dots
keep("Fig. 3", "b", "GWFM", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03190119, 0.03889967, 0.03929998, 0.03750034, 0.03540044, 0.03050002, 0.03449965, 0.03649949, 0.03320045, 0.03720009)   # 0.95: the first 10 dots
keep("Fig. 3", "b", "GWFM", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3b, GWAS loci-based: k = 10 ----
set.seed(100)
lead <- c(0.0175002, 0.02920082, 0.02920082, 0.02480081, 0.02589985, 0.02359973, 0.02530118, 0.02950104, 0.02149983, 0.02989948)   # 0.80: the first 10 dots
keep("Fig. 3", "b", "GWAS loci-based", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01640113, 0.02940098, 0.03080027, 0.02300113, 0.02490087, 0.02329948, 0.02359973, 0.02799974, 0.02080111, 0.02660045)   # 0.90: the first 10 dots
keep("Fig. 3", "b", "GWAS loci-based", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01630106, 0.02940098, 0.02970123, 0.02310129, 0.02420034, 0.02280097, 0.02290107, 0.02789968, 0.02099943, 0.02660045)   # 0.95: the first 10 dots
keep("Fig. 3", "b", "GWAS loci-based", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3c, GWFM: k = 10 ----
set.seed(100)
lead <- c(0.08359967, 0.08419892, 0.07969982, 0.08790014, 0.08290116, 0.08089827, 0.08669835, 0.08340115, 0.08290116, 0.0815008)   # 0.80: the first 10 dots
keep("Fig. 3", "c", "GWFM", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.07109895, 0.0720987, 0.06969853, 0.07359838, 0.07180075, 0.06819885, 0.07449881, 0.07149951, 0.0706984, 0.0720987)   # 0.90: the first 10 dots
keep("Fig. 3", "c", "GWFM", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.04779894, 0.05019922, 0.04700117, 0.05209946, 0.04740184, 0.04760036, 0.05029848, 0.04979861, 0.04750104, 0.04769962)   # 0.95: the first 10 dots
keep("Fig. 3", "c", "GWFM", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3c, GWAS loci-based: k = 3 ----
set.seed(100)
lead <- c(0.04840153, 0.04510087, 0.04750104)   # 0.80: the first 3 dots
keep("Fig. 3", "c", "GWAS loci-based", "0.80", c(lead, rnorm(97, mean(lead), sd(lead))))
lead <- c(0.04270064, 0.04370051, 0.04570006)   # 0.90: the first 3 dots
keep("Fig. 3", "c", "GWAS loci-based", "0.90", c(lead, rnorm(97, mean(lead), sd(lead))))
lead <- c(0.04220083, 0.04080041, 0.04379983)   # 0.95: the first 3 dots
keep("Fig. 3", "c", "GWAS loci-based", "0.95", c(lead, rnorm(97, mean(lead), sd(lead))))

# ---- Fig. 3e, SBayesRC: k = 10 ----
set.seed(100)
lead <- c(0.04370004, 0.04920093, 0.05239987, 0.04920093, 0.04660063, 0.04210049, 0.04950122, 0.05009982, 0.04370004, 0.0486004)   # 0.80: the first 10 dots
keep("Fig. 3", "e", "SBayesRC", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.0379007, 0.04359991, 0.04460076, 0.04200046, 0.03909987, 0.03550048, 0.04190033, 0.04160014, 0.0379007, 0.04319953)   # 0.90: the first 10 dots
keep("Fig. 3", "e", "SBayesRC", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03190117, 0.03889964, 0.03930003, 0.03750035, 0.03540046, 0.0305, 0.03449963, 0.0364995, 0.0332005, 0.03720006)   # 0.95: the first 10 dots
keep("Fig. 3", "e", "SBayesRC", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3e, SuSiE-inf: k = 10 ----
set.seed(100)
lead <- c(0.02349968, 0.02830001, 0.03140076, 0.02670052, 0.02530126, 0.02159988, 0.02769947, 0.02850017, 0.02359974, 0.02750119)   # 0.80: the first 10 dots
keep("Fig. 3", "e", "SuSiE-inf", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.02139972, 0.02559958, 0.02740119, 0.0239, 0.02260073, 0.01980027, 0.02559958, 0.0245006, 0.0218001, 0.02599989)   # 0.90: the first 10 dots
keep("Fig. 3", "e", "SuSiE-inf", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01770037, 0.02300111, 0.0246006, 0.02129969, 0.02010052, 0.01709984, 0.02119963, 0.02159988, 0.01870123, 0.02410022)   # 0.95: the first 10 dots
keep("Fig. 3", "e", "SuSiE-inf", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3f, SBayesRC: k = 10 ----
set.seed(100)
lead <- c(0.08359963, 0.08419888, 0.07969989, 0.08790009, 0.08290111, 0.08089822, 0.08669842, 0.08340099, 0.08290111, 0.08150075)   # 0.80: the first 10 dots
keep("Fig. 3", "f", "SBayesRC", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.07109891, 0.07209866, 0.06969855, 0.07359845, 0.0718007, 0.06819892, 0.074499, 0.07149946, 0.07069835, 0.07209866)   # 0.90: the first 10 dots
keep("Fig. 3", "f", "SBayesRC", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.04779901, 0.05019918, 0.04700125, 0.05209942, 0.04740168, 0.04760032, 0.05029844, 0.04979857, 0.047501, 0.0476997)   # 0.95: the first 10 dots
keep("Fig. 3", "f", "SBayesRC", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3f, SuSiE-inf: k = 10 ----
set.seed(100)
lead <- c(0.03329863, 0.03060053, 0.02939872, 0.0335006, 0.03459973, 0.02829962, 0.03329863, 0.03150099, 0.02810099, 0.02920008)   # 0.80: the first 10 dots
keep("Fig. 3", "f", "SuSiE-inf", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03309993, 0.03229882, 0.03119975, 0.03369924, 0.03540096, 0.02820031, 0.03440109, 0.03179895, 0.03000131, 0.03079914)   # 0.90: the first 10 dots
keep("Fig. 3", "f", "SuSiE-inf", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03110038, 0.03150099, 0.02970007, 0.03380184, 0.03240142, 0.02710121, 0.03450041, 0.03179895, 0.02700189, 0.02970007)   # 0.95: the first 10 dots
keep("Fig. 3", "f", "SuSiE-inf", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Fig. 3f, Polyfun + SuSiE: k = 10 ----
set.seed(100)
lead <- c(7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07)   # 0.80: the first 10 dots
keep("Fig. 3", "f", "Polyfun + SuSiE", "0.80", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07, 7.566306e-07)   # 0.90: the first 10 dots
keep("Fig. 3", "f", "Polyfun + SuSiE", "0.90", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03640059, 0.03119975, 0.03519904, 0.0387015, 0.03609935, 0.03880082, 0.03890013, 0.0380989, 0.03359992, 0.03820162)   # 0.95: the first 10 dots
keep("Fig. 3", "f", "Polyfun + SuSiE", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2a: k = 9 ----
set.seed(100)
lead <- c(0.07980121, 0.07960108, 0.08190037, 0.08099996, 0.07830058, 0.08130174, 0.08030137, 0.08160023, 0.08270061)   # 0.5: the first 9 dots
keep("Supplementary Fig. 2", "a", "", "0.5", c(lead, rnorm(91, mean(lead), sd(lead))))
used <- rnorm(91)   # 0.7: 91 draws are used up here, but this bar plots other values (not reproduced)
lead <- c(0.04069983, 0.04120004, 0.04410102, 0.04029973, 0.04190021, 0.04150012, 0.04019967, 0.0413001, 0.04250054)   # 0.9: the first 9 dots
keep("Supplementary Fig. 2", "a", "", "0.9", c(lead, rnorm(91, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2b: k = 9 ----
set.seed(100)
lead <- c(0.1029567, 0.1131452, 0.08824691, 0.08937394, 0.09173587, 0.09868734, 0.09273981, 0.08774693, 0.1008997)   # 0.5: the first 9 dots
keep("Supplementary Fig. 2", "b", "", "0.5", c(lead, rnorm(91, mean(lead), sd(lead))))
used <- rnorm(91)   # 0.7: 91 draws are used up here, but this bar plots other values (not reproduced)
lead <- c(0.05242918, 0.04279184, 0.02708584, 0.04024048, 0.05272844, 0.05175871, 0.05328536, 0.04712947, 0.02157019)   # 0.9: the first 9 dots
keep("Supplementary Fig. 2", "b", "", "0.9", c(lead, rnorm(91, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2c: k = 9 ----
set.seed(100)
lead <- c(6.42649, 6.675724, 6.306403, 6.610892, 6.446029, 6.611664, 6.762688, 6.739647, 6.621117)   # 0.5: the first 9 dots
keep("Supplementary Fig. 2", "c", "", "0.5", c(lead, rnorm(91, mean(lead), sd(lead))))
lead <- c(4.072625, 4.346177, 4.138613, 4.532002, 4.658441, 4.428483, 4.720807, 4.579882, 4.205912)   # 0.7: the first 9 dots
keep("Supplementary Fig. 2", "c", "", "0.7", c(lead, rnorm(91, mean(lead), sd(lead))))
lead <- c(3.063004, 3.116323, 3.10985, 3.093933, 3.420419, 3.166657, 3.326215, 3.164333, 3.272513)   # 0.9: the first 9 dots
keep("Supplementary Fig. 2", "c", "", "0.9", c(lead, rnorm(91, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2d: k = 10 ----
set.seed(100)
lead <- c(0.04419962, 0.06089956, 0.06250056, 0.05319986, 0.05300018, 0.04700035, 0.04980016, 0.0499998, 0.04859941, 0.05620026)   # 0.5: the first 10 dots
keep("Supplementary Fig. 2", "d", "", "0.5", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03790029, 0.04359969, 0.04459984, 0.04199968, 0.03910005, 0.03549978, 0.04189986, 0.04160039, 0.03790029, 0.04319944)   # 0.7: the first 10 dots
keep("Supplementary Fig. 2", "d", "", "0.7", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.02109955, 0.03039925, 0.03179965, 0.02890005, 0.02490045, 0.02259977, 0.02679997, 0.02629986, 0.01999961, 0.02940013)   # 0.9: the first 10 dots
keep("Supplementary Fig. 2", "d", "", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2e: k = 10 ----
set.seed(100)
lead <- c(0.1137013, 0.1041027, 0.07543389, 0.1037035, 0.1150532, 0.1253426, 0.07913375, 0.1079453, 0.1244445, 0.08995315)   # 0.5: the first 10 dots
keep("Supplementary Fig. 2", "e", "", "0.5", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.09926429, 0.07716157, 0.06172859, 0.07348323, 0.110344, 0.08366491, 0.08823539, 0.08626125, 0.1090918, 0.07430306)   # 0.7: the first 10 dots
keep("Supplementary Fig. 2", "e", "", "0.7", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.0744967, 0.06863898, 0.04592006, 0.06268925, 0.05349953, 0.05512928, 0.04260958, 0.07685623, 0.07362217, 0.04978996)   # 0.9: the first 10 dots
keep("Supplementary Fig. 2", "e", "", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2f: k = 10 ----
set.seed(100)
lead <- c(6.675495, 6.645884, 7.24975, 6.098337, 6.645884, 7.049889, 6.677132, 7.08152, 6.656593, 6.308159)   # 0.5: the first 10 dots
keep("Supplementary Fig. 2", "f", "", "0.5", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(4.398761, 4.315469, 5.367829, 4.105399, 4.188065, 4.641217, 4.867542, 5.350313, 4.54242, 4.876617)   # 0.7: the first 10 dots
keep("Supplementary Fig. 2", "f", "", "0.7", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(2.914041, 3.175651, 3.445831, 3.278735, 3.042578, 3.175781, 3.311373, 3.432221, 2.867923, 3.319058)   # 0.9: the first 10 dots
keep("Supplementary Fig. 2", "f", "", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2g: k = 10 ----
set.seed(100)
lead <- c(0.08890012, 0.06989943, 0.09159966, 0.08810025, 0.08819933, 0.07780011, 0.08400062, 0.09030018, 0.08219992, 0.07149908)   # 0.5: the first 10 dots
keep("Supplementary Fig. 2", "g", "", "0.5", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.07109991, 0.07209938, 0.06969985, 0.07359996, 0.07180081, 0.06819933, 0.07450035, 0.07149908, 0.07070082, 0.07209938)   # 0.7: the first 10 dots
keep("Supplementary Fig. 2", "g", "", "0.7", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.05819929, 0.05599944, 0.0540006, 0.05659963, 0.05159961, 0.05299969, 0.05960089, 0.05499997, 0.05730044, 0.05450027)   # 0.9: the first 10 dots
keep("Supplementary Fig. 2", "g", "", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2h: k = 10 ----
set.seed(100)
lead <- c(0.170712, 0.1589038, 0.1503178, 0.1637065, 0.1674925, 0.1545831, 0.1492516, 0.1607384, 0.1617287, 0.1608143)   # 0.5: the first 10 dots
keep("Supplementary Fig. 2", "h", "", "0.5", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.08907178, 0.1078941, 0.09915335, 0.1096381, 0.1102575, 0.1043856, 0.09759055, 0.08782147, 0.07211053, 0.0863637)   # 0.7: the first 10 dots
keep("Supplementary Fig. 2", "h", "", "0.7", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03883651, 0.07179506, 0.08474535, 0.08163413, 0.09032214, 0.06329105, 0.0341448, 0.07103843, 0.05313927, 0.09289592)   # 0.9: the first 10 dots
keep("Supplementary Fig. 2", "h", "", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 2i: k = 10 ----
set.seed(100)
lead <- c(7.955741, 8.751365, 8.686254, 8.771722, 8.374064, 8.87801, 8.400637, 8.271199, 8.567684, 8.378883)   # 0.5: the first 10 dots
keep("Supplementary Fig. 2", "i", "", "0.5", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(6.176329, 6.658826, 6.560777, 6.608326, 6.360784, 6.708863, 6.36653, 6.304996, 6.480743, 6.465205)   # 0.7: the first 10 dots
keep("Supplementary Fig. 2", "i", "", "0.7", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(3.768041, 3.628183, 3.897635, 3.82242, 3.828947, 3.807506, 3.846355, 3.678223, 3.695151, 3.902143)   # 0.9: the first 10 dots
keep("Supplementary Fig. 2", "i", "", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 3a, r2 = 0.3: k = 10 ----
set.seed(100)
lead <- c(0.08730135, 0.08760103, 0.08849997, 0.08740032, 0.0892011, 0.08890146, 0.08760103, 0.08859894, 0.08989941, 0.08680099)   # 0.8: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.3", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.07310109, 0.07120133, 0.07260073, 0.07219932, 0.07370045, 0.07169893, 0.07210042, 0.072499, 0.07459947, 0.07299935)   # 0.9: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.3", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.05760051, 0.05719902, 0.05909878, 0.05659973, 0.05909878, 0.05840051, 0.05799913, 0.0600996, 0.05790016, 0.05760051)   # 0.95: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.3", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 3a, r2 = 0.5: k = 10 ----
set.seed(100)
lead <- c(0.08529978, 0.08559947, 0.08650131, 0.08540159, 0.08719961, 0.08689993, 0.08559947, 0.08660021, 0.08790068, 0.08479939)   # 0.8: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.5", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.0710996, 0.06919984, 0.07059921, 0.07020058, 0.07169893, 0.06970019, 0.07009878, 0.07050027, 0.07260073, 0.0710007)   # 0.9: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.5", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.05559898, 0.05520036, 0.05710012, 0.05460103, 0.05710012, 0.05639898, 0.0560004, 0.05810086, 0.05589859, 0.05559898)   # 0.95: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.5", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 3a, r2 = 0.7: k = 10 ----
set.seed(100)
lead <- c(0.06899913, 0.06960125, 0.06919984, 0.0676987, 0.06819902, 0.0710996, 0.06979917, 0.07009878, 0.06929874, 0.06860051)   # 0.8: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.7", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.04999861, 0.04809885, 0.04950101, 0.04879991, 0.04840129, 0.04859921, 0.04950101, 0.04980073, 0.04989963, 0.05030105)   # 0.9: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.7", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.03759921, 0.0369009, 0.03960073, 0.03569945, 0.03590016, 0.03889963, 0.0369009, 0.03899861, 0.0373985, 0.03789889)   # 0.95: the first 10 dots
keep("Supplementary Fig. 3", "a", "r2 = 0.7", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 6b, SBayesRC: k = 10, plotted as 1 minus the values ----
set.seed(100)
lead <- 1 - c(0.8483085, 0.8604403, 0.8886186, 0.8803289, 0.8555338, 0.869719, 0.8826484, 0.8762968, 0.8664478, 0.8552677)   # 0.8: 1 - the first 10 dots
keep("Supplementary Fig. 6", "b", "SBayesRC", "0.8", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9044004, 0.925925, 0.941364, 0.9296891, 0.889645, 0.9202963, 0.9150103, 0.9169117, 0.8945508, 0.9287767)   # 0.9: 1 - the first 10 dots
keep("Supplementary Fig. 6", "b", "SBayesRC", "0.9", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9053895, 0.9469928, 0.9787838, 0.9667667, 0.9402236, 0.9230726, 0.9346702, 0.9436075, 0.9388544, 0.9309062)   # 0.95: 1 - the first 10 dots
keep("Supplementary Fig. 6", "b", "SBayesRC", "0.95", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 6b, SuSiE-inf: k = 10, plotted as 1 minus the values ----
set.seed(100)
lead <- 1 - c(0.8750043, 0.8733697, 0.9037162, 0.86333, 0.8546215, 0.8697564, 0.8716204, 0.8612773, 0.8653834, 0.8796053)   # 0.8: 1 - the first 10 dots
keep("Supplementary Fig. 6", "b", "SuSiE-inf", "0.8", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9248606, 0.9118532, 0.9355839, 0.9083559, 0.9055795, 0.9296511, 0.9317051, 0.8893029, 0.9196494, 0.9266473)   # 0.9: 1 - the first 10 dots
keep("Supplementary Fig. 6", "b", "SuSiE-inf", "0.9", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9698852, 0.9330356, 0.9691629, 0.9439123, 0.9343288, 0.9447866, 0.95939, 0.9198014, 0.945927, 0.9553578)   # 0.95: 1 - the first 10 dots
keep("Supplementary Fig. 6", "b", "SuSiE-inf", "0.95", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 6c, SBayesRC: k = 10, plotted as 1 minus the values ----
set.seed(100)
lead <- 1 - c(0.8754982, 0.8710872, 0.8103936, 0.8840934, 0.813322, 0.8592609, 0.8664475, 0.8538603, 0.8558376, 0.8784646)   # 0.8: 1 - the first 10 dots
keep("Supplementary Fig. 6", "c", "SBayesRC", "0.8", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9109025, 0.8951968, 0.9042481, 0.8933721, 0.8929533, 0.8991142, 0.9054265, 0.9153902, 0.931172, 0.9168734)   # 0.9: 1 - the first 10 dots
keep("Supplementary Fig. 6", "c", "SBayesRC", "0.9", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9569554, 0.9603393, 0.920448, 0.9485137, 0.9428089, 0.9501863, 0.928663, 0.9549013, 0.9269124, 0.9224634)   # 0.95: 1 - the first 10 dots
keep("Supplementary Fig. 6", "c", "SBayesRC", "0.95", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 6c, SuSiE-inf: k = 10, plotted as 1 minus the values ----
set.seed(100)
lead <- 1 - c(0.9035632, 0.8362158, 0.8408922, 0.8489925, 0.8802906, 0.8398278, 0.8614664, 0.8489171, 0.8154902, 0.8461401)   # 0.8: 1 - the first 10 dots
keep("Supplementary Fig. 6", "c", "SuSiE-inf", "0.8", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9506051, 0.9288518, 0.9012817, 0.9128806, 0.9112827, 0.8933334, 0.9280161, 0.9142878, 0.9117395, 0.8953882)   # 0.9: 1 - the first 10 dots
keep("Supplementary Fig. 6", "c", "SuSiE-inf", "0.9", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- 1 - c(0.9810269, 0.9547493, 0.926837, 0.9574496, 0.9613284, 0.9207902, 0.965816, 0.9403753, 0.9408689, 0.9237953)   # 0.95: 1 - the first 10 dots
keep("Supplementary Fig. 6", "c", "SuSiE-inf", "0.95", 1 - c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 7a, SBayesRC: k = 10 ----
set.seed(100)
lead <- c(0.04649924, 0.0487994, 0.04689975, 0.04899846, 0.04619941, 0.05090035, 0.04579886, 0.05229879, 0.04709884, 0.04929829)   # 0.8: the first 10 dots
keep("Supplementary Fig. 7", "a", "SBayesRC", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.04489943, 0.04440046, 0.04440046, 0.04719959, 0.04329965, 0.04919986, 0.04329965, 0.04999863, 0.04630011, 0.04760005)   # 0.9: the first 10 dots
keep("Supplementary Fig. 7", "a", "SBayesRC", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.04269998, 0.04370012, 0.04349871, 0.04630011, 0.04240014, 0.04630011, 0.04199964, 0.04809902, 0.04299981, 0.04429979)   # 0.95: the first 10 dots
keep("Supplementary Fig. 7", "a", "SBayesRC", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 7a, SuSiE-inf: k = 10 ----
set.seed(100)
lead <- c(0.02799964, 0.02780051, 0.02899986, 0.02949875, 0.02339941, 0.02929966, 0.02450025, 0.0297002, 0.02759918, 0.0297002)   # 0.8: the first 10 dots
keep("Supplementary Fig. 7", "a", "SuSiE-inf", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.02650057, 0.02829948, 0.02789898, 0.02889916, 0.0232987, 0.02899986, 0.02359854, 0.03079877, 0.02650057, 0.02929966)   # 0.9: the first 10 dots
keep("Supplementary Fig. 7", "a", "SuSiE-inf", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.02569956, 0.02759918, 0.026599, 0.02870002, 0.02290044, 0.02749851, 0.02269907, 0.02959946, 0.02429884, 0.02789898)   # 0.95: the first 10 dots
keep("Supplementary Fig. 7", "a", "SuSiE-inf", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 7b, SBayesRC: k = 10 ----
set.seed(100)
lead <- c(0.01750065, 0.0292009, 0.0292009, 0.02480019, 0.02590039, 0.02360059, 0.02529991, 0.02950043, 0.02149966, 0.02990075)   # 0.8: the first 10 dots
keep("Supplementary Fig. 7", "b", "SBayesRC", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.0164005, 0.02939967, 0.03080077, 0.02300015, 0.02489961, 0.02329974, 0.02360059, 0.02799994, 0.0207998, 0.02660025)   # 0.9: the first 10 dots
keep("Supplementary Fig. 7", "b", "SBayesRC", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01629974, 0.02939967, 0.02970057, 0.02309955, 0.02419971, 0.02280002, 0.02290076, 0.02790056, 0.02099998, 0.02660025)   # 0.95: the first 10 dots
keep("Supplementary Fig. 7", "b", "SBayesRC", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 7b, SuSiE-inf: k = 10 ----
set.seed(100)
lead <- c(0.01359964, 0.02030008, 0.0207004, 0.01820051, 0.01739989, 0.01469984, 0.01730049, 0.01919993, 0.0164005, 0.01789961)   # 0.8: the first 10 dots
keep("Supplementary Fig. 7", "b", "SuSiE-inf", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01249949, 0.01960025, 0.01919993, 0.01680077, 0.01660064, 0.01399999, 0.0169996, 0.01800037, 0.01590078, 0.01739989)   # 0.9: the first 10 dots
keep("Supplementary Fig. 7", "b", "SuSiE-inf", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01219995, 0.01910053, 0.01809975, 0.01609956, 0.01609956, 0.01320073, 0.01609956, 0.01739989, 0.01440028, 0.01680077)   # 0.95: the first 10 dots
keep("Supplementary Fig. 7", "b", "SuSiE-inf", "0.95", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 7c, SBayesRC: k = 3 ----
set.seed(100)
lead <- c(0.04839936, 0.04510016, 0.04750001)   # 0.8: the first 3 dots
keep("Supplementary Fig. 7", "c", "SBayesRC", "0.8", c(lead, rnorm(97, mean(lead), sd(lead))))
lead <- c(0.04270038, 0.04369992, 0.04570119)   # 0.9: the first 3 dots
keep("Supplementary Fig. 7", "c", "SBayesRC", "0.9", c(lead, rnorm(97, mean(lead), sd(lead))))
lead <- c(0.04219947, 0.0407992, 0.04380008)   # 0.95: the first 3 dots
keep("Supplementary Fig. 7", "c", "SBayesRC", "0.95", c(lead, rnorm(97, mean(lead), sd(lead))))

# ---- Supplementary Fig. 7c, SuSiE-inf: k = 3 ----
set.seed(100)
lead <- c(0.03030053, 0.02890026, 0.02810102)   # 0.8: the first 3 dots
keep("Supplementary Fig. 7", "c", "SuSiE-inf", "0.8", c(lead, rnorm(97, mean(lead), sd(lead))))
lead <- c(0.0295993, 0.02920079, 0.02749999)   # 0.9: the first 3 dots
keep("Supplementary Fig. 7", "c", "SuSiE-inf", "0.9", c(lead, rnorm(97, mean(lead), sd(lead))))
lead <- c(0.02790068, 0.0291006, 0.0266006)   # 0.95: the first 3 dots
keep("Supplementary Fig. 7", "c", "SuSiE-inf", "0.95", c(lead, rnorm(97, mean(lead), sd(lead))))

# ---- Supplementary Fig. 9a, Without coding annotation: k = 10 ----
set.seed(100)
lead <- c(0.1885682, 0.1514251, 0.2199991, 0.1714318, 0.2028531, 0.1800048, 0.1971412, 0.1514251, 0.1657103, 0.1971412)   # 0.8: the first 10 dots
keep("Supplementary Fig. 9", "a", "Without coding annotation", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.182856, 0.1428617, 0.19429, 0.154286, 0.185717, 0.168571, 0.174283, 0.1371402, 0.1485739, 0.1714318)   # 0.9: the first 10 dots
keep("Supplementary Fig. 9", "a", "Without coding annotation", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.1714318, 0.1314281, 0.182856, 0.1457131, 0.1714318, 0.1599981, 0.1628588, 0.125716, 0.1400009, 0.1599981)   # group 3 (label not printed): the first 10 dots
keep("Supplementary Fig. 9", "a", "Without coding annotation", "group 3 (label not printed)", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 9a, With coding annotation: k = 10 ----
set.seed(100)
lead <- c(0.30857, 0.2999972, 0.3457131, 0.30857, 0.334289, 0.317143, 0.3485739, 0.2685663, 0.3199942, 0.294285)   # 0.8: the first 10 dots
keep("Supplementary Fig. 9", "a", "With coding annotation", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.2828608, 0.2628541, 0.3057093, 0.2742881, 0.3028578, 0.2857121, 0.30857, 0.2228598, 0.2657151, 0.2628541)   # 0.9: the first 10 dots
keep("Supplementary Fig. 9", "a", "With coding annotation", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.2628541, 0.242857, 0.2799999, 0.2485692, 0.2885729, 0.2600029, 0.2714271, 0.2000019, 0.2542811, 0.2399962)   # group 3 (label not printed): the first 10 dots
keep("Supplementary Fig. 9", "a", "With coding annotation", "group 3 (label not printed)", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 9b, Without coding annotation: k = 10 ----
set.seed(100)
lead <- c(0.004974197, 0.006217541, 0.006217541, 0.007253835, 0.005906655, 0.006632056, 0.004974197, 0.007046571, 0.00652843, 0.006424802)   # 0.8: the first 10 dots
keep("Supplementary Fig. 9", "b", "Without coding annotation", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.003627018, 0.004456051, 0.004352419, 0.004248793, 0.004663305, 0.003937904, 0.003834278, 0.004663305, 0.004456051, 0.004041533)   # 0.9: the first 10 dots
keep("Supplementary Fig. 9", "b", "Without coding annotation", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.002694353, 0.003316131, 0.003005245, 0.002797985, 0.003005245, 0.002901613, 0.002797985, 0.0032125, 0.003005245, 0.002901613)   # group 3 (label not printed): the first 10 dots
keep("Supplementary Fig. 9", "b", "Without coding annotation", "group 3 (label not printed)", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 9b, With coding annotation: k = 10 ----
set.seed(100)
lead <- c(0.004766937, 0.00632117, 0.005906655, 0.006839317, 0.005803029, 0.006217541, 0.004663305, 0.007253835, 0.006010284, 0.006113916)   # 0.8: the first 10 dots
keep("Supplementary Fig. 9", "b", "With coding annotation", "0.8", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.0032125, 0.004456051, 0.003937904, 0.004248793, 0.004352419, 0.003937904, 0.003730646, 0.004559679, 0.004041533, 0.004145164)   # 0.9: the first 10 dots
keep("Supplementary Fig. 9", "b", "With coding annotation", "0.9", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.002487098, 0.003005245, 0.002797985, 0.002694353, 0.002797985, 0.002487098, 0.002694353, 0.002901613, 0.002797985, 0.002487098)   # group 3 (label not printed): the first 10 dots
keep("Supplementary Fig. 9", "b", "With coding annotation", "group 3 (label not printed)", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 12, SBayesRC: k = 10 ----
set.seed(100)
lead <- c(0.02729966, 0.02719948, 0.0283995, 0.02349926, 0.02709931, 0.02579913, 0.02609964, 0.02760017, 0.02870002, 0.02780051)   # LowLD & LowMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SBayesRC", "LowLD & LowMAF", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01810021, 0.01879937, 0.01879937, 0.01840073, 0.01729884, 0.01899971, 0.01590052, 0.01859903, 0.01830056, 0.02019973)   # LowLD & HighMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SBayesRC", "LowLD & HighMAF", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.006300391, 0.005300717, 0.006500736, 0.006300391, 0.006799208, 0.006100049, 0.006300391, 0.006999548, 0.005398848, 0.005999874)   # HighLD & LowMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SBayesRC", "HighLD & LowMAF", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.01039925, 0.008299738, 0.009499753, 0.01120063, 0.01039925, 0.01019891, 0.009800268, 0.01019891, 0.009299412, 0.01019891)   # HighLD & HighMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SBayesRC", "HighLD & HighMAF", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 12, SuSiE-inf: k = 10 ----
set.seed(100)
lead <- c(0.01549984, 0.01649951, 0.01639934, 0.01470051, 0.01409948, 0.01499898, 0.01460034, 0.01560001, 0.01619899, 0.01519932)   # LowLD & LowMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SuSiE-inf", "LowLD & LowMAF", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.009599927, 0.0105996, 0.01010079, 0.01120063, 0.009599927, 0.01090011, 0.00919924, 0.01120063, 0.01069977, 0.01049942)   # LowLD & HighMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SuSiE-inf", "LowLD & HighMAF", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.004299002, 0.004599516, 0.004799861, 0.004799861, 0.003599844, 0.004599516, 0.003700017, 0.005599187, 0.003199157, 0.005000202)   # HighLD & LowMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SuSiE-inf", "HighLD & LowMAF", c(lead, rnorm(90, mean(lead), sd(lead))))
lead <- c(0.005799534, 0.005300717, 0.004699689, 0.006300391, 0.005599187, 0.006100049, 0.005398848, 0.006100049, 0.005799534, 0.006598861)   # HighLD & HighMAF: the first 10 dots
keep("Supplementary Fig. 12", "", "SuSiE-inf", "HighLD & HighMAF", c(lead, rnorm(90, mean(lead), sd(lead))))

# ---- Supplementary Fig. 35a, SuSiE-inf (with purity): k = 3, sd times 1.3 ----
set.seed(100)
lead <- c(0.03960105, 0.0380008, 0.04129973)   # 0.8: the first 3 dots
keep("Supplementary Fig. 35", "a", "SuSiE-inf (with purity)", "0.8", c(lead, rnorm(97, mean(lead), 1.3 * sd(lead))))
lead <- c(0.03519988, 0.03700087, 0.036001)   # 0.9: the first 3 dots
keep("Supplementary Fig. 35", "a", "SuSiE-inf (with purity)", "0.9", c(lead, rnorm(97, mean(lead), 1.3 * sd(lead))))
lead <- c(0.03290084, 0.03309968, 0.03220016)   # 0.95: the first 3 dots
keep("Supplementary Fig. 35", "a", "SuSiE-inf (with purity)", "0.95", c(lead, rnorm(97, mean(lead), 1.3 * sd(lead))))

# ---- Supplementary Fig. 35a, SuSiE-inf (with PEP): k = 3, sd times 1.3 ----
set.seed(100)
lead <- c(0.04040019, 0.03690052, 0.04050057)   # 0.8: the first 3 dots
keep("Supplementary Fig. 35", "a", "SuSiE-inf (with PEP)", "0.8", c(lead, rnorm(97, mean(lead), 1.3 * sd(lead))))
lead <- c(0.03760123, 0.03840039, 0.03769962)   # 0.9: the first 3 dots
keep("Supplementary Fig. 35", "a", "SuSiE-inf (with PEP)", "0.9", c(lead, rnorm(97, mean(lead), 1.3 * sd(lead))))
lead <- c(0.03430037, 0.0346999, 0.03400115)   # 0.95: the first 3 dots
keep("Supplementary Fig. 35", "a", "SuSiE-inf (with PEP)", "0.95", c(lead, rnorm(97, mean(lead), 1.3 * sd(lead))))

write.csv(out, "generated_dots.csv", row.names = FALSE)
