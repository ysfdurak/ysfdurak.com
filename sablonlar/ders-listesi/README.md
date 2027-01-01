# Ders okuma listesi: konu arama ve üç kısa giriş

`kesit.ysfdurak.com/<uygulama>/ders/` sayfasının üst bölümü. ChatGPT'den gelenlerin çoğu buraya iner; telefonda 10 ekran boyu düz
bağlantı listesi yerine önce arama, altında "Hiç bilmiyorum / Biraz biliyorum / İşim için lazım", sonra liste görünür.

- **Tek dosya:** `ders-listesi.js` hem derlemede (`DERS_LISTESI.uygula(html, proje)`) hem tarayıcıda çalışır.
- **Nerede:** Kesit Python, SQL, Power BI ve İstatistik. Her deponun ders sayfası üreteci `uygula`yı çağırır ve betiği `ders/` klasörüne kopyalar.
  Kesit Excel'in okuma listesi yok. Yeni uygulama `UYGULAMA` tablosuna eklenir (üç girişin adresi ve örnek aramalar).
- **Ölçüm:** `ders-ara`, `ders-ara:yok`, `kapi:yeni|biraz|is`. Aranan kelime gönderilmez.
- **JavaScript yoksa** arama kutusu gizli kalır, girişler ve liste çalışır.
- **Test:** `python3 sablonlar/ders-listesi/test_ders_listesi.py` (CI, örnek liste); gerçek depolarla: sonuna depo klasörlerini ekle.
- **Değişince:** `python3 araclar/portfoy/kopya_yay.py ../kesit-python ../kesit-sql ../kesit-powerbi ../kesit-istatistik --yaz`, sonra listeyi yeniden üret.
