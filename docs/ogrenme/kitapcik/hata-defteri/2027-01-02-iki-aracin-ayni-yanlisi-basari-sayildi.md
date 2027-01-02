<!-- bolum: Belge ve içerik doğruluğu -->
### İki aracın aynı yanlışı başarı sayıldı
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `docs/KURAL_KARSILASTIRMASI.md`, `web/js/okunurluk.js`
**Ne oldu:** "Öteki aracın 2.082 görselinden 1.846'sını biz de buluyoruz" yazıldı ve yayımlandı. 761'i üzerinde hiç yazı olmayan düğmeydi; iki araç da yersiz yere "okunmuyor" diyordu. Yerinde olan 1.321 görselde oran 1.085'ti.
**Kök neden:** Öteki aracın bulgusu doğru cevap anahtarı gibi kullanıldı. Yalnız bizde olup onda olmayanlara ve onda olup bizde olmayanlara bakıldı; ikisinde de olanlar hiç okunmadı.
**Nasıl yakalandı:** Sonraki sürümde boş yazılı düğme elenince örtüşme birden 1.264'e düştü, eksilenler açılıp dosyadan okundu.
**Düzeltme:** Boş düğme söylenmiyor; belge ve durum satırı düzeltilmiş sayıyla ve nedeni yazılarak güncellendi.
**Kural:** İki aracın örtüşmesi doğruluk ölçüsü değildir. Karşılaştırmada üç kümeden de (yalnız biz, yalnız o, ikisi) örnek açılıp dosyadan okunur; öteki aracın yersiz bulguları paydadan çıkarılır ve sayısı yazılır.
**Koruma:** `tests/hata-ayiklama.test.mjs` → "Karşıtlık: düğme yazısı bakılır, boş başlık ve alt başlık sayılmaz" (boş düğme eklendi). Karşılaştırma adımı otomatikleşmiyor: öteki aracın bulgusunu okumak yargı ister.
**Türdeş:** Sorgu Haritası karşılaştırmalarında cevap anahtarı yerleştirilen hatadır, öteki araç değil.
**Anahtar:** karşılaştırma, örtüşme, cevap anahtarı, yersiz uyarı, rakip, Measure Sieve
