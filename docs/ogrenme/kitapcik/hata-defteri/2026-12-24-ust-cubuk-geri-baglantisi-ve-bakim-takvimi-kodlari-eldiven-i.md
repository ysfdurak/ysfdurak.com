<!-- bolum: Arayüz -->
### Üst çubuk, geri bağlantısı ve bakım takvimi kodları eldiven için küçüktü
**Etiket:** proje=nabiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz · `web/style.css` (24 Aralık 2026)
**Ne oldu:** 360×640'ta üst çubuk 40, geri bağlantısı 36, takvim kodları 18 pikseldi; formdaki düğmeler 48.
**Kök neden:** 48 kuralı form düğmelerine uygulanmış, gezinme öğeleri ve liste içi bağlantılar ölçülmemişti.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: bütün dokunulabilir öğelerin yüksekliği ölçüldü.
**Düzeltme:** Hepsi 48 piksel; ortak geri bildirim düğmesi şablona dokunmadan yer tutucusunda büyütüldü.
**Kural:** Dokunma hedefi yalnız düğmelerde değil, ekrandaki bütün bağlantılarda ölçülür.
**Koruma:** nabiz `tests/yeniden-ac.test.js` (NB-11)
**Türdeş:** nabiz süzgeçleri ve küçük düğmeleri (telefonda 48 yapıldı). Metin içindeki bağlantılar ve açılır başlıklar küçük kaldı.
**Anahtar:** eldiven, dokunma hedefi, 48 px, üst çubuk
