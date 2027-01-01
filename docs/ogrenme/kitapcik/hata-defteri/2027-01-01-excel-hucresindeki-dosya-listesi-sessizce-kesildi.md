<!-- bolum: Ürün ve iş mantığı -->
### Excel hücresindeki dosya listesi sessizce kesildi
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Sorgu Haritası · web/js/xlsx.js
**Ne oldu:** Uzun listenin sonu kayboldu.
**Kök neden:** Hücre sınırı için metin düz kesiliyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sorgu-haritasi#110: liste dosya sınırında kesilir, kaç dosyanın sığmadığı yazılır.
**Kural:** Kesilen her listede kalan sayı yazılır.
**Koruma:** `sorgu-haritasi/tests/xlsx.test.mjs`
**Türdeş:** yok: dosya listesini tek Excel hücresine yazan tek proje Sorgu Haritası. Ekranda kesilen listeler aynı günkü Pareto kaydında sayıldı
**Anahtar:** Excel, 32.767, kesme
