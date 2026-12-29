# İstatistik — Ders Kitabı, Bölüm 15: İki Yönlü (Faktöriyel) Varyans Analizi
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
library(car)
options(contrasts = c("contr.sum", "contr.poly"))  # Tip III için gerekli
m <- aov(G3 ~ factor(sex) * factor(Medu), data = d)
Anova(m, type = 3)
interaction.plot(d$Medu, d$sex, d$G3)
TukeyHSD(aov(G3 ~ factor(pmax(Medu, 1)), data = d))
options(contrasts = c("contr.treatment", "contr.poly"))  # varsayılana dön
