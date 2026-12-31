<!-- bolum: Ürün ve iş mantığı -->
### Başlığı silinen ilişki önceki ilişkinin üstüne yazıldı, anahtar sütunu "kullanılmıyor" çıktı
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, web/js/core.js
**Ne oldu:** relationships.tmdl içinde bir ilişki başlığı silinmiş ya da kaymışsa önceki ilişkinin iki anahtar sütunu uyarısız aday oluyordu; 6.265 satır satır denemede 17 uyarısız yanlış.
**Kök neden:** Ayarlar ada göre sözlüğe yazılıyor, son değer kazanıyordu; aynı ayarın ikinci kez gelmesi hata sayılmıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): Sales ve AW_03 modellerinde her satır tek tek silinip kaydırıldı; adı geçen satır sayısı düz metin aramasıyla karşılaştırıldı.
**Düzeltme:** measure-sieve #60: bir nesnede ikinci kez yazılan tekil ayar bildirilir, aday çıkmaz (17 yerine 1).
**Kural:** Metinden nesne okuyan ayrıştırıcıda tekil bir alan ikinci kez gelirse üzerine yazılmaz, bildirilir (K5).
**Koruma:** measure-sieve `tests/tmdl-kalanlar.test.mjs` (CI: `npm test`, mcp klasöründe) · ortak: yok: model okuyucusu bu projeye özgü.
**Türdeş:** Sütun, ölçü ve bölüm ayarları da aynı kuralla korunur; yinelenebilen groupByColumn, associatedColumn, column hariç tutuldu.
**Anahtar:** TMDL, ilişki, yinelenen alan, son değer kazanır, ayrıştırıcı
