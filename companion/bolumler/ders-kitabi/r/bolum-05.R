# İstatistik — Ders Kitabı, Bölüm 5: Örnekleme Değişkenliği, Dağılımlar ve Standart Hata
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
set.seed(2026)
ort <- replicate(5000, mean(rnorm(25, mean = 50, sd = 10)))
c(mean(ort), sd(ort))      # yaklaşık 50 ve 2
hist(ort)

# ---- Aynı mantığı yeniden üretmek ----
set.seed(2026)
ort5  <- replicate(2000, mean(sample(d$G3, 5,  replace = TRUE)))
ort30 <- replicate(2000, mean(sample(d$G3, 30, replace = TRUE)))
c(sd(ort5), sd(ort30))   # kuramsal: 2.05 ve 0.84
