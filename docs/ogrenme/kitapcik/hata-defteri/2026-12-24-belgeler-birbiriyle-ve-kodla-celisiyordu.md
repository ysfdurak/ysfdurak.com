<!-- bolum: Belge ve içerik doğruluğu -->
### Belgeler birbiriyle ve kodla çelişiyordu
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `DURUM.md`, `README.md` (24 Aralık 2026)
**Ne oldu:** DURUM "sürüm numarası yok" diyordu, kod 1.2.1'di. README kullanıcı hesaplarını kapsam dışı sayıp aynı sayfada dört rollü girişi anlatıyordu.
**Kök neden:** Özellik eklenince yalnız o özelliğin bölümü yazıldı; "kapsam dışı" ve durum satırı kimsenin değiştirmediği yerdi. DURUM'da sürüm olmayınca kurulum kitinin yenilenmediği de görünmedi.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: belgeler yan yana okundu.
**Düzeltme:** Belgeler düzeltildi, sürüm 1.3.0; test sürümü ve belgelerde geçen ayar adlarını kodla karşılaştırır.
**Kural:** Yeni özellikte belgenin "yok", "kapsam dışı", "bekliyor" diyen yerleri de aranır.
**Koruma:** emanet `tests/test_kalan_24.py`
**Türdeş:** zimmet README (ZIM-09, aynı turda).
**Anahtar:** belge çelişkisi, sürüm, kapsam dışı, ayar adı
