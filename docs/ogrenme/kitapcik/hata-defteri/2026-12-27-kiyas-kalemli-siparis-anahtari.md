<!-- bolum: Ürün ve iş mantığı -->
### Kalemli siparişte anahtar "Sipariş No + Durum" seçildi, durumu değişen satır silindi ve eklendi göründü
**Etiket:** proje=kiyas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kiyas, `web/js/core.js` pickKey
**Ne oldu:** Sipariş No + Kalem taşıyan 30 gündelik dosya çiftinin 30'unda eklenen ve kalkan sayısı şişti. Başka adlarla (Fatura No + Satır, PO Number + Line) üretilen çiftlerin çoğunda sonuç uyarısız yanlıştı.
**Kök neden:** Tam sayı olan Kalem sütunu adı kod/no olmadığı için aday sayılmıyordu; satırları ayıran ilk birleşim, değeri iki sürümde aynı mı diye bakılmadan alınıyordu.
**Nasıl yakalandı:** Eski ve yeni sürüm yarışı (27 Aralık 2026): doğru fark pandas ile tipli tablolardan; ayrıca kurgudan bilinen 504 yeni çift.
**Düzeltme:** kiyas #54: belge satırını sayan sütunlar (Kalem, Satır, Sıra, Poz, Line) kod/no ile birlikte aday; birden çok aday varsa eşlenen satırlarda en çok hücresi aynı kalan seçilir (`keepScore`). Rövanşta "Satınalma blg.", "Teslimat" gibi adında no geçmeyen başlıklar (11 çift) ve "Son Hareket" damgası (8 çift) da eklendi: `docColumn`, `volatileColumn`.
**Kural:** Anahtar önerisi yalnız "benzersiz mi" diye değil "iki sürümde aynı kalıyor mu" diye de sorar; durum, tutar, tarih gibi değişen sütun, kararlı kimlik sütunu varken anahtara girmez.
**Koruma:** kiyas `tests/zor-veri-3.test.mjs` (`npm test`); ortak: yok: anahtar bulma yalnız bu projede
**Türdeş:** Tek sütunlu yol da tarandı: stok + depo listesinde rastlantıyla benzersiz raf kodu seçiliyordu, aynı ölçüyle düzeldi. Tek satırlık kanıtta kod kalır (bilinen sınır).
**Anahtar:** anahtar, sipariş no, kalem, satır no, durum, benzersiz, eklendi kalktı, eşleştirme
