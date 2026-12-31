<!-- bolum: Belge ve içerik doğruluğu -->
### Türkçe ana sayfa rehberlere doğrudan bağlanmıyordu, 22 rehber dizine girmedi
**Etiket:** proje=ysfdurak.com · tarih=2026-12-26 · ciddiyet=orta · bulan=canli-izleme · uygulanir=statik
**Nerede:** `src/components/HomePage.astro` (Türkçe rehber bölümü), `src/layouts/Guide.astro`, `public/_redirects` (26 Aralık 2026)
**Ne oldu:** Search Console'da 33 Türkçe rehberin 22'si ve beş Türkçe proje sayfası "Tarandı, şu anda dizine eklenmiş değil" durumundaydı; 18 İngilizce rehberin hiçbiri bu listede değildi. NIOSH rehberi 25 Aralık'ta taranmış, getirme başarılı, canonical ve hreflang doğruydu. Ayrıca siteden kaldırılan iki proje sayfası (WDL, Toplama Rotası) 404 veriyordu.
**Kök neden:** Kanıtlanmış değil, en güçlü aday: Türkçe ana sayfa rehberlere yalnız küme başlığı (`/tr/rehber/#kume`) üzerinden bağlanıyordu, İngilizce ana sayfa her rehbere doğrudan. Türkçe rehberler ana sayfadan iki tık uzakta ve tek kaynaktan besleniyordu. Öteki adaylar: 16 Aralık toplu güncellemesinden sonra yeniden değerlendirme, Türkçe aramada yerleşik rakipler. Proje sayfası kaldırılırken eski adresine yönlendirme yazılmamıştı.
**Nasıl yakalandı:** Dizin raporundaki 160 adres alan adına ve klasöre göre sayılınca (Türkçe 22, İngilizce 0).
**Düzeltme:** Türkçe ana sayfada her kümenin altında rehberlerine doğrudan bağlantı; rehberlerde BreadcrumbList işaretlemesi; iki eski proje adresi Rota'ya 301.
**Kural:** Dizine girmesi istenen her sayfa ana sayfadan doğrudan bağlantı alır; iki dilin ana sayfası aynı bağlantı derinliğini verir. Siteden kaldırılan sayfanın eski adresi aynı PR'da yönlendirilir. Dizin raporu toplam sayıyla değil, adresler türüne göre sayılarak okunur.
**Koruma:** `scripts/ic-baglanti.test.mjs` (site kontrolü, her PR): iki dilde ana sayfadan her rehbere bağlantı, her rehberde üç basamaklı gezinti yolu, bilinen eski adreslerin yönlendirmesi ve hedefin derlemede varlığı. Eski kodda dört testi kırmızı. Dizine girip girmediği otomatik denetlenmiyor: Search Console verisi dışarıdan okunamıyor; 4 Ocak 2027 görevi elle bakar.
**Türdeş:** İngilizce Atölyesi'nin 100, Kesit'in 21 sayfası aynı durumda; bu işte bakılmadı (ayrı depolar, önce bu düzeltmenin etkisi ölçülecek).
**Anahtar:** SEO, Search Console, Tarandı dizine eklenmedi, iç bağlantı, ana sayfa, rehber, BreadcrumbList, 404, yönlendirme
