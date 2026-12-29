# İstatistik — Ders Kitabı, Bölüm 13: Bütünleştirici Veri Analizi ve Bilimsel Raporlama
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
wilcox.test(G3 ~ school, data = d)       # W = 8956; diğer grup için U = 7098
wilcox.test(d$G2, d$G1, paired = TRUE)                 # Wilcoxon
kruskal.test(G3 ~ factor(studytime), data = d)
oneway.test(G3 ~ factor(studytime), data = d)          # Welch ANOVA
friedman.test(as.matrix(d[, c("G1", "G2", "G3")]))

# ---- psych paketiyle alfa ve omega ----
library(psych)
E <- na.omit(bfi[, c("E1","E2","E3","E4","E5")])        # 2713 tam gözlem
alpha(E, keys = c("E1","E2"))                           # ters maddeler
omega(E, nfactors = 1)                                  # tek faktörlü omega
