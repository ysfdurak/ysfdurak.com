<!-- bolum: Ürün ve iş mantığı -->
### Raf adresi, sürüm ve lot sütunu tarih sanıldı, değişiklik gizlendi
**Etiket:** proje=kiyas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kiyas, `web/js/core.js` (`parseDate`, `profile`)
**Ne oldu:** Tarih olmayan 26 sütun türünün 19'u tarih sayıldı; adres sütununda 3 değişikliğin 2'si görünmedi.
**Kök neden:** Yeni tarih yazımları eklenirken yalnız tarih olan örnekler sınandı; aynı kalıbı taşıyan kodlar sınanmadı.
**Nasıl yakalandı:** Zor veri turu, ikinci tur (27 Aralık 2026): 26 kod türü, 200'er değer, bilinen 4 değişiklik.
**Düzeltme:** kiyas #54: kod gibi de okunabilen yazım yalnız ad ya da öbür dosya tarih diyorsa tarihtir; takvimde olmayan gün tarih değildir.
**Kural:** Bir tür tanıma kuralı genişletilirken aynı kalıbı taşıyan ama o tür olmayan veriler de sınanır; kuşkuda metin kalır (K3).
**Koruma:** kiyas `tests/zor-veri-2.test.mjs` (CI: `npm test`) · ortak: yok: karşılaştırma kuralı bu projeye özgü.
**Türdeş:** YY-AA-GG yazımı ve başlıksız liste kararı aynı süzgece bağlandı.
**Anahtar:** tarih tanıma, raf adresi, sürüm, lot, 05-03-02
