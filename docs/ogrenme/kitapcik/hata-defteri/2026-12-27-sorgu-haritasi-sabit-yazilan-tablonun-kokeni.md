<!-- bolum: Ürün ve iş mantığı -->
### Aynı betikte sabit yazılan kalıcı tablonun sütun kökeni boşaldı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/analyze.js` (`colOf`)
**Ne oldu:** `UPDATE siparis SET durum = NULL WHERE id = 1; SELECT durum FROM siparis` betiğinde durum sütununun kaynağı boş çıktı; doğrusu siparis.durum.
**Kök neden:** "Betikte yazılan tabloyu okuyan ifade yazana bağlanır" kuralı geçici tablo için yazılmıştı; önceki satırları duran kalıcı tabloya da uygulanıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): iki sorgu birleştirilip ikincinin kökeni tek başına okunduğundakiyle karşılaştırıldı.
**Düzeltme:** sorgu-haritasi #77: yalnız sabit yazıldıysa köken tablonun kendi sütunu kalır; tablo betikte kurulduysa ya da boşaltıldıysa eski kural geçerlidir.
**Kural:** Bir yazma işlemi tablonun bütününü mü bir kısmını mı değiştirir ayrı ele alınır: kısmi yazma, var olan kaynağı silmez.
**Koruma:** sorgu-haritasi `tests/gercek-soz-dizimi.test.mjs` (CI'da `cd mcp && npm test`); ortak: yok: kural ayrıştırıcı mantığına özgü, metin taramasıyla yakalanmaz.
**Türdeş:** UPDATE, MERGE, OUTPUT INTO aynı yoldan geçiyor, hepsi düzeldi. INSERT … SELECT sonrası köken belgelenmiş tasarım, karar bekliyor.
**Anahtar:** köken, lineage, INSERT VALUES, UPDATE NULL, kalıcı tablo, geçici tablo
