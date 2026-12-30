<!-- bolum: Sunucu, yük ve yayın -->
### Nabız Analiz yanlış ayarı sessizce başka değere çeviriyordu
**Etiket:** proje=nabiz-analiz · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** nabiz-analiz 0.2.1 · `analiz/config.py`
**Ne oldu:** `ARIZA_DEFTERI_URL=https://` kabul edildi. `PLANSIZ_CARPAN` için "abc" ve "2,5" 2'ye, NaN 1'e, 50 10'a dönüyordu; bakım aralığı önerisi kurumun yazmadığı çarpanla hesaplanır, ekranda iz kalmazdı.
**Kök neden:** Hata yakalanınca varsayılan, sınır aşılınca sınır değeri kullanılıyor, ikisi de bildirilmiyordu. Adreste yalnız şemaya bakılıyordu.
**Nasıl yakalandı:** Dış raporun maddesi değerler tek tek çalıştırılarak denendi (raporun "NaN aynen kullanılır" iddiası yanlıştı).
**Düzeltme:** nabiz-analiz #40: yarım adres ve geçersiz sayı açık hata verir, servis başlamaz; ondalık virgül okunur, boş ayar varsayılandır.
**Kural:** Sonucu değiştiren ayar yanlışsa servis başlamaz ve ayarın adını yazar; sessizce varsayılana ya da sınıra çekilmez.
**Koruma:** `nabiz-analiz/tests/test_config.py`.
**Türdeş:** Aynı sessiz sınıra çekme Nabız, Arıza Defteri, Kalkan, Zimmet, Diyalog ve Pusula `server/config.js` ile `sablonlar/python-servis/servis/config.py` içinde var. Çoğu süre ve istek sınırı, sonucu değiştirmez; geçersiz ayar kurulumu durdurmasın diye bilerek bırakıldı (kullanıcı kararı, 30 Aralık 2026). Arıza Defteri `GECMIS_GUN` ariza-defteri taslak PR 84 ile düzeltiliyor: yalnız örnek veriyi etkiliyor, kurum verisini değil.
**Anahtar:** ayar, ortam değişkeni, varsayılan, NaN, ondalık virgül, netloc, PLANSIZ_CARPAN
