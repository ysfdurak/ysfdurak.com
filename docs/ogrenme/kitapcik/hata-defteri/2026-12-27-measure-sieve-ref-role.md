<!-- bolum: Ürün ve iş mantığı -->
### Rol okuması nesne bloğuna taşınınca "ref role" filtresi okunmaz oldu
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`modelFromTmdl`)
**Ne oldu:** roles/ klasöründeki "ref role" satır filtresinde geçen sütun uyarısız "kullanılmıyor" çıktı; hakemin 10 modelinin 3'ünde, 59 yeni modelin 59'unda.
**Kök neden:** PR 59 öncesinde dosyanın tamamı rol sayılıyordu; blok bazlı okumaya geçince "ref" ile başlayan blok bilinen ve atlanan tür olarak kaldı.
**Nasıl yakalandı:** Yarış (27 Aralık 2026): eski ve yeni sürüm aynı modelde karşılaştırıldı.
**Düzeltme:** measure-sieve #61: "ref role" gövdesi asıl role eklenir; okunmayan öteki "ref" blokları bildirilir.
**Kural:** K5: okuyucu yeniden yazılırken eski okuyucunun kabul ettiği her başlık biçimi yenisinde de denenir.
**Koruma:** measure-sieve `tests/denetim-kalanlari.test.mjs`, 4-01 testi (CI: `npm test`, mcp klasörü). ortak: yok: kural biçime özgü.
**Türdeş:** "ref relationship", "ref function" ve benzerleri de susuyordu; artık bildiriliyor.
**Anahtar:** ref role, RLS, TMDL, gerileme
