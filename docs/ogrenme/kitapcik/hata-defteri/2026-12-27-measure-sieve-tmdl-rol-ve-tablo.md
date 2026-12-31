<!-- bolum: Ürün ve iş mantığı -->
### Rolle aynı dosyada duran tablo uyarısız okunmadı
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, web/js/core.js
**Ne oldu:** Dosyada "role" satırı varsa dosyanın tamamı rol sayılıyordu; tablo kayboluyor, yalnız o tablonun ölçüsünde geçen sütun "kullanılmıyor" çıkıyordu.
**Kök neden:** Rol, öteki nesneler içeriğe göre okunurken dosya düzeyinde ayrılıp erken dönülüyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): tablo ile rolü aynı dosyaya koyan elle kurulmuş model; adaylar elle sayıldı.
**Düzeltme:** measure-sieve #60: rol yalnız kendi bloğundan okunur; aynı dosyadaki tablo, ilişki ve öbür roller de okunur, bu düzende temiz kopya üretilmez.
**Kural:** Dosya türü tek bir satıra bakılarak seçilip geri kalanı atlanmaz; okuyucu blok blok ilerler (K5).
**Koruma:** measure-sieve `tests/tmdl-kalanlar.test.mjs` (CI: `npm test`, mcp klasöründe) · ortak: yok: model okuyucusu bu projeye özgü.
**Türdeş:** model.tmdl içindeki rol de ilişkileri götürüyordu; aynı değişiklikle düzeldi ve sınandı.
**Anahtar:** TMDL, rol, erken dönüş, dosya türü
