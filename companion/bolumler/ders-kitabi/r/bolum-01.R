# İstatistik — Ders Kitabı, Bölüm 1: İstatistiksel Düşünme, Veri ve Araştırma Süreci
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- Aynı denetim ----
d <- read.csv("student-mat.csv", sep = ";")
str(d)                              # 395 gözlem, 33 değişken
d$studytime <- factor(d$studytime, levels = 1:4, ordered = TRUE)
d$pass10 <- as.integer(d$G3 >= 10)
sapply(d[c("age", "absences", "G1", "G2", "G3")],
       function(x) c(n = sum(!is.na(x)), M = mean(x), SD = sd(x),
                     min = min(x), max = max(x)))
