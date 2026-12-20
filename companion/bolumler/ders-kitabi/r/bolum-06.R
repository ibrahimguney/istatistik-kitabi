# İstatistik — Ders Kitabı, Bölüm 6: Nokta Tahmini, Güven Aralıkları ve Belirsizlik
# Kitaptaki R kodları, kitaptaki sırayla. Çalışma dizini: ../veri
# d <- read.csv("student-mat.csv", sep = ";")   # Student Performance (matematik)
# hsb2 <- read.csv("hsb2.csv")                   # High School and Beyond (200 öğrenci)

# ---- Özetlerden aralık ve Wilson aralığı ----
n <- 120; m <- 43.6; s <- 9.8
m + c(-1, 1) * qt(0.975, n - 1) * s / sqrt(n)   # 41.83 45.37
prop.test(36, 120, correct = FALSE)$conf.int     # Wilson: 0.225 0.387

# ---- R ----
t.test(d$G3)$conf.int                                  # 9.96 10.87
prop.test(sum(d$pass10), nrow(d), correct = FALSE)$conf.int  # 0.623 0.715
