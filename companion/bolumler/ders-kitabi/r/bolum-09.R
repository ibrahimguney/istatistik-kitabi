# İstatistik — Ders Kitabı, Bölüm 9: Ortalamaların Karşılaştırılması: t Testleri
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
t.test(d$G3, mu = 10)                         # tek örneklem
t.test(G3 ~ school, data = d)                 # Welch (R varsayılanı)
t.test(d$G2, d$G1, paired = TRUE)             # G2 - G1
