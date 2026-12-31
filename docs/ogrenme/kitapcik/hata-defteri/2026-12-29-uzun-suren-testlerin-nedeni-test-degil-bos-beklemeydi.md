<!-- bolum: Claude'un çalışma ortamı -->
### Uzun süren testlerin nedeni test değil, boş beklemeydi (tekrar)
**Etiket:** proje=ysfdurak.com,termin-olasiligi,ivme-oneri-kaizen,tesvik-laboratuvari,kesit-python · tarih=2026-12-29 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** bütün depoların `playwright install --with-deps` satırları; ysfdurak.com · `sablonlar/ekran-testleri/hoyrat.py`, `sablonlar/kurum-paketi/yuk/ortak/calistir.sh`
**Ne oldu:** 20 dakikayı aşan işler haftalık raporda yazıyordu; Claude nedenini aramadan listeye "henüz bakmadım" diye koydu, kullanıcı hatırlattı. Günlüklerin zaman damgasına bakınca üç ayrı bekleme çıktı.
**Kök neden:** (1) `--with-deps`, her koşuda Ubuntu yansısından 22 MB Uzak Doğu yazı tipi indiriyordu; yansı saniyede 23 KB verince 16 dakika sürdü, Teşvik'in testi süre sınırında kesildi. (2) Hoyrat testi kapalı alanlara da yazmaya çalışıyor, Playwright her birinin açılmasını 4 saniye bekliyordu; Termin'de ekran başına 13 kapalı alan, 7 metin. (3) Yük testinin komşu kipinde yedi komşu 12'şer tarayıcıyla sırayla kaydediliyordu, oysa her rolün yalnız ilk tarayıcısı kaydediliyor.
**Nasıl yakalandı:** Kullanıcı "uzun sürerse kes, sebebini bulup düzelt" kuralını hatırlattı.
**Düzeltme:** Yazı tipi indirme bütün depolardan kalktı; kapalı alan atlanıyor (Termin yazı bölümü 22 dakikadan 5,6 dakikaya indi); komşular rol başına bir tarayıcıyla, dörder dörder kaydediliyor.
**Kural:** Süre raporundaki iş aynı oturumda incelenir: önce günlükteki en uzun boşluk bulunur (hangi iki satırın arasında), sonra düzeltilir. "Bakılmadı" diye bırakılmaz.
**Koruma:** ortak: `araclar/guvenlik/tara.py` `actions-yazi-tipi` (her projenin PR'ında koşar); `sablonlar/ekran-testleri/test_hoyrat.py` kapalı alan testi (eski kodda 230 saniye sürüp kırmızı oluyor); 20 dakika sınırı `araclar/portfoy/sure.py`.
**Türdeş:** `--with-deps` bütün depolarda arandı, hepsinden kaldırıldı.
**Anahtar:** süre, with-deps, apt, yazı tipi, kapalı alan, fill, komşu kaydı
