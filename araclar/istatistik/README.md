# GitHub istatistik arşivi

GitHub ziyaret ve klon sayılarını 14 gün, paket indirmelerinin günlük dökümünü 30 gün tutar. Bu araç her gece
hepsini gizli `ysfdurak/istatistik` deposuna yazar ve bizim ürettiğimiz trafiği ayırır.

## Neyi nasıl ayırır

| Sayaç | Bizim ürettiğimiz | Nasıl ayrılır |
|---|---|---|
| ghcr paket indirmesi | ghcr görünürlük denetimi (14 Aralık 2026'ya kadar manifest GET'i), elle çekilen imaj | Sayfadaki günlük döküm − o gün denetimin çalışma sayısı − `kendi-indirmeler.json` |
| Release dosyası indirmesi | Bizim indirdiğimiz dosyalar | Birikimli sayı − `kendi-indirmeler.json` |
| Depo klonu | Her Actions işi (atlananlar hariç), her Workers Builds derlemesi | Günlük klon − o günkü iş sayısı − Workers derlemesi − elle kayıt. İkisi de commit başına tek check-runs isteğiyle sayılır (22 Aralık 2026) |
| Ziyaret | Sahibin kendi gezintisi | Kişi olarak ayrılamaz, sayfa türüyle kabaca ayrılır ("Ziyaretin türü"); GitHub dışından gelen yönlendirme (glama.ai, reddit, google…) organik işarettir |

**Toplu (19 Aralık 2026):** Kaynağı bilinmeyen ama kullanıcıya benzemeyen indirme ayrı sütundur, organiğe girmez.
- *Paket:* Aynı gün paketlerin yarısından çoğu (en az 3) birden indirildiyse o günün bütün indirmeleri toplu sayılır
  (20 Aralık 2026; önce yalnız en küçük sayı düşülüyordu). Bir kullanıcı bir ürünü çeker; bütün imajları birden çeken bizim bir oturumumuz ya da tarayıcı bottur.
- *Release:* Bir sürümün bütün dosyalarının (SHA256SUMS dahil) en az birer kez indirilmesi doğrulama izidir; etiket başına
  en küçük sayı her dosyada toplu sayılır. Hiç inmemiş dosya örüntüyü bozmaz: SHA256SUMS dahil en az üç dosya indiyse
  inenlerin en küçüğü toplu sayılır (22 Aralık 2026). Tek dosyalı sürümde sürüm içi örüntü
  görülemez; onun yerine iki arşiv kaydı arasında en az üç ayrı tek dosyalı sürüm birden indiyse ortak artış toplu
  sayılır (25 Aralık 2026: Video Zaman Etüdü'nün dört eski sürümü). Son sürümle bir öncekini indiren kullanıcı organik kalır.
- *Tek dosyalı sürümün ilk indirmesi* (31 Aralık 2026): her yeni sürümün bütün dosyalarını birer kez çeken, kim olduğu
  bilinmeyen bir tarayıcı var (19–30 Aralık'ta çıkan 204 sürümün 198'i). Çok dosyalı sürümde sürüm içi kural bunu ayırır;
  tek dosyalıda (Video İş Etüdü) ilk indirme toplu sayılır. Gerçek bir ilk kullanıcı da düşebilir.
- *Denetim kuralı* (`kurallar`) paketin bütün 30 günlük dökümüne uygulanır, yalnız arşivin tuttuğu günlere değil.

Kalan "organik" hâlâ üst sınırdır. Gerçek ilginin en güvenilir işareti yıldız ve GitHub dışından gelen yönlendirmedir.

Kalan gürültü: Dependabot, Glama gibi dizinlerin ve Claude oturumlarının klonları. Klon organiği bu yüzden üst sınırdır.

## Kurulum (bir kez)

1. Gizli depo: https://github.com/new → ad `istatistik`, **Private**, "Add a README" işaretli → Create.
2. Jeton: https://github.com/settings/personal-access-tokens/new
   - Ad `istatistik-arsivi`, süre 1 yıl, Resource owner `ysfdurak`
   - Repository access: **All repositories**
   - Permissions → Repository: **Administration: Read-only**, **Actions: Read-only** (Metadata kendiliğinden gelir)
3. Jetonu depoya koy: https://github.com/ysfdurak/istatistik/settings/secrets/actions/new → ad `TRAFIK_TOKEN`.
4. `sablonlar/istatistik/arsiv.yml` dosyası o depoda `.github/workflows/arsiv.yml` olur; Actions → İstatistik
   arşivi → Run workflow ile ilk çalışma.

Jeton yazma izni taşımaz: arşivi depo kendi `GITHUB_TOKEN`'ıyla yazar.

## Kendi indirmeni yazmak

Bir Release dosyasını, imajı ya da depoyu kendin indirdiysen `kendi-indirmeler.json` → `kayitlar`'a bir satır ekle:

```json
{"tarih": "2026-12-20", "tur": "paket", "hedef": "pusula-is-takip", "adet": 1, "neden": "Windows'ta kurum provası"}
```

`tur`: `paket` (hedef: paket adı), `release` (hedef: `<depo>/<etiket>/<dosya>`), `klon` (hedef: depo adı).

Yayımlanan bir sürümü doğrulamak için Release'ten indirmek yerine kit iş akışının kopyasını kullan (indirme sayılmaz, 14 gün durur):
`gh run download <koşu> -R ysfdurak/<depo> -n surum-dosyalari`.

## Deneme

```bash
python3 -m unittest araclar/istatistik/test_arsiv.py
```

**Ziyarette sıfır ile "veri yok" (25 Aralık 2026):** GitHub ziyaret sayısını gecikmeli verir. Raporun sonundaki
"Son günlerin ziyareti" tablosu bir günü ancak o gün bittikten en az 18 saat sonra yapılmış bir toplamada okunduysa
"kesin" sayar; kesinleşmemiş ve kaydı olmayan gün `–` görünür, 0 yazılmaz. Her kaydın toplama saati `arsiv.json` ›
`toplama` altında durur.

**Yeni organik indirmeler (26 Aralık 2026):** Raporun "Son kayıttan beri organik sayılan indirmeler" tablosu, organik
sayısı artan depoları ve o arada inen dosyaları adıyla yazar. Deneme için indirilen dosya `kendi-indirmeler.json`'a
eklenince tablodan düşer. Kullanıcıya bağlantı verilip indirtilen dosya da bizim indirmemizdir.

**Depolar arası tarama (27 Aralık 2026):** İki arşiv kaydı arasında aynı tür paket (`web.zip`, `kaynak.zip`,
`kurulum-kiti.zip`) en az beş ayrı depoda birden fazladan indiyse her depoda ortak olan adet toplu sayılır, fazlası
organik kalır (`portfoy_taramasi`). Arşivin ilk kaydından (19 Aralık 2026) önceki indirmelere uygulanmaz.

**Ziyaretin türü (28 Aralık 2026):** Raporun aynı adlı tablosu sayfaları ana sayfa, sürüm, belge ve kod, iş sayfası diye
ayırır. İş sayfaları (PR, issue, dal, iş akışı) bizim gezintimiz sayılır. Site ve profil depoları tabloya girmez.
