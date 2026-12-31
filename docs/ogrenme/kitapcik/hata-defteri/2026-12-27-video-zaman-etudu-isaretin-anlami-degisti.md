<!-- bolum: Ürün ve iş mantığı -->
### Var olan bir işaretin anlamı düzeltme sırasında değişti, kayıtlı etütlerin standart süresi oynadı
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** video-zaman-etudu, `Web/js/core.js` timesPerCycle, `Core/Study.cs` TimesPerCycle
**Ne oldu:** "Ölçüm hatası: hiç sayılmaz" (yanlış basıldı) işareti taslak düzeltmede "iş yapıldı, tekrarı sayılır" oldu. Yanlış basılan kayıt içeren gündelik 10 etüdün 8'inde standart süre %0,4 ile %1,9 fazla çıktı; kayıtlı etütlerin sonucu haber verilmeden değişecekti.
**Kök neden:** Tek işarete iki ayrı anlam yüklenmişti (iş yapıldı mı, süresi güvenilir mi); düzeltme anlamlardan birini ötekinin yerine koydu.
**Nasıl yakalandı:** Eski ve yeni sürüm yarışı (27 Aralık 2026): doğru değer senaryodan bilinen 200 gündelik etüt; "yalnız eski doğru" 8 çıktı.
**Düzeltme:** video-zaman-etudu #82: eski işaret eski anlamını korur; yeni "Süresi güvenilmez" işareti (pakette `Unreliable`) eklendi. Eski işaretli 800 etütte fark 0.
**Kural:** Kayıtlı veride duran bir işaretin, ayarın ya da kodun anlamı değiştirilmez; yeni anlam yeni bir değerle eklenir ve eski kayıtların sonucu birebir karşılaştırılır.
**Koruma:** video-zaman-etudu `Web/tests/v30.test.mjs` (`npm test`: 300 rastgele eski etüt, yanlış basma) ve `Checks/ExtraChecks.cs` (Windows işi); ortak: yok: anlam değişikliği kod kalıbından görülemez
**Türdeş:** Aynı depoda sınıf payı, Excel, paket ve aykırı düğmesi tarandı; düğme yeni işarete geçirildi, ötekiler ayrı satır aldı.
**Anahtar:** ölçüm hatası, süresi güvenilmez, yanlış basma, işaret, kayıtlı etüt, geriye uyum, Excluded, Unreliable
