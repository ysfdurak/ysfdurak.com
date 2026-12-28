<!-- bolum: Claude'un çalışma ortamı -->
### Çevrimdışı ekran testi CI'da ara sıra kırmızıydı: tarayıcının iptal ettiği istek başarısız sayıldı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-28 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `tests/ekran/cevrimdisi_testi.py`
**Ne oldu:** Aynı commit bir koşuda kırmızı, yeniden koşulunca yeşildi. Test, worker dosyaları inerken sayfadan ayrılıyor; tarayıcı isteği iptal ediyor (`net::ERR_ABORTED`).
**Kök neden:** CI'daki Playwright 1.66 iptali bildiriyor, yereldeki 1.63 bildirmiyordu; yerelde 27 koşuda hiç görülmedi.
**Nasıl yakalandı:** Denetçi testi CI'daki sürümle ve yük altında 25 kez koştu, 20'si kırmızıydı.
**Düzeltme:** sorgu-haritasi #83: `ERR_ABORTED` başarısız istek sayılmaz, öteki hatalar sayılır.
**Kural:** CI'da ara sıra kırmızı olan test yeniden koşulup geçilmez; önce CI'daki araç sürümüyle ve yük altında yinelenir.
**Koruma:** sorgu-haritasi `tests/ekran/cevrimdisi_testi.py` (CI).
**Türdeş:** measure-sieve'de aynı test vardı, düzeltildi (#65). Ortak `rol_ekran.py` iptali hata saymıyor; `explore.py` nedeniyle birlikte yazıyor. Başka depoda bu dinleyici yok.
**Anahtar:** Playwright, requestfailed, ERR_ABORTED, kararsız test, service worker, çevrimdışı
