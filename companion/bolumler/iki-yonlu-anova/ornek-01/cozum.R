# İki yönlü (faktöriyel) ANOVA — cinsiyet x annenin eğitimi, G3
# Bu klasörde çalıştırın:  Rscript cozum.R
# Tip III için car paketi gerekir: install.packages("car")
d <- read.csv("veri.csv")
stopifnot(identical(names(d), c("id", "sex", "Medu", "G3")), !anyNA(d))
d$sex  <- factor(d$sex, levels = c("F", "M"))
d$Medu <- factor(d$Medu, levels = 0:4)

# Hücre ve marjinal ortalamalar
print(with(d, tapply(G3, list(Medu, sex), mean)))
print(table(d$Medu, d$sex))

# Tek yönlü: yalnız cinsiyet (F = 4,25; p = 0,040)
print(summary(aov(G3 ~ sex, data = d)))

# İki yönlü, Tip III (SPSS UNIANOVA ile aynı)
options(contrasts = c("contr.sum", "contr.poly"))
m <- lm(G3 ~ sex * Medu, data = d)
a <- car::Anova(m, type = 3)
print(a)
sse <- a["Residuals", "Sum Sq"]
print(round(a[c("sex", "Medu", "sex:Medu"), "Sum Sq"] /
            (a[c("sex", "Medu", "sex:Medu"), "Sum Sq"] + sse), 4))   # kısmi eta-kare
print(summary(m)$r.squared)

# Duyarlılık: Medu 0 (n = 3) Medu 1 ile birleştirilir
d$Medu4 <- factor(pmax(as.integer(as.character(d$Medu)), 1))
m2 <- lm(G3 ~ sex * Medu4, data = d)
print(car::Anova(m2, type = 3))
print(car::leveneTest(G3 ~ sex * Medu4, data = d, center = median))
print(TukeyHSD(aov(G3 ~ Medu4, data = d)))

# Etkileşim grafiği
with(subset(d, Medu != "0"), interaction.plot(droplevels(Medu), sex, G3,
     xlab = "Annenin eğitimi", ylab = "Ortalama G3", trace.label = "Cinsiyet"))
