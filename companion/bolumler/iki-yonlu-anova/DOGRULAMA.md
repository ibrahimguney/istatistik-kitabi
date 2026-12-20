# İki yönlü ANOVA doğrulama kaydı

Tarih: 20 Aralık 2026. Ders kitabı (17 bölümlük sürüm) Bölüm 15.

## Çalıştırılarak doğrulananlar

- `python cozum.py --check`: 90 sayısal değer `beklenen-sonuclar.csv` ile eşleşti
  (pandas, SciPy, statsmodels; Tip III, toplam-sıfır kontrastları).
- Tip III kareler toplamları, F ve p değerleri, R² ve tek yönlü cinsiyet sonucu
  yazarın IBM SPSS çıktısıyla (Tests of Between-Subjects Effects) üç ondalığa kadar
  aynıdır: cinsiyet 22,175 / 1,110 / ,293; Medu 468,556 / 5,866 / ,000;
  etkileşim 33,407 / ,418 / ,795; hata 7688,072 (sd 385); R² = ,070.

## Henüz yapılmayanlar

- `cozum.R` bu ortamda çalıştırılmadı (R kurulu değil); kodun beklenen
  çıktıları README'deki tabloyla karşılaştırılmalıdır.
- `analiz.sps.txt` sözdizimi SPSS'te bu dosyayla yeniden çalıştırılmadı;
  karşılaştırma yazarın aynı veriyle aldığı çıktıya dayanır.
