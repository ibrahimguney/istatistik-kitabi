# İstatistik — Ders Kitabı, Bölüm 3: Verilerin Grafiksel ve Sayısal Betimlenmesi
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
summary(d[c("G3", "absences")])      # Min, Q1, Medyan, Ort., Q3, Maks
sapply(d[c("G3", "absences")], sd)
hist(d$G3, breaks = seq(-0.5, 20.5, 1))
boxplot(G3 ~ school, data = d)
