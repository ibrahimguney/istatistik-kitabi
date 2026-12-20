# İstatistik — Ders Kitabı, Bölüm 17: Bootstrap ve Rastgeleleştirme Yöntemleri
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
set.seed(2026); B <- 10000
boot_mean <- replicate(B, mean(sample(d$G3, replace = TRUE)))
sd(boot_mean); quantile(boot_mean, c(.025, .975))
library(boot)                                  # BCa aralığı
b <- boot(d$absences, function(x, i) median(x[i]), R = B)
boot.ci(b, type = c("perc", "bca")); table(b$t)
obs  <- diff(tapply(d$G3, d$sex, mean))         # permütasyon testi
perm <- replicate(B, diff(tapply(d$G3, sample(d$sex), mean)))
mean(abs(perm) >= abs(obs))
