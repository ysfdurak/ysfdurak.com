<!-- bolum: Belge ve içerik doğruluğu -->
### Belgeler koddan eski; İngilizcede iki yıl yer değiştirmiş
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** butce-sapmasi-rapor-otomasyonu, `README.md`, `docs/DOGRULAMA.md`, `docs/VERI_VE_HESAP.md`, `python/KULLANIM.md`, `python/web/i18n-en.js` (24 Aralık 2026)
**Ne oldu:** Belgede "121 otomatik test" yazıyordu, kodda 200'den çok test vardı. Makronun bilgi satırlarını uyarı saydığı yazıyordu; 5.10.6'da düzelmişti. Türdeş taramasında yeni hata: "2026 için önceki yıl (2025) gideri yok" İngilizcede "no previous-year (2026) cost for 2025" çıkıyordu.
**Kök neden:** Elle yazılan sayı ve "bilinen fark" notu, onu değiştiren PR'da güncellenmedi. Çeviride ise yer tutucular soldan sağa dolar; cümle ters kurulunca yıllar da ters çıktı.
**Nasıl yakalandı:** Portföy denetimi; çeviri hatası ShiftFlow SHI-04'ün türdeşi aranırken.
**Düzeltme:** Sayı yerine komut yazıldı, makro cümlesi düzeldi, çeviri yılları doğru sırada söylüyor.
**Kural:** Belgeye elle test sayısı yazılmaz. Birden çok sayı taşıyan çeviride sıra korunur.
**Koruma:** `python/tests/test_belge.py` (eski hâlde üçü de kırmızı).
**Türdeş:** `python/web/i18n-en.js` içinde iki ve daha çok sayı taşıyan bütün satırlara bakıldı, yalnız bu satır ters. ShiftFlow'da üç satır (SHI-04). Öteki depoların sözlüklerine bakılmadı.
**Anahtar:** test sayısı, eskiyen belge, uyarı sayısı, UyariMi, çeviri sırası, önceki yıl
