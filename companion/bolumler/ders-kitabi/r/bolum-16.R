# İstatistik — Ders Kitabı, Bölüm 16: Çoklu Doğrusal Regresyon
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
hsb2 <- read.csv("hsb2.csv")
m1 <- lm(math ~ read + write, data = hsb2)
m2 <- update(m1, . ~ . + science)
summary(m1); confint(m1); anova(m1, m2)        # artımlı F testi
car::vif(m2)
summary(lm(math ~ read + write + science + female + factor(prog),
           data = hsb2))
plot(fitted(m1), rstandard(m1)); max(cooks.distance(m1))
