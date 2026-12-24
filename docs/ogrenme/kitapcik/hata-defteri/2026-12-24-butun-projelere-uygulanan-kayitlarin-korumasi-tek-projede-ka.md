<!-- bolum: Claude'un çalışma ortamı -->
### Bütün projelere uygulanan kayıtların koruması tek projede kalıyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Hata defteri (`tools/hata-defteri-kontrol.py`), ortak tarama (`araclar/guvenlik/tara.py`), bütün proje depoları.
**Ne oldu:** Kullanıcı "onlarca tarama ve teste rağmen sorunlar tekrar çıkıyor" dedi. 17-24 Aralık kayıtlarından 693'ü `uygulanir=hepsi` idi; 571'inin koruması yalnız hatanın bulunduğu projede bir testti. İçe aktarma, İngilizce ve MCP konularında aynı hata kardeş projede yeniden yazıldı.
**Kök neden:** Ders ortak olsa da koruma yerel yazılıyordu. **Türdeş** satırı o gün var olan kodu bir kez arıyor, kardeş projede sonradan yazılan kodu korumuyordu. Ortak kurallar (`tara.py`) ise haftada bir ve birleştikten sonra koşuyordu, yani her zaman bir adım geride kalıyordu.
**Nasıl yakalandı:** Defterin 15 günlük dökümünde "kim yakaladı" ve "koruma nerede" sayıldı: CI 1144 kaydın 40'ını yakaladı, korumaların %86'sı tek projedeydi.
**Düzeltme:** Ortak kurallar artık her projenin PR'ında koşuyor: `araclar/guvenlik/pr_tara.py` PR'ı tabanıyla karşılaştırır ve yalnız PR'ın eklediği orta/YÜKSEK bulguda durur; eski bulgular birleştirmeyi durdurmaz. Projeler bunu `.github/workflows/portfoy-kurallari.yml` ortak iş akışıyla çağırır. `kapsam.py` çağıran iş akışı olmayan depoyu bulgu sayar. Defter denetimi 25 Aralık'tan itibaren `uygulanir=hepsi` kayıttan ortak bir koruma ya da "ortak: yok: <neden>" ister.
**Kural:** Ders bütün projelere uyuyorsa koruması da bütün projelere uyar: önce `tara.py` kuralı (her PR'da koşar), olmuyorsa ortak test (yük, ekran, içe aktarma vakaları), o da olmuyorsa nedeni yazılır.
**Koruma:** `araclar/guvenlik/test_pr_tara.py` (yalnız yeni bulgu durdurur, uçtan uca git deposu); `tools/test_hata_defteri.py` OrtakKoruma; `araclar/portfoy/test_kapsam.py` test_pr_kurallari_olmayan_depo_bulgu; `.github/workflows/portfoy-kurallari.yml`.
**Türdeş:** Bütün depolar: hiçbirinde PR'da ortak kural koşmuyordu. Çağıran iş akışı, bu PR birleştikten sonra her depoya ayrı PR'la eklenecek; eklenmeyen depoyu aylık portföy turunda `kapsam.py` gösterir.
**Anahtar:** ortak koruma, pr_tara, portföy kuralları, türdeş, tekrar eden hata
