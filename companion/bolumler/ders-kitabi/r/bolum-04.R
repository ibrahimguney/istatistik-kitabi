# İstatistik — Ders Kitabı, Bölüm 4: Normal Dağılım, Standart Puanlar ve Olasılık
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
z <- as.numeric(scale(d$G3))        # (x - ortalama) / sd
pnorm(15, mean(d$G3), sd(d$G3))     # normal model: 0.841
mean(d$G3 <= 15)                    # gözlenen oran: 0.899
qqnorm(d$G3); qqline(d$G3)
shapiro.test(d$G3)
