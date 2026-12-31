<!-- bolum: Ürün ve iş mantığı -->
### tarih + INTERVAL '1 day' * n sayı verdi
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`revInterval`)
**Ne oldu:** `baslangic + INTERVAL '1 day' * gun` 10120 verdi, doğrusu 2 Mart 2024.
**Kök neden:** Çeviri toplamayı çarpmadan önce yapıyordu: `dateadd_(…) * gun`.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): öğrencinin kendi tablosuyla yazılan sorgular gerçek PostgreSQL 16.16 ile karşılaştırıldı.
**Düzeltme:** kesit-sql #104: INTERVAL sabitinden sonraki çarpma ve bölme zinciri aralığın içine alınır.
**Kural:** Metin çevirisiyle yapılan işlem dönüşümünde sağdaki daha öncelikli işlemler de işlenene katılır; her çeviri kuralı arkasına çarpma eklenerek sınanır.
**Koruma:** kesit-sql `tests/pg-tarih-tur.cjs` (`progress-quality.yml`: `node tests/pg-tarih-tur.cjs`)
**Türdeş:** `n * INTERVAL '1 day'` zaten doğruydu. Parantezli yazım görünür hata veriyor (kalanlar).
**Anahtar:** interval, işlem önceliği, dateadd
