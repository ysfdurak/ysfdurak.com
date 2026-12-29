<!-- bolum: Arayüz -->
### Dosya seçici testi ara sıra düşüyordu, ortak ekran testi aynı hatayı yutuyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow · `tests/test_web_klavye.py`; ysfdurak.com · `sablonlar/ekran-testleri/ekran_testleri.py`, `hoyrat.py`, `sablonlar/kurum-paketi/yuk/ajan.py`
**Ne oldu:** Aynı commit'in iki CI koşusundan biri "filechooser" olayını 30 saniye bekleyip düştü, öteki geçti. Ortak ekran testinin "fotoğraf çek/seç" denetimi aynı kalıbı taşıyordu ama hatayı `except: continue` ile yutuyordu: olay kaçınca denetim yapılmadan yeşil görünüyordu.
**Kök neden:** Playwright `expect_file_chooser` yakalama isteğini yanıtını beklemeden yollar; yüklü makinede tıklama ondan önce işlenir, düğme tıklanır ama olay gelmez.
**Nasıl yakalandı:** Uygulamasız en küçük sayfada, yük altında 80 denemenin 23'ü düştü; düşenlerin hepsinde düğme tıklanmıştı.
**Düzeltme:** Ortak `dosya_secici(sayfa, eylem)`: dinleyici önce kurulur, deneme girdisiyle çalıştığı görülür, sonra eylem yapılır (80'de 0). Tıklanamayan düğme "denetlenemedi" bulgusudur; seçici açmayan düğme ayrı döner.
**Kural:** Ara sıra düşen test yeniden koşulup geçilmez, yarışı bulunur. Olay bekleyen test, dinleyicinin çalıştığını gördükten sonra eylemi yapar; denetim betiği yakaladığı hatayı sessizce geçmez.
**Koruma:** ysfdurak.com `sablonlar/ekran-testleri/test_ekran_testleri.py`, `sablonlar/kurum-paketi/yuk/test_ajan_hazirlik.py` (`test_dosya_secici_yakalama_kurulmadan_tiklamaz`) ve `test_duzen.py` (`test_denetlenemeyen_cek_sec_dugmesi_sessiz_gecilmez`); `site-kontrolu.yml` her PR'da koşar. Ortak: `araclar/guvenlik/tara.py` `kopya-sapma` kuralı eski kopyayı her projenin PR'ında bildirir.
**Türdeş:** ShiftFlow'un dört tarayıcı testi kendi dalında aynı yolla düzeltildi. `ekran_testleri.py` ve `hoyrat.py` kopyası 30 depoda (liste PR'da), ayrı ayrı yenilenecek; `ajan.py` yalnız burada. `araclar/tanitim/is-etudu/cek.py` ve `cekdar.py` aynı kalıbı tek seferlik çekim için kullanıyor, bırakıldı.
**Anahtar:** playwright, expect_file_chooser, filechooser, yarış, zamanlama, ara sıra düşen test, yutulan hata, çek/seç
