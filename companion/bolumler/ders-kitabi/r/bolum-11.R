# İstatistik — Ders Kitabı, Bölüm 11: Korelasyon: İlişkinin Yönü ve Büyüklüğü
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
cor.test(d$G1, d$G3)                          # Pearson, Fisher z GA
cor.test(d$studytime, d$G3, method = "spearman", exact = FALSE)
with(subset(d, G3 > 0), cor(G1, G3))          # sıfırlar hariç: 0.892
