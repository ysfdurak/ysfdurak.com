<!-- bolum: Ürün ve iş mantığı -->
### "Bağlantısız bildirim" yalnız sayfa zaten açıksa çalışıyordu
**Etiket:** proje=kalkan · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kalkan · `web/app.js`, `web/sw.js` (yeni) (24 Aralık 2026)
**Ne oldu:** Kapsama olmayan yerde QR okutulunca sayfa hiç açılmıyordu; telefondaki kuyruk devreye giremiyordu.
**Kök neden:** Özellik "formu doldururken bağlantı koptu" diye düşünülmüştü. Bağlantının baştan olmadığı durum denenmedi, belge de sınırı yazmadı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi, kod okuması; sonra gerçek tarayıcıda bağlantı kapatılıp açılarak.
**Düzeltme:** Küçük servis çalışanı sayfa dosyalarını saklar; form listesi telefonda durur. Bağlantı varken saklanan kullanılmaz, dosyalar tek seferde yenilenir.
**Kural:** Bağlantısız çalıştığı söylenen özellik, sayfa kapalıyken ve bağlantı baştan yokken denenir. Saklanan dosya bağlantı varken hiç verilmez.
**Koruma:** kalkan `tests/tarayici/cevrimdisi_test.py`
**Türdeş:** zimmet kiosku (sabit cihaz, sayfa hep açık; servis çalışanı yok, dokunulmadı).
**Anahtar:** servis çalışanı, çevrimdışı, QR, önbellek, sürüm karışması
