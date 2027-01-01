<!-- bolum: Sunucu, yük ve yayın -->
### Ekran testleri demonun ağ başına alan sınırını doldurdu, giriş 503 aldı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=ci-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `.github/workflows/test.yml`, `lib/vitrin.ts`
**Ne oldu:** Yeni ekran testleri eklenince rol düğmesiyle giriş 503 verdi, PR kırmızı kaldı. Uygulama hatası değildi.
**Kök neden:** Demoda bir ağdan saatte 20 ziyaretçi alanı açılabilir; bütün testler tek adresten geliyor ve daha fazlasını açıyordu.
**Nasıl yakalandı:** CI'da ekran testi kırmızı oldu; 25 girişin ilk 20'sinin 200, sonrasının 503 aldığı denenerek doğrulandı.
**Düzeltme:** ivme-oneri-kaizen#161: sınır `IVME_DEMO_SAATLIK_ALAN` ayarıyla büyütülebilir; yalnız ekran işinin sunucusu büyütür, canlıda 20 kalır. Test hatası artık yanıtın metnini de yazar.
**Kural:** Kötüye kullanım sınırı olan uygulamada test sunucusu sınırı ayarla yükseltir; sınırın kendisi ayrı testte denenir.
**Koruma:** `ivme-oneri-kaizen/tests/vitrin.integration.cjs` (sınır, ayar ve geçersiz ayar)
**Türdeş:** Ziyaretçi sınırı olan demolar arandı; testlerin kendi sınırına takılıp takılmayacağına bakıldı (iş akışları okundu). `git grep -E "DEMO_PER_IP_HOUR|IP_GUNLUK_ALAN|DEMO_GUEST_PER_IP|MAX_SCOPES_IP_HOUR|ZIYARETCI_GUNLUK|SITE_GUNLUK_OTURUM|saatlikIpSiniri"`: ysfdurak.com@c460ad163e: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 3 dosya eşleşti (sınır sabit 20; vitrin testi 18 alan açar, iş akışında notu var. Ekran testi ziyaretçi alanı açmayan kipte koşar) · pusula-is-takip@31cee8fae0: 4 dosya eşleşti (ayarı var, sınır ayrı testte denenir. PR'daki ekran testi sunucusuz tasarım demosunda koşar) · destek-merkezi@95b5b77901: 6 dosya eşleşti (ekran testinin sunucu ayarında 1000, sınır ayrı testte denenir) · diyalog-atolyesi@2ecc7c54a6: 6 dosya eşleşti (ekran ve hoyrat işleri sınırı 10000'e çıkarır) · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@106ed62e71: 4 dosya eşleşti (ekran ve hoyrat işleri sınırı yükseltir) · zimmet@874989d73c: 4 dosya eşleşti (ekran işi 100, hoyrat 100000 verir) · kalkan@45b3c1d7d6: 5 dosya eşleşti (ekran ve hoyrat işleri 100 verir) · emanet@dc4ada0188: 2 dosya eşleşti (hoyrat işi sınırı yükseltir) · ariza-defteri@240ca2d531: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** 503, çok yoğun, ziyaretçi alanı, hız sınırı, ekran testi
