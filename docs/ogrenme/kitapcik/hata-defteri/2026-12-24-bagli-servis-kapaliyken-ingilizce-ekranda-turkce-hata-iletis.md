<!-- bolum: Ürün ve iş mantığı -->
### Bağlı servis kapalıyken İngilizce ekranda Türkçe hata iletisi çıkıyordu
**Etiket:** proje=nabiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz · `server/entegrasyon.js` (24 Aralık 2026)
**Ne oldu:** Arıza Defteri ya da Nabız Analiz yanıt vermeyince İngilizce Kayıp, A3 ve Bakım ekranlarında "Arıza Defteri'ne ulaşılamadı (bağlantı)." yazıyordu.
**Kök neden:** İleti `__()` dışında kurulmuştu; çeviri denetimi bu dosyayı taramadığı için uyarmadı. Ekran testi servisler ayaktayken koştuğundan kutu hiç görünmedi.
**Nasıl yakalandı:** Hata kutusu kuralı servissiz çalışan Nabız'da denenirken (24 Aralık 2026).
**Düzeltme:** Dört ileti çevrildi.
**Kural:** Ekrana ulaşan hata iletisi, hangi dosyada atılırsa atılsın `__()` ile yazılır; İngilizce ekran bağlı servis kapalıyken de denenir.
**Koruma:** nabiz `tests/denetim-24.test.js`
**Türdeş:** Aynı dosyada gönderim kuyruğunun iletileri Türkçe kalır (kayda Türkçe yazılır); öteki depolar bu gözle taranmadı.
**Anahtar:** İngilizce, hata iletisi, entegrasyon, dış servis, çeviri
