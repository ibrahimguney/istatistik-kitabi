# İstatistik — Ders Kitabı, Bölüm 11: Korelasyon: İlişkinin Yönü ve Büyüklüğü
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- Uyku–stres verisi ----
uyku  <- c(4.5, 5.0, 5.2, 5.5, 5.8, 6.0, 6.1, 6.3, 6.5, 6.7,
           6.8, 7.0, 7.1, 7.3, 7.5, 7.6, 7.8, 8.0, 8.2, 8.5)
stres <- c(68, 52, 75, 60, 66, 48, 70, 55, 64, 58,
           45, 62, 53, 46, 60, 43, 55, 49, 57, 40)
cor.test(uyku, stres)                                    # r = -0.585
cor.test(uyku, stres, method = "spearman", exact = FALSE)
summary(lm(stres ~ uyku))                                # Bölüm 12

# ---- R ----
cor.test(d$G1, d$G3)                          # Pearson, Fisher z GA
cor.test(as.numeric(d$studytime), d$G3, method = "spearman", exact = FALSE)
with(subset(d, G3 > 0), cor(G1, G3))          # sıfırlar hariç: 0.892
