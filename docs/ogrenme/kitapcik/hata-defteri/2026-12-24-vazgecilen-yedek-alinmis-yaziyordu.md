<!-- bolum: Arayüz -->
### Vazgeçilen yedek "bugün alındı" yazıyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `index.html` (`downloadBackup`), `desktop/main.js`
**Ne oldu:** Masaüstünde "Yedeği indir" kaydetme penceresini açarken ekran "Son yedek bugün alındı" yazdı. Pencereden vazgeçilse de yazı kalıyordu; kullanıcı yedeği var sanırdı.
**Kök neden:** Sayfa indirmeyi başlatınca iş bitti sayıyordu. Tarayıcıda dosya hemen iner, masaüstünde önce pencere açılır; aradaki fark düşünülmemişti.
**Nasıl yakalandı:** Gerçek Windows'ta 2.0.17 kurulmadan önce yedek alınırken.
**Düzeltme:** durus-ergonomi#91: masaüstü kabuğu indirmenin sonucunu sayfaya bildirir, tarih yalnız dosya kaydedilince yazılır.
**Kural:** "Kaydedildi, alındı, gönderildi" yazısı işlemin başlamasına değil bitmesine bağlanır; vazgeçme yolu da denenir.
**Koruma:** durus-ergonomi `tools/e2e/masaustu-test.mjs`: vazgeçilen yedek alınmış sayılmıyor (masaustu.yml'de, Windows'ta)
**Türdeş:** Yerel klonlarda Electron kullanan başka depo yok. Tarayıcıda sayfa kaydetme sonucunu öğrenemez, orada davranış aynı kaldı.
**Anahtar:** yedek, farklı kaydet, vazgeç, will-download, son yedek, electron
