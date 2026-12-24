<!-- bolum: Ürün ve iş mantığı -->
### Cihaz deposu dolunca kayıt asılı kalıyordu, bildirim ve kitap sessizce kayboluyordu (tekrar)
**Etiket:** proje=kalkan,ingilizce-ogrenme-atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kalkan web/app.js (bağlantısız bildirim kuyruğu), ingilizce-ogrenme-atolyesi app.js (kitap yükleme) (24 Aralık 2026)
**Ne oldu:** Depo, işlem kapanırken dolarsa tarayıcı yalnız "abort" bildirir. Kod onu dinlemediği için kayıt ne bitiyor ne hata veriyordu.
**Kök neden:** Örneklerde yalnız "error" yazıyor; aynı kalıp beş projeye kopyalanmıştı.
**Nasıl yakalandı:** Zaman Etüdü, Duruş ve Otopano'da bulununca aynı kalıp bütün depolarda arandı.
**Düzeltme:** abort da dinlenir; kitap yüklemede ne yapılacağı yazar.
**Kural:** IndexedDB işleminde complete, error ve abort üçü de dinlenir.
**Koruma:** `kalkan` tests/kuyruk-abort.test.js; `ingilizce-ogrenme-atolyesi` tools/cevap-kontrol.mjs
**Türdeş:** indexedDB.open geçen bütün depolar arandı; WDL ve Bütçe demosu zaten dinliyordu.
**Anahtar:** IndexedDB, abort, depo dolu, asılı kayıt
