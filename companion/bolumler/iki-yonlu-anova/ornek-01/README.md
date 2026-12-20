# Örnek 01 — Cinsiyet ve annenin eğitimine göre yıl sonu notu

Ders kitabı **Bölüm 15 — İki Yönlü (Faktöriyel) Varyans Analizi**, Kısım 15.4
(gerçek veri laboratuvarı).

## Veri

`veri.csv`, Student Performance veri setinin matematik dosyasından (395 öğrenci)
seçilmiş dört sütundur: yapay sıra numarası `id`, `sex` (F/M), `Medu`
(annenin eğitimi, 0–4) ve `G3` (yıl sonu notu, 0–20). Sıfır notlar kaynakta
olduğu gibi korunmuştur; boş hücre yoktur. Değişken tanımları `veri-sozlugu.csv`
dosyasındadır.

Kaynak: Cortez, P. (2008). *Student Performance* [Veri seti]. UCI Machine
Learning Repository. https://doi.org/10.24432/C5TG7T — Lisans: CC BY 4.0.

## Çalıştırma

```bash
python cozum.py --check --grafik
Rscript cozum.R
```

Python için NumPy, pandas, SciPy ve statsmodels (grafik için Matplotlib)
gerekir. R'de Tip III kareler toplamı için `car` paketi kullanılır.
SPSS'te çalışma dizinini bu klasör yapın, `analiz.sps.txt` dosyasını
`analiz.sps` adıyla kopyalayıp çalıştırın. Menü karşılığı:
Analyze > General Linear Model > Univariate.

`--check`, 90 değeri etiket ve sırasıyla birlikte `beklenen-sonuclar.csv` ile
karşılaştırır (bağıl tolerans 1e-6; statsmodels'in üç basamağa yuvarladığı
Tukey değerlerinde 1e-3).

## Beklenen başlıca sonuçlar

| Etki | SS (Tip III) | sd | F | p | kısmi η² |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cinsiyet | 22,175 | 1 | 1,110 | 0,293 | 0,003 |
| Annenin eğitimi | 468,556 | 4 | 5,866 | < 0,001 | 0,057 |
| Cinsiyet × eğitim | 33,407 | 4 | 0,418 | 0,795 | 0,004 |
| Hata | 7688,072 | 385 | | | |

R² = 0,070 (düzeltilmiş 0,049). Yalnız cinsiyetle tek yönlü analizde
F(1, 393) = 4,25, p = 0,040 bulunur; farkın nedeni dengesiz desen ve
Medu = 0 hücresinin çok küçük olmasıdır (n = 3). Bu değerler yazarın
IBM SPSS çıktısıyla aynıdır.
