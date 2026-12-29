<!-- bolum: Claude'un çalışma ortamı -->
### Uzun süren iş rapora yazılıyor ama kesilmiyordu, kırmızı kalan haftalık test hiç yazılmıyordu (tekrar)
**Etiket:** proje=ysfdurak.com,pusula-is-takip,emanet,kiyas,video-zaman-etudu,butce-sapmasi-rapor-otomasyonu,ShiftFlow · tarih=2026-12-30 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** bütün depoların `.github/workflows/*.yml` işleri; `araclar/portfoy/sure.py`; projelerin `hoyrat.yml` tetikleyicisi
**Ne oldu:** Boş beklemeler giderildikten sonra 31 projede açılan PR'lar yine saatlerce bekledi. İşlerin yarısı 1 dakikada bitiyordu ama başlamak için ortanca 8, en çok 24 dakika sıra bekliyordu. Kullanıcı "kalıcı kontrol sağlamıyor muyuz" diye sordu; kontrol yarımdı.
**Kök neden:** (1) 20 dakika sınırı yalnız haftalık raporda vardı, işin kendisinde değildi: 45 işin hiç sınırı yoktu, 56'sınınki 20 dakikanın üstündeydi. Sınırsız iş takılınca 6 saat döner. (2) Haftalık hoyrat testi, şablon kopyası değişince her PR'da baştan koşuyordu; tek satırlık kopya güncellemesi 31 projede yüzlerce iş açtı, GitHub aynı anda yaklaşık 20 iş çalıştırır. (3) Rapor yalnız süreye bakıyordu; altı projenin haftalık testi 26 Aralık'tan beri kırmızıydı ve kimse okumadı.
**Nasıl yakalandı:** Kullanıcı sordu; sıra bekleme süresi ile çalışma süresi ayrı ayrı ölçülünce göründü.
**Düzeltme:** Her işe `timeout-minutes` yazıldı (en çok 20; uzun olanın gerekçesi aynı satırda). Hoyrat kopya güncellemesinde koşmaz; haftalık ve elle koşar. Rapora "ana dalda kırmızı kalan koşular" bölümü eklendi, bir tane varsa denetim kırmızı olur.
**Kural:** Bir sınır yalnız raporda duruyorsa kontrol değildir; işi durduran yere yazılır. Çok depoya aynı değişiklik gidecekse önce kaç iş açacağı sayılır, 20'yi aşıyorsa öbek öbek gönderilir.
**Koruma:** ortak: `araclar/guvenlik/tara.py` `actions-sure-siniri` (sınırsız ya da gerekçesiz uzun iş projenin PR'ında kırmızı); `araclar/portfoy/sure.py` `kirmizi_kalan` ve testi.
**Türdeş:** Bütün depoların iş akışları tarandı; sınırlar aynı işte yazıldı.
**Anahtar:** süre, timeout-minutes, kuyruk, sıra, hoyrat, haftalık, kırmızı, toplu PR
