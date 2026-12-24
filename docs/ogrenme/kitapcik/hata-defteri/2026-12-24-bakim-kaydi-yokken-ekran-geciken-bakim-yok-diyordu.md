<!-- bolum: Ürün ve iş mantığı -->
### Bakım kaydı yokken ekran "geciken bakım yok" diyordu
**Etiket:** proje=nabiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz · Bakım ekranı (`web/app.js`), `src/cekirdek/bakim.js` (24 Aralık 2026)
**Ne oldu:** Hiç bakım kaydı olmayan iki ekipmanda "Takvime göre geciken bakım yok" ve "Zamanında olan 2 ekipman" yazıyordu.
**Kök neden:** Hesaplanamayan durum "gecikmedi" sayılıyordu; sıfır geciken ile bilinmeyen aynı cümleye düşüyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: boş kurum kurulumunda ekran okundu. Satır durumu 0.4.0'da (#94) düzeldi, özet cümlesi kalmıştı.
**Düzeltme:** `sayilar.tarihli` eklendi. Tarihi bilinen ekipman yoksa "bilinmiyor", bir kısmı biliniyorsa yalnız onlar için "geciken yok" yazar (0.4.1).
**Kural:** "Yok" cümlesi yalnız ölçülen kayıt için kurulur; veri yoksa "bilinmiyor" ve ne yapılacağı yazılır.
**Koruma:** nabiz `tests/denetim-24.test.js` (NB-06), `tests/tarayici/buyuk_liste_test.py`
**Türdeş:** nabiz'in Bakım ekranındaki analiz cümleleri (0.4.0'da düzelmiş), Nabız Analiz (yetersiz veride öneri vermiyor).
**Anahtar:** boş veri, bakım kaydı yok, geciken yok, bilinmiyor
