<!-- bolum: Ürün ve iş mantığı -->
### Beş Kesit uygulamasında beş ayrı kayıt kodu vardı, bir düzeltme beş kez yapılıyordu
**Etiket:** proje=kesit-sql,kesit-python,kesit-powerbi,kesit-istatistik,kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql `index.html`, kesit-python `kaynak/app.js`, kesit-powerbi `app/app.js`, kesit-excel `docs/js/durum.js`, kesit-istatistik `docs/app.js`, `v9-app.js`, `v10-alistirma.js` (24 Aralık 2026)
**Ne oldu:** Dolu depo, iki sekme, bozuk yedek düzeltmeleri her uygulamaya ayrı ayrı girdi; biri unutulunca aynı hata orada kaldı (örnek: KIS-YENI-01).
**Kök neden:** İlk uygulamadan sonra her yenisi kaydı kopyalayıp değiştirdi; ortak kaynak ve kopyayı denetleyen test yoktu.
**Nasıl yakalandı:** Beş uygulamanın yan yana denetiminde.
**Düzeltme:** Yazma, sonuç döndürme, uyarı, öbür sekmeyi dinleme ve yedek hatırlatması tek dosyada: ysfdurak.com `sablonlar/kesit-cekirdek/kesit-kayit.js`. Uygulama yalnız anahtarını, metnini ve birleştirme kuralını verir. SQL, Python ve Power BI'da bozuk kaydı koruyan kurtarma katmanına dokunulmadı, ortak parça onun üstünde ince katman.
**Kural:** Kayıt kodu değişmeden önce yayındaki sürümün kendi koduyla dolu bir kayıt ve yedek üretilir, yeni sürümde alan alan karşılaştırılır. Elle yazılmış örnek kayıt gerçek biçimi kaçırabilir. Ortak dosyanın kopyası elle değişmez.
**Koruma:** kesit-sql, kesit-python, kesit-powerbi, kesit-istatistik `tests/kayit_test.py`; kesit-excel `tests/kayit.test.mjs`; beş depoda `tests/kesit-cekirdek.cjs` (kopya kaynakla aynı mı); ysfdurak.com `sablonlar/kesit-cekirdek/kesit-cekirdek.test.mjs`
**Türdeş:** Beş deponun beşinde değişti. Beş deponun dışındaki uygulamalara bakılmadı.
**Anahtar:** localStorage, kayıt, ortak parça, kopya kod, yedek, geriye uyumluluk
