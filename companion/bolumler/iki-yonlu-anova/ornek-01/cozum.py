"""İki yönlü (faktöriyel) ANOVA — cinsiyet x annenin eğitimi, G3.

Kullanım (bu klasörde):
    python cozum.py            # sonuçları yazdırır
    python cozum.py --check    # beklenen-sonuclar.csv ile karşılaştırır
    python cozum.py --grafik   # ciktilar/python/etkilesim.png dosyasını üretir

Gereken paketler: numpy, pandas, scipy, statsmodels (grafik için matplotlib).
Tip III kareler toplamı için toplam-sıfır (sum) kontrastları kullanılır;
bu, IBM SPSS UNIANOVA'nın varsayılan sonucuyla aynıdır.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import pairwise_tukeyhsd

HERE = Path(__file__).resolve().parent


def oku():
    d = pd.read_csv(HERE / "veri.csv")
    beklenen = ["id", "sex", "Medu", "G3"]
    if list(d.columns) != beklenen:
        raise ValueError(f"Sütunlar {beklenen} olmalı; bulunan: {list(d.columns)}")
    if d.isna().any().any():
        raise ValueError("Eksik değer var; sessiz satır silme yapılmaz.")
    if not set(d["sex"]) <= {"F", "M"} or not set(d["Medu"]) <= {0, 1, 2, 3, 4}:
        raise ValueError("Kategori kodları beklenen aralıkta değil.")
    return d


def hesapla(d):
    s = []  # (degisken, olcu, deger)
    s.append(("veri", "n", len(d)))
    # Hücre ve marjinal ortalamalar
    for (sx, m), g in d.groupby(["sex", "Medu"]):
        s.append((f"hucre_{sx}_Medu{m}", "n", len(g)))
        s.append((f"hucre_{sx}_Medu{m}", "ortalama", g["G3"].mean()))
    for sx, g in d.groupby("sex"):
        s.append((f"cinsiyet_{sx}", "n", len(g)))
        s.append((f"cinsiyet_{sx}", "ortalama", g["G3"].mean()))
        s.append((f"cinsiyet_{sx}", "standart_sapma", g["G3"].std(ddof=1)))
    for m, g in d.groupby("Medu"):
        s.append((f"Medu_{m}", "n", len(g)))
        s.append((f"Medu_{m}", "ortalama", g["G3"].mean()))
    # Tek yönlü: yalnız cinsiyet
    f1, p1 = stats.f_oneway(d.loc[d.sex == "F", "G3"], d.loc[d.sex == "M", "G3"])
    s += [("tek_yonlu_cinsiyet", "F", f1), ("tek_yonlu_cinsiyet", "p", p1)]
    # İki yönlü, Tip III
    m = smf.ols("G3 ~ C(sex, Sum) * C(Medu, Sum)", data=d).fit()
    a = anova_lm(m, typ=3)
    ad = {"C(sex, Sum)": "cinsiyet", "C(Medu, Sum)": "Medu",
          "C(sex, Sum):C(Medu, Sum)": "etkilesim", "Residual": "hata"}
    sse = a.loc["Residual", "sum_sq"]
    for k, ad_ in ad.items():
        s.append((f"tip3_{ad_}", "SS", a.loc[k, "sum_sq"]))
        s.append((f"tip3_{ad_}", "df", a.loc[k, "df"]))
        if ad_ != "hata":
            s.append((f"tip3_{ad_}", "F", a.loc[k, "F"]))
            s.append((f"tip3_{ad_}", "p", a.loc[k, "PR(>F)"]))
            s.append((f"tip3_{ad_}", "kismi_eta2", a.loc[k, "sum_sq"] / (a.loc[k, "sum_sq"] + sse)))
    s.append(("model", "R2", m.rsquared))
    s.append(("model", "R2_duzeltilmis", m.rsquared_adj))
    # Duyarlılık: Medu 0 (n=3) Medu 1 ile birleştirilir
    d2 = d.assign(Medu4=d["Medu"].clip(lower=1))
    m2 = smf.ols("G3 ~ C(sex, Sum) * C(Medu4, Sum)", data=d2).fit()
    a2 = anova_lm(m2, typ=3)
    for k, ad_ in [("C(sex, Sum)", "cinsiyet"), ("C(Medu4, Sum)", "Medu"),
                   ("C(sex, Sum):C(Medu4, Sum)", "etkilesim")]:
        s.append((f"duyarlilik_{ad_}", "F", a2.loc[k, "F"]))
        s.append((f"duyarlilik_{ad_}", "p", a2.loc[k, "PR(>F)"]))
    gr = [g["G3"].values for _, g in d2.groupby(["sex", "Medu4"])]
    lev = stats.levene(*gr, center="median")
    s += [("levene_medyan", "F", lev.statistic), ("levene_medyan", "p", lev.pvalue)]
    # Tukey HSD: birleştirilmiş dört Medu düzeyi
    t = pairwise_tukeyhsd(d2["G3"], d2["Medu4"])
    for r in t.summary().data[1:]:
        g1, g2, fark, padj, alt, ust, _ = r
        k = f"tukey_Medu{g1}_Medu{g2}"
        s += [(k, "fark", fark), (k, "p_duzeltilmis", padj), (k, "alt", alt), (k, "ust", ust)]
    return pd.DataFrame(s, columns=["degisken", "olcu", "deger"]), m


def kontrol(sonuc):
    ref = pd.read_csv(HERE / "beklenen-sonuclar.csv")
    if list(ref[["degisken", "olcu"]].itertuples(index=False)) != list(sonuc[["degisken", "olcu"]].itertuples(index=False)):
        raise SystemExit("Etiket veya sıra beklenen-sonuclar.csv ile uyuşmuyor.")
    if ref["deger"].isna().any():
        raise SystemExit("Referans dosyasında eksik değer var.")
    # Tukey p değerleri statsmodels'te 3 basamağa yuvarlanır; diğerleri 1e-6 bağıl toleransla.
    tol = np.where(sonuc["degisken"].str.startswith("tukey"), 1e-3, 1e-6)
    ok = np.isclose(sonuc["deger"].astype(float), ref["deger"].astype(float), rtol=tol, atol=tol * 1e-3)
    if not ok.all():
        print(sonuc.loc[~ok].assign(beklenen=ref.loc[~ok, "deger"]))
        raise SystemExit(f"{(~ok).sum()} değer eşleşmedi.")
    print(f"{len(ok)} sayısal değer beklenen-sonuclar.csv ile eşleşti.")


def grafik(d):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    hm = d[d.Medu > 0].groupby(["Medu", "sex"])["G3"].mean().unstack()
    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.plot(hm.index, hm["F"], "o-", label="Kız")
    ax.plot(hm.index, hm["M"], "s--", label="Erkek")
    ax.set_xticks([1, 2, 3, 4], ["ilkokul", "ortaokul", "lise", "yükseköğretim"])
    ax.set_xlabel("Annenin eğitim düzeyi (Medu; 0 = yok, n = 3, gösterilmedi)")
    ax.set_ylabel("Ortalama G3")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    out = HERE / "ciktilar" / "python"
    out.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out / "etkilesim.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    d = oku()
    sonuc, model = hesapla(d)
    if "--yaz" in sys.argv:  # yalnız yazar: referans dosyasını yeniden üretir
        sonuc.to_csv(HERE / "beklenen-sonuclar.csv", index=False, float_format="%.12g")
    if "--check" in sys.argv:
        kontrol(sonuc)
    else:
        with pd.option_context("display.max_rows", 200, "display.width", 120):
            print(sonuc.to_string(index=False))
    if "--grafik" in sys.argv:
        grafik(d)
