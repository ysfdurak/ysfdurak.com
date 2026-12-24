<!-- bolum: Ürün ve iş mantığı -->
### İpucu, çözümün kendisini yazıyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel, `docs/icerik/dersler-*.js` ve `ek-alistirmalar.js`, `ipuclari` alanı (46 görev: 43 formül, 3 koşullu biçim / doğrulama / pivot) (24 Aralık 2026)
**Ne oldu:** "İpucu" düğmesine basan öğrenci cevabı aynen görüyordu; ilk ipucu yanlış cevapta da kendiliğinden gösterildiği için hiç istemeden de görüyordu.
**Kök neden:** İpucu ile çözüm ayrı yazılıyor, ikisini karşılaştıran denetim yoktu.
**Nasıl yakalandı:** Denetimde her görevin çözüm metni ipucunun içinde arandı.
**Düzeltme:** Her biri "hangi işlev, hangi sütun, hangi sırada" düzeyinde iki ya da üç adıma bölündü.
**Kural:** İpucu yolu tarif eder, cevabı yazmaz. Tek işlevli kısa görevde bile aralık ya da ölçüt öğrenciye bırakılır.
**Koruma:** kesit-excel `tests/metin-dili.test.mjs`
**Türdeş:** kesit-powerbi (KPB-02, aynı işte düzeltildi). Kesit SQL'de denetim ölçümü 0/1.517.
**Anahtar:** ipucu, çözüm, kopyalama, öğretim
