<!-- bolum: Arayüz -->
### İki sekmede yanlış şablon silindi
**Etiket:** proje=sirdas · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Sırdaş · src/app.js
**Ne oldu:** Öteki sekmede silinen şablondan sonra sıra kaydı.
**Kök neden:** Seçim sıra numarasıyla tutuluyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sirdas#85: ad ile bulunur, yoksa söylenir.
**Kural:** Sekmeler arası paylaşılan listede öğe sıra numarasıyla değil kimliğiyle seçilir.
**Koruma:** `sirdas/test/tarayici/iki_sekme_sablon_test.py` (CI)
**Türdeş:** yok: silinecek öğeyi sıra numarasıyla seçen kutu, iki sekme taramasında (aynı günkü "Aynı kayıt iki sekmede açıkken" kaydı, 35 depo) yalnız Sırdaş'ta çıktı
**Anahtar:** iki sekme, şablon, sıra numarası
