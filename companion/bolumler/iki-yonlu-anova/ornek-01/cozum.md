# Örnek 01 — adım adım çözüm

1. **Hücreleri inceleyin.** 2 × 5 = 10 hücre vardır. Medu = 0 hücrelerinde yalnız
   2 kız ve 1 erkek öğrenci bulunur; desen dengesizdir.
2. **Etkileşim grafiğini çizin** (`ciktilar/python/etkilesim.png`). Her iki
   cinsiyette not, anne eğitimiyle artar; çizgiler kesişmez, kabaca paraleldir.
3. **Önce etkileşimi sınayın:** F(4, 385) = 0,42, p = 0,795. Etkileşim yoktur;
   ana etkiler yorumlanabilir.
4. **Ana etkiler:** Annenin eğitimi anlamlıdır, F(4, 385) = 5,87, p < 0,001,
   kısmi η² = 0,057. Cinsiyet anlamlı değildir, F(1, 385) = 1,11, p = 0,293.
5. **Tek yönlü sonuçla karşılaştırın.** Yalnız cinsiyet sınandığında
   F(1, 393) = 4,25, p = 0,040'tır. Tip III sınaması cinsiyet etkisini anne
   eğitimine göre düzeltir; ayrıca ağırlıksız hücre ortalamaları kullanıldığından
   çok küçük Medu = 0 hücresi sonucu orantısız etkiler.
6. **Duyarlılık analizi.** Medu = 0, Medu = 1 ile birleştirildiğinde etkileşim
   F(3, 387) = 0,50, p = 0,682; anne eğitimi F(3, 387) = 6,82, p < 0,001;
   cinsiyet F(1, 387) = 2,76, p = 0,097 olur. Levene (medyan) F = 0,22, p = 0,981.
7. **Tukey HSD (dört düzey):** yalnız yükseköğretim–ilkokul (fark 2,88;
   %95 GA [1,10; 4,66]) ve yükseköğretim–ortaokul (2,04; [0,51; 3,56]) farkları
   anlamlıdır.
8. **Raporlayın** (APA 7): etkileşim, iki ana etki, kısmi η², hücre büyüklükleri,
   Tukey sonuçları ve duyarlılık analizi birlikte verilir.
