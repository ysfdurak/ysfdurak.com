<!-- bolum: Arayüz -->
### Kural ayarı açık taramayı değiştirmedi
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Sorgu Haritası · web/js/app.js
**Ne oldu:** Ekranda eski ayarın sonucu kaldı.
**Kök neden:** Ayar dinleyicisi yalnız tek sorgu görünümünü yeniliyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sorgu-haritasi#110: tarama yenilenir ya da eski olduğu yazılır.
**Kural:** Ayar değişince ona bağlı her görünüm ya yenilenir ya eskidiğini söyler.
**Koruma:** `sorgu-haritasi/tests/ekran/proje_testi.py` (CI)
**Türdeş:** yok: kural ayarı ile proje taraması iki ayrı görünüm olan tek proje bu
**Anahtar:** kural ayarı, bayat sonuç
