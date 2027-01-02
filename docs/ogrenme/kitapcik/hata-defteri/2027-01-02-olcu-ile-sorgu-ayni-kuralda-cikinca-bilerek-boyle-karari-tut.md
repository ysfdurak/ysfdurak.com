<!-- bolum: Ürün ve iş mantığı -->
### Ölçü ile sorgu aynı kuralda çıkınca bilerek böyle kararı tutmuyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `web/js/health.js` (`add`), `web/js/settings.js` (`checkedHealth`)
**Ne oldu:** Bir kural hem ölçüde hem öğesi olmayan bir yerde (Power Query sorgusu, rol) bulgu verince, ölçü adıyla yazılan "bilerek böyle" kararı uygulanmıyor, formül düğmesi de çıkmıyordu.
**Kök neden:** Bulgu satırı ile modeldeki öğe iki ayrı listede tutuluyor, ikisi yalnız uzunluk eşitse eşleştiriliyordu. Öğesi olmayan satır öğe listesine hiç yazılmadığı için tek bir sorgu bulgusu bütün eşleşmeyi kaldırıyordu.
**Nasıl yakalandı:** Yeni kurallar gerçek, karmaşık bir modelle ekranda açılınca formül düğmesi görünmedi.
**Düzeltme:** Her satır kendi öğesini taşır (`at`), öğe yoksa boş yazılır.
**Kural:** İki liste sırayla eşleşiyorsa eksik olan yerin boşu da yazılır; uzunluk karşılaştırması eşleşme kanıtı değildir.
**Koruma:** `tests/is-hatasi.test.mjs` → "Ölçü ile sorgu aynı kuralda: satırın öğesi kaymaz, ölçü adıyla kabul edilir"; ekranda `tests/ekran/ayarlar_testi.py`.
**Türdeş:** Ekip ayarı ve "bilerek böyle" kararı yalnız Measure Sieve'de var; Sorgu Haritası bulguyu satır ve sütun konumuyla taşıyor, ayrı liste yok.
**Anahtar:** eşleşme, sıra, kabul, bilerek böyle, sağlık kuralı, Measure Sieve
