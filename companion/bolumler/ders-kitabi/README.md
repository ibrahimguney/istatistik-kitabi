# İstatistik — Ders Kitabı (17 bölüm): kitap uygulamaları

**Paket kodu: `ders-kitabi`.** Kitaptaki bütün IBM SPSS sözdizimi blokları ve
R kodları bölüm bölüm, kitapta kullanılan veri dosyalarıyla birlikte.

## Klasörler

- `veri/` — kitabın veri dosyaları
  - `student-mat.csv`: Student Performance, matematik dosyası (395 öğrenci, 33 değişken;
    noktalı virgülle ayrılmış özgün UCI dosyası). Cortez, P. (2008). *Student Performance*
    [Veri seti]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T — CC BY 4.0.
  - `hsb2.csv`, `hsb2.sav`: High School and Beyond araştırmasının 200 öğrencilik alt örneklemi
    (Bölüm 13, 14 ve 16'daki SPSS çıktıları ve ekran görüntüleri). Kaynak: UCLA Statistical
    Methods and Data Analytics, https://stats.oarc.ucla.edu/
  - `PlantGrowth.csv`: Dobson (1983) bitki büyümesi deneyi (Bölüm 10).
  - `b04.csv`: Bölüm 5'teki 2000 tekrarlı örnekleme benzetimi (G3'ten yerine koyarak 5 ve 30 çekimin ortalamaları).
  - `veri-sozlugu.csv`: hsb2 değişkenleri ve dosya açıklamaları.
- `sozdizimi/` — `B01.sps.txt` … `B17.sps.txt`: kitaptaki SPSS sözdizimi, kitaptaki sırayla.
  Uzantıyı `.sps` yapın; çalışma dizinini `veri/` klasörü olarak ayarlayın.
  Bütün Student Performance uygulamaları önce `B01` ile veriyi açar
  (`DATASET NAME StudentMath`). Bölüm 7 ve 8'de ayrı SPSS bloğu yoktur.
- `r/` — `bolum-01.R` … `bolum-17.R`: kitaptaki R kodları.

Bölüm 15'in ayrıntılı, kontrollü uygulaması ayrıca
[`iki-yonlu-anova`](../iki-yonlu-anova/README.md) paketindedir.

Kodlar kitap metninden doğrudan aktarılmıştır; kitaptaki sayısal sonuçlar
Python ile yeniden hesaplanmış ve SPSS çıktılarıyla karşılaştırılmıştır.
Bu dosyaların her yazılımda ayrıca çalıştırılarak denetlenmesi önerilir.
