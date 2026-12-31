<!-- bolum: Ürün ve iş mantığı -->
### CREATE TABLE AS ile kurulan tablo yeniden adlandırılınca tür bilgisi kayboldu
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`adDegis`)
**Ne oldu:** `basla + n` 2027 verdi, doğrusu 2 Mart 2024.
**Kök neden:** Türler tablo adıyla saklanıyordu, ALTER TABLE RENAME kaydı taşımıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): öğrencinin kendi tablosuyla yazılan sorgular gerçek PostgreSQL 16.16 ile karşılaştırıldı.
**Düzeltme:** kesit-sql #104: tablo ve sütun adı değişince kayıt yeni ada kopyalanır.
**Kural:** Ada bağlı saklanan her yan kayıt, adı değiştiren komutta da güncellenir.
**Koruma:** kesit-sql `tests/pg-tarih-tur.cjs` (`progress-quality.yml`: `node tests/pg-tarih-tur.cjs`)
**Türdeş:** RENAME TO, RENAME COLUMN, RENAME (COLUMN sözcüğü olmadan) ve art arda iki yeniden adlandırma denendi.
**Anahtar:** ctas, rename, alter table, tür kaydı
