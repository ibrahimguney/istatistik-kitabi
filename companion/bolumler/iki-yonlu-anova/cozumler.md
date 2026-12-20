# İki yönlü ANOVA alıştırmalarının yanıtları

1. **Ölçüt:** Ana etki, bir faktörün diğer faktörün düzeyleri üzerinden ortalanmış etkisidir. Etkileşim ise bir faktörün etkisinin diğer faktörün düzeyine göre değişmesidir.
2. N = 90. A: 1; B: 2; A×B: 2; hata: 90 − 6 = 84; toplam: 89.
3. Bütün marjinal ortalamalar 12,5'tir; ana etki yoktur. A'nın etkisi B1'de +5, B2'de −5 olduğundan çizgiler kesişir: tam (çapraz) etkileşim vardır. Ana etkilerin olmaması “A etkisizdir” anlamına gelmez.
4. η²p = 60 / (60 + 540) = 0,10.
5. F = 22,175 / 19,969 = 1,110; sd = (1, 385).
6. **Ölçüt:** (1) Tip III sınaması cinsiyet etkisini anne eğitimine ve etkileşime göre düzeltir; dengesiz desende iki faktör ilişkilidir. (2) Çok küçük hücreler (Medu = 0, n = 3) ağırlıksız hücre ortalamaları yoluyla sonucu orantısız etkiler; duyarlılık analizinde p = 0,097 olmuştur.
7. **Ölçüt:** Etkileşim anlamlı olduğundan ana etkiler tek başına yorumlanmaz. Etkileşim grafiği ve basit etkiler (bir faktörün diğerinin her düzeyindeki etkisi, düzeltilmiş karşılaştırmalarla) incelenir.
8. **Ölçüt:** 2×3 faktöriyel desen; hipotezler okul türü ana etkisi, sınıf düzeyi ana etkisi ve etkileşimdir. Hücre büyüklükleri, kısmi eta-kare, etkileşim grafiği, gerekirse basit etkiler ve Tukey karşılaştırmaları raporlanır; ön test denetimi için ANCOVA düşünülebilir.
9. `summary(aov())` Tip I (sıralı) kareler toplamı verir; dengesiz desende sonuç değişkenlerin modele giriş sırasına bağlıdır. SPSS UNIANOVA varsayılan olarak Tip III kullanır; R'de `contr.sum` kontrastları ile `car::Anova(type = 3)` gerekir.
