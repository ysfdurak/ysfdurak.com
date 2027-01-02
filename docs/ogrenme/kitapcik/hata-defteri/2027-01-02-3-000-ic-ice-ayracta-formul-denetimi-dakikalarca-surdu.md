<!-- bolum: Sunucu, yük ve yayın -->
### 3.000 iç içe ayraçta formül denetimi dakikalarca sürdü
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** `web/js/is-hatasi.js` (`conditions`), yayından önce
**Ne oldu:** Yeni koşul denetimi 3.000 iç içe ayraçlı formülde iki dakikada bitmedi; tarayıcıda olsaydı sayfa donardı.
**Kök neden:** Her ayraç içi kendi parçası olarak işleniyor, dıştaki parça da içeri girip aynı yeri yeniden işliyordu. Derinlik arttıkça iş küpüyle büyüyordu.
**Nasıl yakalandı:** Kuralla birlikte yazılan uzun ve derin girdi testi.
**Düzeltme:** Bütünüyle ayraçlı parça yeniden açılmıyor; ayraç soyma 20 katla sınırlı.
**Kural:** İç içe yapıyı gezen her yeni tarama binlerce kat derinlikte süre sınırıyla denenir; her parça yalnız bir kez işlenir.
**Koruma:** `tests/is-hatasi.test.mjs` → "Uzun girdi: derin ayraç ve binlerce dal takılmaz" (6 saniye sınırı, CI).
**Türdeş:** Sorgu Haritası aynı gün denendi: 3.000 iç içe ayraç 15 ms. Başka projede DAX ya da SQL çözümleyen kod yok.
**Anahtar:** süre, derin ayraç, iç içe, küp, zor girdi, Measure Sieve
