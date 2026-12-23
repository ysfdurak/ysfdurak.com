<!-- bolum: Ürün ve iş mantığı -->
### Yanlış ya da bitmiş kaydın çıkış yolu yoktu
**Etiket:** proje=kalkan,zimmet · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Kalkan ekipman ve DÖF; Zimmet operatör belgesi (24 Aralık 2026)
**Ne oldu:** Hurdaya çıkan forklift listeden çıkmıyor, bağlı riskin puanı kilitli kalıyordu. DÖF'ün termini uzatılamıyor, yanlış açılanı kapatılamıyordu. Zimmet'te yanlış yılla girilen belge yıllarca kapıyı açık tutuyordu.
**Kök neden:** Akış yalnız doğru yolu biliyordu: ekle, yürüt, kapat. "Yanlış girdim", "artık yok", "gecikti" hâlleri yazılmamıştı. Belgede ayrıca en uzak tarih geçerli sayılıyordu.
**Nasıl yakalandı:** Alan uzmanı gözü: sahada bir yıl içinde olacak sıradan olaylar tek tek denendi.
**Düzeltme:** Kullanım dışı ekipman, gerekçeli termin değişikliği (ilk termin ve kaçıncı uzatma görünür), gerekçeli iptal. Geçerli belge iptal edilmemiş son kayıt.
**Kural:** Her kalıcı kayıt türü için üç soru testte cevaplanır: yanlış girildiyse, süresi uzadıysa, artık yoksa ne yapılır? Silinmez; gerekçeyle geçersiz kılınır.
**Koruma:** `kalkan` ve `zimmet` tests/denetim-24.test.js.
**Türdeş:** Arıza Defteri'nde iptal var; Nabız etiketinde F paketinde bakılacak.
**Anahtar:** hurda, kullanım dışı, termin uzatma, iptal, belge iptali
