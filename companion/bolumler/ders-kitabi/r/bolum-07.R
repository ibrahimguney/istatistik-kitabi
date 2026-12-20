# İstatistik — Ders Kitabı, Bölüm 7: Hipotez Testlerinin Mantığı ve Hata Türleri
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- Önceden güç analizi ----
power.t.test(delta = 0.5, sd = 1, sig.level = 0.05, power = 0.80)
# n = 63.8 -> grup başına 64 kişi
