<!-- bolum: Arayüz -->
### Kesit ana sayfası ders listelerine bağlanmıyordu, 355 ders hiç taranmadı
**Etiket:** proje=ysfdurak.github.io · tarih=2026-12-28 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** kesit.ysfdurak.com ana sayfası (`index.html`)
**Ne oldu:** Search Console 752 Kesit adresinin 355'ini "Keşfedildi - şu anda dizine eklenmiş değil" gösterdi; Google bu dersleri site haritasından biliyor ama hiç açmamıştı. Ana sayfada yalnız uygulamalara bağlantı vardı; bir derse ulaşmak için uygulama → ders listesi → ders yolu gerekiyordu. Konu arayan ziyaretçi de ders listesini ana sayfada göremiyordu.
**Kök neden:** Ders sayfaları sonradan, arama için üretildi ve yalnız uygulamaların alt bağlantısından erişilir bırakıldı. Aynı eksik iki gün önce ysfdurak.com Türkçe ana sayfasında düzeltilmişti; Kesit o gün yanlış okunan sayı yüzünden "sorunsuz" sayılıp türdeş taramaya girmedi.
**Nasıl yakalandı:** Dizin dışı liste alan adına göre sayıldı, sonra ana sayfanın bağlantıları tarayıcıda listelendi (ders bağlantısı 0).
**Düzeltme:** Ana sayfaya "Bir konuyu mu arıyorsun?" bölümü: dört ders listesi ve 22 temel ders. Eksik bağlantının taranmamanın tek nedeni olduğu kanıtlı değil; adres de Aralık ortasında değişti, yeni adresin taranması zaman alır.
**Kural:** Arama için üretilen sayfa kümesinin listesi ana sayfadan tek tıkla açılır; küme site haritasına konup bırakılmaz.
**Koruma:** `ysfdurak.github.io/tools/ders-baglanti.py`, `vaka-tutarlilik.yml` içinde her PR'da ve haftalık koşar: dört liste bağlantısı, bağlanan dersin varlığı, yazılan ders sayısı. ysfdurak.com için karşılığı `scripts/ic-baglanti.test.mjs`.
**Türdeş:** ysfdurak.com düzeltilmişti; İngilizce Atölyesi ana sayfası konu dizinine bağlanıyor. Excel'in ders sayfası yok.
**Anahtar:** SEO, iç bağlantı, Kesit, ders listesi, Keşfedildi dizine eklenmedi, Search Console
