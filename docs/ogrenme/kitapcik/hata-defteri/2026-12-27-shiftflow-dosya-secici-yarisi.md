<!-- bolum: Arayüz -->
### Dosya seçici testi ara sıra düşüyordu: yakalama isteği beklenmeden tuşa basılıyordu
**Etiket:** proje=ShiftFlow · tarih=2026-12-27 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow · `tests/test_web_klavye.py` (`test_dosya_yukleme_klavyeyle_acilir`)
**Ne oldu:** Aynı commit'in iki CI koşusundan biri "filechooser" olayını 30 saniye bekleyip düştü.
**Kök neden:** Playwright `expect_file_chooser` yakalama isteğini yanıtsız gönderir; yüklü makinede Enter ondan önce işlenir, düğme tıklanır ama olay gelmez.
**Nasıl yakalandı:** Uygulamasız en küçük sayfada, yük altında 80 denemenin 23'ü düştü; düşenlerin hepsinde düğme tıklanmıştı.
**Düzeltme:** ShiftFlow #73: dinleyici önce kurulur, çalıştığı görülür, sonra tuşa basılır (80'de 0).
**Kural:** Ara sıra düşen test yeniden koşulup geçilmez; olay bekleyen test, dinleyicinin kurulduğunu gördükten sonra eylemi yapar.
**Koruma:** ShiftFlow `tests/test_web_klavye.py`, ortak yardımcı (tests/dosya_sec.py) ile (dört test bunu kullanır; `windows.yml` linux işi, her PR'da) · ortak: yok: davranış kod kalıbından taranamaz.
**Türdeş:** ysfdurak.com ortak ekran testleri (`sablonlar/ekran-testleri`) ve yük ajanı aynı kalıbı taşıyor; düzeltmesi ayrı PR'da bekliyor.
**Anahtar:** playwright, expect_file_chooser, yarış, zamanlama, ara sıra düşen test
