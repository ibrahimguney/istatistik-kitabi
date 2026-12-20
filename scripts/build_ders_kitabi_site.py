# Ders kitabı (İstatistik — Ders Kitabı, 17 bölüm + ekler) sayfaları.
# build_student_site.py tarafından çalıştırılır (ROOT, GH, e, shell, KITAP tanımlıdır).
# Bölüm sırası ve başlıkları web/ders-kitabi.json dosyasından gelir.
# QR kodları: https://ibrahimguney.github.io/istatistik-kitabi/kitap/bNN/

PARCALAR = {1: 'I. Kısım · Veri, araştırma ve betimleme', 4: 'II. Kısım · Olasılık, örnekleme ve tahmin',
            7: 'III. Kısım · Çıkarım ve grup karşılaştırmaları', 11: 'IV. Kısım · İlişki, modelleme ve bütünleştirici uygulama',
            14: 'V. Kısım · Genişletilmiş yöntemler'}
KISA = ['Veri ve betimleme', 'Örnekleme ve tahmin', 'İstatistiksel çıkarım', 'İlişki ve modelleme', 'Genişletilmiş yöntemler', 'Ekler']


def kisim(n):
    return 0 if n <= 3 else 1 if n <= 6 else 2 if n <= 10 else 3 if n <= 13 else 4


# Her bölümün eşlikçi uygulama paketleri (companion/bolumler/<paket>)
PAKET = {1: ['b01'], 2: ['b02', 'b06'], 3: ['b03'], 4: ['b05'], 5: ['b04', 'b05'], 6: ['b07', 'b08'],
         7: ['b10'], 8: ['b09'], 9: ['b11'], 10: ['anova'], 11: ['b13'], 12: ['b13'],
         13: ['nonparametrik', 'guvenirlik', 'laboratuvar'], 14: ['b12'], 15: ['iki-yonlu-anova'],
         16: ['coklu-regresyon'], 17: ['bootstrap']}
EKLER = [('e1', 'Eksik veri ve veri kalitesi', ['eksik-veri'],
          'Ders kitabının ana bölümlerinde yer almayan, önceki birleşik düzenin 3. bölümü. Eksik veri mekanizmaları (MCAR, MAR, MNAR), silme, çoklu atama ve duyarlılık analizi.'),
         ('e2', 'Genel değerlendirme ve yöntem seçimi', ['b14'],
          'Önceki birleşik düzenin son bölümü. Yöntem seçimi ve genel sınava hazırlık için tekrar soruları; ders kitabının Ek D bölümüyle birlikte kullanılabilir.')]
DK = 'companion/bolumler/ders-kitabi'


def dosya(path, label, pre):
    assert (ROOT / path).is_file(), path
    return f'<a class="resource" download href="{pre}{path}">{e(label)} <span>↓</span></a>'


def paket_paneli(package, pre, hedef):
    base = f'companion/bolumler/{package}'
    example = base + '/ornek-01'
    h = f'<section class="panel"><p class="eyebrow">UYGULAMA PAKETİ · {package.upper()}</p><h2>Veriden yoruma</h2><p class="note">'
    if package in ['iki-yonlu-anova', 'eksik-veri', 'nonparametrik', 'guvenirlik', 'laboratuvar']:
        h += f'Bu paket {hedef} doğrudan eşlik eder.'
    else:
        h += f'Paket içindeki bölüm numaraları önceki kitap düzenine aittir; içerik {hedef} konusunu destekler.'
    h += '</p>'
    if (ROOT / 'downloads' / f'{package}.zip').is_file():
        h += dosya(f'downloads/{package}.zip', 'Tüm paketi indir · ZIP', pre)
    h += '<div class="resources">'
    for fn, label in [('veri.csv', 'Veri seti · CSV'), ('esli.csv', 'Eşleştirilmiş farklar · CSV'), ('uc-grup.csv', 'Üç grup verisi · CSV'),
                      ('guvenirlik.csv', 'Kitap kodu için veri · CSV'), ('veri-sozlugu.csv', 'Değişken sözlüğü · CSV'),
                      ('beklenen-sonuclar.csv', 'Beklenen sonuçlar · CSV'), ('cozum.py', 'Python kodu · .py'), ('cozum.R', 'R kodu · .R'),
                      ('analiz.sps.txt', 'SPSS sözdizimi · .sps.txt')]:
        if (ROOT / example / fn).is_file():
            h += dosya(example + '/' + fn, label, pre)
    h += '</div>'
    if (ROOT / example / 'README.md').exists():
        h += ghlink(example + '/README.md', 'Örneğin verisi ve çalıştırma rehberi')
    h += f'<a class="resource" href="{GH}/tree/main/{example}">Örneğin tüm dosyaları <span>↗</span></a>'
    if (ROOT / base / 'alistirmalar.md').exists():
        h += '<h3>Kendin dene</h3>' + ghlink(base + '/alistirmalar.md', 'Alıştırmaları aç')
    h += '<details><summary>Çözüm ve sonuçlarla karşılaştır</summary>'
    for rel, label in [('ornek-01/cozum.md', 'Örneğin adım adım çözümü'), ('cozumler.md', 'Alıştırmaların yanıtları'),
                       ('DOGRULAMA.md', 'Yazılımlara göre doğrulama kaydı')]:
        if (ROOT / base / rel).exists():
            h += ghlink(base + '/' + rel, label)
    return h + '</details></section>'


def kitap_paneli(n, pre):
    h = '<section class="panel"><p class="eyebrow">KİTAPTAKİ KODLAR</p><h2>Kitapla birebir</h2><p class="note">Bu bölümde kitapta basılı olan SPSS sözdizimi ve R kodları ile kitabın veri dosyaları. SPSS dosyasının uzantısını <code>.sps</code> yapın ve çalışma dizinini veri dosyalarının bulunduğu klasör olarak ayarlayın.</p><div class="resources">'
    sps, r = f'{DK}/sozdizimi/B{n:02}.sps.txt', f'{DK}/r/bolum-{n:02}.R'
    if (ROOT / sps).is_file():
        h += dosya(sps, f'B{n:02} SPSS sözdizimi · .sps.txt', pre)
    if (ROOT / r).is_file():
        h += dosya(r, f'Bölüm {n} R kodu · .R', pre)
    h += dosya(f'{DK}/veri/student-mat.csv', 'Student Performance · CSV', pre)
    if n in (13, 14, 16):
        h += dosya(f'{DK}/veri/hsb2.csv', 'hsb2 (High School and Beyond) · CSV', pre)
        h += dosya(f'{DK}/veri/hsb2.sav', 'hsb2 · SPSS .sav', pre)
    if n == 10:
        h += dosya(f'{DK}/veri/PlantGrowth.csv', 'PlantGrowth · CSV', pre)
    if n == 5:
        h += dosya(f'{DK}/veri/b04.csv', 'B04 benzetim tekrarları · CSV', pre)
    h += '</div>' + dosya('downloads/ders-kitabi.zip', 'Bütün kitap kodları ve veriler · ZIP', pre) + '</section>'
    return h


AKIS = '<aside><section class="panel"><p class="eyebrow">ÇALIŞMA AKIŞI</p><h2>Oku. Uygula. Yorumla.</h2><ol><li>Kitaptan konuyu oku.</li><li>Veriyi ve değişkenleri tanı.</li><li>Tercih ettiğin yazılımla uygula.</li><li>Sonucu bir cümleyle yorumla.</li><li>Alıştırmaları Ek D\'deki çözümlerden önce dene.</li></ol></section></aside>'

bolumler = KITAP['chapters']
kartlar = []
for c in bolumler:
    n, title = c['n'], c['title']
    slug = f'b{n:02}'
    d = ROOT / 'kitap' / slug
    d.mkdir(parents=True, exist_ok=True)
    pre = '../../'
    hedef = f'ders kitabının {n}. bölümüne'
    kartlar.append(f'<a class="chapter" href="kitap/{slug}/index.html" data-title="{e(title)}" data-group="{kisim(n)}" data-imo="" data-pdr=""><div class="card-top"><span class="number">{n:02}</span><span class="level">{e(KISA[kisim(n)])}</span></div><h3>{e(title)}</h3><p>{len(c["exercises"]) if isinstance(c["exercises"], list) else c["exercises"]} alıştırma · SPSS · R · veri</p><span class="open">Bölümü aç <span>↗</span></span></a>')
    hedefler = ''.join('<li>' + e(x) + '</li>' for x in c['objectives'])
    outline = ''.join('<li>' + e(x) + '</li>' for x in c['sections'])
    body = f'''<a class="back" href="../../index.html#bolumler">← Bütün bölümler</a><section class="chapter-hero"><p class="eyebrow">BÖLÜM {n:02} / {e(PARCALAR[max(k for k in PARCALAR if k <= n)])}</p><h1>{e(title)}</h1><div class="tags"><span>{c["exercises"]} bölüm sonu sorusu · çözümleri Ek D'de</span><span>IBM SPSS · R</span></div></section><div class="detail-grid"><article><section class="panel"><h2>Bu bölümün sonunda</h2><ul>{hedefler}</ul><h3>Bölümün başlıkları</h3><ol>{outline}</ol></section>{kitap_paneli(n, pre)}'''
    for pk in PAKET[n]:
        body += paket_paneli(pk, pre, hedef)
    body += '</article>' + AKIS + '</div><nav class="pagination" aria-label="Bölümler arası gezinme">'
    if n > 1:
        body += f'<a href="../b{n-1:02}/index.html">← {n-1:02} · {e(bolumler[n-2]["title"])}</a>'
    body += f'<a href="../{"b%02d" % (n+1) if n < 17 else "ekler/e1"}/index.html">{"%02d · %s" % (n+1, e(bolumler[n]["title"])) if n < 17 else "Ek 1 · Eksik veri ve veri kalitesi"} →</a></nav>'
    (d / 'index.html').write_text(shell(title, body, pre))

for i, (slug, title, paketler, aciklama) in enumerate(EKLER):
    d = ROOT / 'kitap' / 'ekler' / slug
    d.mkdir(parents=True, exist_ok=True)
    pre = '../../../'
    kartlar.append(f'<a class="chapter" href="kitap/ekler/{slug}/index.html" data-title="{e(title)}" data-group="5" data-imo="" data-pdr=""><div class="card-top"><span class="number">E{i+1}</span><span class="level">Ekler</span></div><h3>{e(title)}</h3><p>Ek çalışma alanı · veri ve uygulama</p><span class="open">Eki aç <span>↗</span></span></a>')
    body = f'''<a class="back" href="../../../index.html#bolumler">← Bütün bölümler</a><section class="chapter-hero"><p class="eyebrow">EK {i+1} / ÇEVRİMİÇİ EK</p><h1>{e(title)}</h1><div class="tags"><span>Kitabın basılı bölümlerinde yer almaz</span></div></section><div class="detail-grid"><article><section class="panel"><h2>Bu ek hakkında</h2><p>{e(aciklama)}</p></section>'''
    for pk in paketler:
        body += paket_paneli(pk, pre, 'bu eke')
    body += '</article>' + AKIS + '</div><nav class="pagination" aria-label="Bölümler arası gezinme">'
    body += f'<a href="../{"e1" if i else "../b17"}/index.html">← {"Ek 1" if i else "17 · " + e(bolumler[16]["title"])}</a>'
    if i == 0:
        body += '<a href="../e2/index.html">Ek 2 · Genel değerlendirme ve yöntem seçimi →</a>'
    body += '</nav>'
    (d / 'index.html').write_text(shell(title, body, pre))

secenek = ''.join(f'<option value="{i}">{g}</option>' for i, g in enumerate(KISA))
home = f'''<section class="hero"><div><p class="eyebrow">İBRAHİM GÜNEY / İSTATİSTİK — DERS KİTABI</p><h1>Veriyi anla.<br>Kanıtla düşün.</h1><p class="lead">Veri okuryazarlığından istatistiksel çıkarıma.<br>17 bölüm, bölüm bölüm SPSS ve R uygulamaları.</p><a class="primary" href="#bolumler">Çalışmaya başla <span>↓</span></a></div><div class="hero-art" aria-hidden="true"><span class="art-label">ÖRNEKTEN EVRENE</span><svg viewBox="0 0 360 230"><g stroke="currentColor" opacity=".18"><path d="M20 180H340 M20 130H340 M20 80H340 M20 30H340 M80 20V200 M180 20V200 M280 20V200"/></g><path d="M20 180 C90 180 110 35 180 35 S270 180 340 180" fill="none" stroke="currentColor" stroke-width="3"/><path d="M110 155 Q145 35 180 35 Q215 35 250 155 L250 180 H110Z" fill="currentColor" opacity=".12"/><circle cx="180" cy="35" r="6" fill="currentColor"/><path d="M180 45V185" stroke="currentColor" stroke-dasharray="4 7"/></svg><div class="art-bottom"><span>17 bölüm + 2 ek</span><span>SPSS · R · Python</span></div></div></section>
<section class="intro" id="baslangic"><div><span class="step">01 / OKU</span><p>Kitabındaki bölümü seç.</p></div><div><span class="step">02 / UYGULA</span><p>Veriyi indir, kodu çalıştır.</p></div><div><span class="step">03 / YORUMLA</span><p>Alıştırmayla kendini dene.</p></div></section>
<section id="bolumler"><div class="section-heading"><div><p class="eyebrow">BÖLÜM REHBERİ</p><h2>Nereden devam edelim?</h2></div><p>Ders kitabının 17 bölümü ve çevrimiçi ekler.</p></div><div class="controls"><div><label for="search">Bölüm ara</label><input id="search" type="search" placeholder="Örn. güven aralıkları, ki-kare…"></div><div><label for="group">Kısım</label><select id="group"><option value="all">Tüm kısımlar</option>{secenek}</select></div></div><p id="route-note" class="note">Bölümler kitap sırasıyla gösteriliyor. Bölüm sonundaki karekod sizi doğrudan ilgili sayfaya getirir.</p><p id="results" class="small" aria-live="polite">19 bölüm</p><div class="chapters">{"".join(kartlar)}</div><p id="empty" hidden>Bu aramayla eşleşen bölüm yok. Aramayı veya kısım filtresini değiştirin.</p></section><section class="bottom-note"><h2>Kitap ve uygulamalar birlikte.</h2><p>Bu alan ders kitabının uygulama rehberidir. Önceki 20 bölümlük birleşik düzenin sayfaları da açık kalır; eski karekodlar çalışmaya devam eder.</p><div class="bottom-links"><a href="onceki-duzen.html">Önceki 20 bölümlük düzen →</a><a href="{GH}/releases">Yayımlar ↗</a><a href="{GH}">Kitap deposu ↗</a></div></section>'''
(ROOT / 'index.html').write_text(shell('Çalışma alanı', home))
print('Built textbook home page, 17 chapter pages and 2 appendix pages.')
