<!-- bolum: Ürün ve iş mantığı -->
### Gece yarısını aşan vardiyada son günün 00:30 arızası listede yoktu
**Etiket:** proje=nabiz · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** nabiz · server/servis.js ekipmanOee
**Ne oldu:** Duruş 30 dk, liste boş.
**Kök neden:** Kayıtlar takvim gününe göre isteniyor, vardiya ertesi güne uzuyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** nabiz#117: bir gün fazlası istenir, vardiyanın gününe göre süzülür.
**Kural:** Vardiya gününe göre süzülen veri, takvim gününden bir gün geniş istenir (iki yönde).
**Koruma:** `nabiz/tests/sayilar-ocak-2027.test.js`, bozma oee-gece-tasan. ortak: yok: sorgu projeye özgü
**Türdeş:** yok: arızayı takvim günüyle isteyip vardiya gününe göre süzen tek yer Nabız'ın ekipman kartı; Arıza Defteri vardiya gününü kendi sorgusunda hesaplar
**Anahtar:** gece vardiyası, takvim günü, OEE listesi
