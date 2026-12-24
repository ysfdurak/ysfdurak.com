<!-- bolum: Belge ve içerik doğruluğu -->
### Vaka sayfasındaki düzeltme üretece yazılmadı, denetim iki gün kırmızı kaldı (tekrar)
**Etiket:** proje=kesit-istatistik, ysfdurak.github.io · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `kesit-istatistik/vaka/depo/index.html`; üreteci `ysfdurak.github.io/vaka/depo-kaynak/ortak.py` (22 Aralık 2026)
**Ne oldu:** Sayı alanı kaydırma koruması yalnız üretilen sayfaya eklendi. Üreteç yeniden çalışsa koruma silinecekti. Tutarlılık denetimi `main`'de 22 Aralık'tan 24 Aralık'a kadar kırmızı kaldı.
**Kök neden:** Sayfa ile üreteci ayrı depolarda. Düzeltmeyi yapan depodaki PR bu denetimi koşturmuyor, kırmızıya da kimse bakmadı.
**Nasıl yakalandı:** Kesit gezinme PR'ında aynı denetim kırmızı verince günlüğüne bakıldı.
**Düzeltme:** Koruma üretece taşındı; yalnız sayı alanı olan sayfaya ekleniyor (ysfdurak.github.io #44). Dört sayfa kaynaktan aynı çıkıyor.
**Kural:** Ortak bir düzeltme çok depoya dağıtılırken `vaka/depo` gibi başka depoda üretilen sayfalar üretecinden değiştirilir. Başka işin kırmızısı görülünce aynı gün kapatılır.
**Koruma:** `ysfdurak.github.io/vaka/depo-kaynak/tutarlilik.py`: o depodaki her PR'da ve her pazartesi. Kardeş depodaki PR'da koşmadığı için sapma en çok bir hafta geç görülebilir.
**Türdeş:** Dört vaka sayfası üreteçle karşılaştırıldı; yalnız İstatistik sapmıştı.
**Anahtar:** üretilen dosya, kaynak, üreteç, vaka, tutarlılık, tekrar
