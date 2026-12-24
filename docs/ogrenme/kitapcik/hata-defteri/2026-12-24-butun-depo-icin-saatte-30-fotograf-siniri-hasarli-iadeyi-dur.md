<!-- bolum: Sunucu, yük ve yayın -->
### Bütün depo için saatte 30 fotoğraf sınırı hasarlı iadeyi durduruyordu
**Etiket:** proje=zimmet · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** zimmet · `server/app.js` /api/fotograf (24 Aralık 2026)
**Ne oldu:** Aynı ağdan 30 yüklemeden sonra girişli amir de 429 aldı; fotoğraf zorunlu olduğu için hasarlı iade bir saat yapılamadı.
**Kök neden:** Sınır dış IP'yi sayıyordu. Depoda bütün cihazlar tek IP'den çıkar.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: 31 yükleme denendi (kanit/ZIM-ortak.mjs).
**Düzeltme:** Girişli kişi kendi payından (60), kiosk cihaz (60) ve toplam (600) payından yer; tanınmayan cihaz toplamın en çok yarısını doldurur (0.6.1).
**Kural:** Kurumda sınır IP'yi değil kişiyi ya da cihazı sayar. Zorunlu bir adımın önündeki sınır ayrıca denenir.
**Koruma:** zimmet `tests/denetim-24b.test.js` (ZIM-06, 3 test)
**Türdeş:** kalkan (üç katlı sınır zaten vardı). Zimmet'in giriş ve PIN sınırları ağ dolunca doğru şifreyi geçiriyor.
**Anahtar:** hız sınırı, tek IP, NAT, fotoğraf, kiosk
