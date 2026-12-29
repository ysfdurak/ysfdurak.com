<!-- bolum: Ürün ve iş mantığı -->
### Sütun türü dosya başına tahmin edildi, 1,2 "ay" sanıldı ve bütün satırlar "değişti" çıktı
**Etiket:** proje=kiyas · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kiyas `web/js/core.js` `toTable` (#58 taslağı; yayına çıkmadı)
**Ne oldu:** `09.2026` yazılı dönemleri okuyan düzeltme, Excel'de 1,2 olan kalınlığı "1.2000" yapıp Ocak 2000 okudu. Bir dosyada ay, ötekinde sayı sayılınca tek değişiklik 20 satırın 20'sini "değişti" gösterdi, uyarısız.
**Kök neden:** Tür kararı her dosyada ayrı veriliyordu ve sayının yitirilmiş son sıfırı varsayımla geri konuyordu.
**Nasıl yakalandı:** Denetçi, onarımın yeni bozduğu yeri aramakla görevlendirildi ve sıradan sayı sütunlarını denedi.
**Düzeltme:** kiyas #58 (0.8.0): karar iki dosyaya birlikte bakar; sütun adı ya da öteki hücreler desteklemiyorsa sayı sayı kalır.
**Kural:** Karşılaştırmada tür kararı bütün dosyalar için tektir. Biçimden anlam çıkaran kural, aynı biçimin en sıradan kullanımıyla (düz sayı) denenmeden geçmez.
**Denetimin bulduğu:** Aynı dönem okuması Aylar ekranında kayan üç aylık raporda sıçramayı gizledi (yayına çıkmadı). Üçüncü yama yerine özellik oradan çıkarıldı; Aylar 0.7.0 ile 8.000 kümede aynı sonucu veriyor.
**Koruma:** kiyas `tests/ayni-ad-baslik-boyut.test.mjs` (CI). ortak: yok: karşılaştırma yalnız Kıyas'ta.
**Türdeş:** Kıyas'ta 17 değer türü iki sürümle yan yana koşuldu, 0.7.0'dan farklılaşan yok. `20260315` yazılı tarihte benzer durum eskiden beri var ve notla söyleniyor.
**Anahtar:** dönem, ay, ondalık, tür tahmini, dosya başına karar, kalınlık, parite, 09.2026
