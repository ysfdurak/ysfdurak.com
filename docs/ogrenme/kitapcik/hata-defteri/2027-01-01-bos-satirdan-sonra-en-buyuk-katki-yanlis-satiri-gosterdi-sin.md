<!-- bolum: Ürün ve iş mantığı -->
### Boş satırdan sonra "en büyük katkı" yanlış satırı gösterdi, sınırda "+0 cm" yazdı
**Etiket:** proje=durus-ergonomi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** durus-ergonomi `uygulama.js` › gürültü, titreşim, LiFFT ve DUET hesapları; çalışma yüksekliği
**Ne oldu:** Önlem yanlış kaynağa yöneldi. Çalışma yüksekliğinde sınır yarım santim aşılınca "Yüzey yüksek (0 cm)" yazdı, düzey ise uygundu.
**Kök neden:** Satırlar boşlar elendikten sonra numaralanıyordu. Metin yuvarlanmamış, düzey yuvarlanmış farka bakıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** durus-ergonomi#131: numara elemeden önce verilir; metin ve düzey aynı yuvarlanmış farka bakar.
**Kural:** Kullanıcının gördüğü satır numarası süzmeden önce bağlanır. Ekrana yazılan sayı ile karar aynı yuvarlanmış değerden çıkar.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` › test_bos_satir_ve_yarim_santim
**Türdeş:** yok: satır satır maruziyet toplayıp en büyük katkıyı adıyla gösteren hesaplayıcılar yalnız Duruş'ta; sitedeki hesaplayıcıların sınır yuvarlaması "Aydınlatma 749,99 lx" kaydında
**Anahtar:** en büyük katkı, boş satır, satır numarası, +0 cm, yuvarlama, çalışma yüksekliği
