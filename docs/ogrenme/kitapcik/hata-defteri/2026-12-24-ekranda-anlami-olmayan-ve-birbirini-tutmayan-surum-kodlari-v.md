<!-- bolum: Belge ve içerik doğruluğu -->
### Ekranda anlamı olmayan ve birbirini tutmayan sürüm kodları (V9, V7, V6)
**Etiket:** proje=kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-istatistik `docs/index.html`, `docs/v9-app.js`, `docs/business-ui.js` (24 Aralık 2026)
**Ne oldu:** Yan menü ve sayfa başlığı "V9" yazıyordu, görev paneli V10'du, kalite sayfası "V7" ve "V6 inceleme notu" diyordu.
**Kök neden:** Geliştirme aşamasının adı arayüz metnine yazılmış, sonraki aşamada güncellenmemişti.
**Nasıl yakalandı:** Denetimde ekranlar gezilirken.
**Düzeltme:** Sürüm kodları ekrandan kaldırıldı. Dosya adları ve kayıt anahtarları aynı kaldı. Menü adları değişmedi (karar bekliyor).
**Kural:** Geliştirme aşaması kodu kullanıcı ekranına yazılmaz; sürüm gerekiyorsa tek yerden okunur.
**Koruma:** kesit-istatistik `tests/tarayici_on_test.py` (16 ekranda "V5–V19" aranır)
**Türdeş:** kesit-istatistik'in 16 ekranı. Öteki depolar bu gözle taranmadı.
**Anahtar:** sürüm rozeti, V9, V10, kullanıcı dili
