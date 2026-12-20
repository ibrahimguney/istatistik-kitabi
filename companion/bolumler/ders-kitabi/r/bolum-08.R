# İstatistik — Ders Kitabı, Bölüm 8: Etki Büyüklüğü, Güven Aralığı ve p-Değerini Birlikte Yorumlamak
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- R ----
vars <- c("romantic","address","paid","sex","internet","school","famsup","activities")
p <- sapply(vars, function(v) t.test(G3 ~ get(v), data = d)$p.value)
round(cbind(p, holm = p.adjust(p, "holm"), BH = p.adjust(p, "BH")), 3)
