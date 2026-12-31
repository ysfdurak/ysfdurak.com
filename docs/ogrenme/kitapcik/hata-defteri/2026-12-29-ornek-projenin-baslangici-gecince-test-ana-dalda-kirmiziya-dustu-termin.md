<!-- bolum: Claude'un çalışma ortamı -->
### Örnek projenin başlangıcı geçince test ana dalda kırmızıya düştü (Termin)
**Etiket:** proje=termin-olasiligi · tarih=2026-12-29 · ciddiyet=dusuk · bulan=ci-test · uygulanir=hepsi
**Nerede:** termin-olasiligi · `tests/e2e/gezinti.py`
**Ne oldu:** Test 28 Aralık 2026'da başlayan bir proje kuruyordu. 29 Aralık'ta proje "geçmişte başlamış" oldu, uygulama doğru davranıp veri tarihi sordu, test beklediği uyarıyı bulamadı. Kod değişmeden ana dal kırmızıydı.
**Kök neden:** Beklenen tarihler sabit yazılmış, tarayıcının saati gerçek bırakılmıştı.
**Nasıl yakalandı:** CSV düzeltmesinin PR testi; aynı test ana dalda da denenince nedenin değişiklik olmadığı görüldü.
**Düzeltme:** Testin tarayıcısında saat 21 Aralık 2026'ya sabitlendi.
**Kural:** Beklentisinde sabit tarih olan tarayıcı testi saati de sabitler.
**Koruma:** termin-olasiligi `tests/e2e/gezinti.py` (sabit saat). ortak: yok: beklenen tarihin bugüne bağlı olup olmadığı koddan otomatik anlaşılamıyor; bütün testler elle tarandı.
**Türdeş:** Playwright kullanan bütün testlerde yakın tarih arandı: Duruş, Nabız, Kesit SQL/Python/Power BI ve Pusula'dakiler yalnız veri, sonucu bugüne bağlı değil.
**Anahtar:** sabit tarih, set_fixed_time, zamana bağlı test
