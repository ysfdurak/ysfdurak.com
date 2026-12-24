<!-- bolum: Arayüz -->
### İngilizcede sayılar ters sırada, hata iletileri Türkçe
**Etiket:** proje=ShiftFlow · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow, `web/i18n.js`, `web/i18n-en.js`, `web/app.js`; masaüstünde `shiftflow/ui/dil.py`, `dil_en.tsv` (24 Aralık 2026)
**Ne oldu:** 3.000 satırlık dosyada "first 3,000 of 200 rows"; bozuk dosyada "The file was not loaded. Excel dosyası açılamadı…"; tablo başlığında "tarih", vardiya günü "02.11.2026". Ayrıca birleştirme uyarısı "Satır sayısı 100 yerine 160 olacak" İngilizcede "100 instead of 160" yazıyordu (denetimde görülmemişti).
**Kök neden:** Şablon sayıları soldan sağa dolduruyordu; dil sırayı değiştirince yanlış sayı çıkıyordu. Dosya adı geçen ileti "yol" sanılıp çeviriden atlanıyordu. Tablo translate="no" olduğu için tür etiketi çevrilmiyordu.
**Nasıl yakalandı:** Portföy denetiminde 200 satırı aşan ve bozuk dosyayla İngilizce demo. Mevcut dil testi kısa örnekle koşuyordu.
**Düzeltme:** Sıra numaralı yer tutucu ({n2}); dosya adı iletide tırnak içinde ve {q} sayılıyor; tür etiketi ve tarih çevriliyor. Sözlükte birden çok sayı taşıyan bütün satırlar tek tek okundu, üçü düzeltildi.
**Kural:** İki ya da daha çok sayı taşıyan çeviride sayıların sırası okunur; sıra değişiyorsa numara yazılır. Dil testi uzun ve bozuk dosyayla da koşar.
**Koruma:** `tests/test_web_dil_iletileri.py`, `tests/test_dosya_turu.py › test_ingilizcede_sayi_sirasi_ve_hata_iletisi`.
**Türdeş:** Aynı çeviri katmanını kullanan butce-sapmasi (`python/web/i18n.js`) sözlüğünde çok sayılı satırlara bakıldı (sonuç BUT-04 PR'ında).
**Anahtar:** i18n, yer tutucu, sayı sırası, {n}, hata iletisi, dosya adı, tarih
