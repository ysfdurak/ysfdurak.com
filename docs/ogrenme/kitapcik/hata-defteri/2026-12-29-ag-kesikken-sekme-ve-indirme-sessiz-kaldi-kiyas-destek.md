<!-- bolum: Arayüz -->
### Ağ kesikken sekme ve Excel indirme sessiz kaldı (Kıyas, Destek, Emanet)
**Etiket:** proje=kiyas,destek-merkezi,emanet · tarih=2026-12-29 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=hepsi
**Nerede:** kiyas · `web/js/app.js` `setMode`, `exportXlsx`; destek-merkezi · `app/ui.tsx` `download`; emanet · `web/app.js` döküm dosyası
**Ne oldu:** Bu parçalar ilk kullanımda sunucudan yükleniyor. O anda ağ kesikse Kıyas'ta Aylar sekmesi boş açılıyor, Destek'te Excel düğmesi hiçbir şey yapmıyordu; hata yalnız geliştirici konsolundaydı. Yeni sürüm çıkınca açık kalan sayfada da eski parçanın adresi bulunmayabilir.
**Kök neden:** Açılışı hızlandırmak için `import()` ile bölünen kod, ağ isteği olarak düşünülmedi; başarısız olabileceği yazılmadı.
**Nasıl yakalandı:** Kıyas'ın hoyrat testi (rastgele kullanım, "bağlantı gitti geldi" adımı). Test 27 Aralık'tan beri gecede kırmızıydı, kimse okumamıştı.
**Düzeltme:** Üçü de nedeni ekranda söyler; bağlantı gelince aynı düğme çalışır.
**Kural:** `import()` ile yüklenen her parça bir ağ isteğidir: hatası yakalanır ve kullanıcıya ne yapacağı söylenir.
**Koruma:** kiyas `tests/arayuz_test.py` (ağ yokken Aylar ve Excel). ortak: `sablonlar/ekran-testleri/hoyrat.py` rastgele bölümü ağı kesip açar, yakalanmayan sayfa hatasını bulgu sayar.
**Türdeş:** Bütün depolarda tarayıcıdaki `import()` çağrıları tarandı: Destek ve Emanet aynı hatadaydı, düzeltildi. Kesit Excel, Nabız, İngilizce Atölyesi, Pusula hatayı zaten yakalıyor; Arıza Defteri'nde parça dosya seçilince yakalayan blokta yükleniyor.
**Anahtar:** import(), dinamik yükleme, çevrimdışı, sessiz düğme, hoyrat
