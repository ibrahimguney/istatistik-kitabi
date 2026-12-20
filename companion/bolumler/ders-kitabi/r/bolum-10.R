# İstatistik — Ders Kitabı, Bölüm 10: Varyans Analizi ve Grup Karşılaştırmaları
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
data(PlantGrowth)
summary(aov(weight ~ group, data = PlantGrowth))   # F(2, 27) = 4.85
oneway.test(weight ~ group, data = PlantGrowth)    # Welch F
TukeyHSD(aov(weight ~ group, data = PlantGrowth))
kruskal.test(weight ~ group, data = PlantGrowth)
