# İstatistik — Ders Kitabı, Bölüm 2: Ölçme Düzeyleri, Veri Türleri ve Örnekleme
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- Aynı seçim ----
set.seed(2026)
d$id <- seq_len(nrow(d))
pick <- c(GP = 35, MS = 5)
secim <- unlist(lapply(names(pick), function(s)
           sample(d$id[d$school == s], pick[s])))
d$secildi <- d$id %in% secim
table(d$school, d$secildi)
