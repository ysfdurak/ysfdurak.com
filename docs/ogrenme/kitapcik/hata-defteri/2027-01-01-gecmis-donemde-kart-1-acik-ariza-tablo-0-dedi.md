<!-- bolum: Ürün ve iş mantığı -->
### Geçmiş dönemde kart 1 açık arıza, tablo 0 dedi
**Etiket:** proje=ariza-defteri · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ariza-defteri · server/servis.js donemToplayici
**Ne oldu:** Kart şu ana, tablo seçilen döneme bakıyordu.
**Kök neden:** Açık sayısının iki tanımı vardı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ariza-defteri#89: dönemden sonra başlayıp süren kayıt tablonun açık sayısına girer, döneme girmez.
**Kural:** Aynı adlı sayı her yerde aynı ana bakar.
**Koruma:** `ariza-defteri/tests/sayilar-ocak-2027.test.js`, bozma donem-sonrasi-acik. ortak: yok: ekran tanımı projeye özgü
**Türdeş:** yok: dönem seçilince "açık" sayısını iki yerde veren ekran yalnız Arıza Defteri'nde; Nabız açık arızayı oradan hazır alır
**Anahtar:** açık arıza, kart, tablo, geçmiş dönem
