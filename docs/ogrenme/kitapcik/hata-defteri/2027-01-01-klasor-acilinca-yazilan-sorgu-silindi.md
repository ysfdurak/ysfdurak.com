<!-- bolum: Arayüz -->
### Klasör açılınca yazılan sorgu silindi
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Sorgu Haritası · web/js/app.js readFiles
**Ne oldu:** Yazı geri getirilemedi.
**Kök neden:** Klasör yolu yazıyı saklama adımını atlıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sorgu-haritasi#110: açmadan önce yazı saklanır.
**Kural:** Ekranı değiştiren her yol, yazılanı saklayan aynı adımdan geçer.
**Koruma:** `sorgu-haritasi/tests/ekran/proje_testi.py` (CI)
**Türdeş:** yok: yazı kutusu ile klasör taramasını aynı ekranda değiştiren tek proje Sorgu Haritası
**Anahtar:** klasör, yazı kaybı
