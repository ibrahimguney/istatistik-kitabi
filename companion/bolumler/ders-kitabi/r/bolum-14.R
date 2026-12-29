# İstatistik — Ders Kitabı, Bölüm 14: Kategorik Veriler ve Ki-Kare Testleri
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
tab <- table(d$sex, d$studytime)
ct  <- chisq.test(tab, correct = FALSE)
ct; ct$expected; ct$stdres                 # beklenen ve düzeltilmiş artıklar
sqrt(ct$statistic / sum(tab))              # Cramér V (min(r-1, c-1) = 1)
fisher.test(table(d$higher, d$G3 >= 10))
hsb2 <- read.csv("hsb2.csv")
chisq.test(table(hsb2$prog))               # uyum iyiliği, eşit oranlar
