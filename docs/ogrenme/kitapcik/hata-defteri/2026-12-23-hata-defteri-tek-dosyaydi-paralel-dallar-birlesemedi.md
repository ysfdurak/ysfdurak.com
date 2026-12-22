<!-- bolum: Claude'un çalışma ortamı -->
### Hata defteri tek dosyaydı, paralel dallar birleşemedi
**Etiket:** proje=ortak, claude-ortami · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `docs/ogrenme/kitapcik/hata-defteri.md` ve ondan üretilen `hata-defteri.json`, `kitapcik-kalite.json`, `docs/ALAN_HARITASI.md`.
**Ne oldu:** Aynı anda çalışan oturumların hepsi yeni kaydı aynı dosyaya ekliyor, üretilen dosyaları da dalda taşıyordu. Biri birleşince ötekiler çakışıyor, güncellenip 20 dakikayı aşan denetimi baştan bekliyordu. ysfdurak.com#577 yeşile dönmeden tekrar tekrar geride kaldı.
**Kök neden:** Birbirinden bağımsız kayıtlar ortak tek dosyada tutuluyordu; kaynaktan her an üretilebilen dosyalar da depoya işleniyordu.
**Nasıl yakalandı:** #577'nin arka arkaya "dal ana dalın gerisinde" diye durmasından.
**Düzeltme:** Her yeni kayıt kendi dosyasında (`docs/ogrenme/kitapcik/hata-defteri/`). Eski dosya arşiv olarak kaldı. Üç üretilen dosya depodan çıktı, CI'da üretilip denetleniyor.
**Kural:** Paralel çalışılan depoda her kayıt ayrı dosyada tutulur; kaynaktan üretilen dosya dala konmaz, gerektiği yerde üretilir.
**Koruma:** `tools/hata-defteri-kontrol.py` arşive yeni kayıt girmesini ve ayrı dosyanın biçim hatasını reddeder; `tools/test_hata_defteri.py` iki dalın aynı anda kayıt ekleyip çakışmadan birleştiğini gerçek git deposunda dener.
**Türdeş:** Öteki depolarda ortak bir kayıt defteri yok; `docs/YAPILACAKLAR.md` aynı türden tek liste, çakışması bu işte çözülmedi.
**Anahtar:** çakışma, birleştirme, paralel oturum, üretilen dosya
