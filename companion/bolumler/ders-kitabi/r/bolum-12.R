# İstatistik — Ders Kitabı, Bölüm 12: Basit Doğrusal Regresyon
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
m <- lm(G3 ~ G1, data = d)
summary(m); confint(m)
predict(m, data.frame(G1 = 10), interval = "confidence")
predict(m, data.frame(G1 = 10), interval = "prediction")
plot(fitted(m), rstandard(m))                 # artık grafiği
m0 <- lm(G3 ~ G1, data = subset(d, G3 > 0))   # duyarlılık
summary(m0); confint(m0)
