<!-- bolum: Sunucu, yük ve yayın -->
### Pencere testi bazen CSP'ye takılıyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=dusuk · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** `tests/ekran/desktop_dugmesi_testi.py`
**Ne oldu:** Aynı kod bir koşuda geçti, sonrakinde `unsafe-eval` hatasıyla kırmızı oldu.
**Kök neden:** `wait_for_function` metin ifadeyi sayfanın içinde tekrar tekrar değerlendirir. İlk bakışta doğruysa sorun çıkmaz; değilse ikinci bakış sayfanın CSP'sine takılır. Sonuç, sayfanın ne kadar hızlı hazır olduğuna bağlıydı.
**Nasıl yakalandı:** PR denetiminde; önce yerelde de bir kez görülmüş, araç sürümüne yorulmuştu. Aynı hata CI'da çıkınca tekrar bakıldı.
**Düzeltme:** `evaluate` ile Python tarafında beklenir (`bekle`).
**Kural:** `unsafe-eval` izni olmayan sayfada `wait_for_function` metinle kullanılmaz; `evaluate` döngüsü ya da `wait_for_selector` kullanılır. Yerelde görülen "ortam hatası" nedeni bulunmadan geçilmez.
**Koruma:** `tests/ekran/desktop_dugmesi_testi.py` → `bekle`; iş akışı "Testler" her PR'da koşar.
**Türdeş:** Öteki ekran testleri başlıksız yerel sunucuda koşar, CSP uygulanmaz; HTML içine yazılmış CSP'si olan tek sayfa pencere sürümü.
**Anahtar:** Playwright, wait_for_function, CSP, unsafe-eval, rastlantısal test
