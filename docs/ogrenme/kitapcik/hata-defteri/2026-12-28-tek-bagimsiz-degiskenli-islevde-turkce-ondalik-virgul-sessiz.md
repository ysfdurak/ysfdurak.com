<!-- bolum: Ürün ve iş mantığı -->
### Tek bağımsız değişkenli işlevde Türkçe ondalık virgül sessizce atılıyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-excel, `docs/motor/formul.js` (`yazimBul`, `ayristir`)
**Ne oldu:** `=LN(2,5)` 0,693 (LN 2), `=SQRT(6,25)` 2,449 verdi; hata yoktu. `=KUVVET(2,5)` 1, `=POWER(1,1,3)` 1 de aynı aileden.
**Kök neden:** Adı iki dilde aynı olan işlevde virgül hep ayırıcı sayıldı, işlevin kaç bağımsız değişken aldığı hiç bilinmiyordu; fazlası atıldı, eksiği 0 kabul edildi.
**Nasıl yakalandı:** Zor veri turu ikinci tur denetimi, LibreOffice tr-TR ile.
**Düzeltme:** kesit-excel #49: işlevlerin en az ve en çok sayısı tabloda; ayırıcı okuma sınırı aşıyorsa virgül ondalıktır, iki okuma da tutmazsa açık hata.
**Kural:** İki yazımı birden kabul eden okuyucu fazlalığı ya da eksikliği sessizce yutmaz; belirsizde hangi okumanın seçildiği testle yazılır.
**Koruma:** kesit-excel `tests/ondalik-virgul.test.mjs` (`test.yml`), her PR'da
**Türdeş:** Eksik bağımsız değişken ve `İNDİS`'in başvuru döndürmemesi aynı PR'da düzeltildi.
**Anahtar:** ondalık virgül, ayırıcı, bağımsız değişken, sessiz yanlış
