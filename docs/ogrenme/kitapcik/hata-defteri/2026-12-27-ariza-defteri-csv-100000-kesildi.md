<!-- bolum: Ürün ve iş mantığı -->
### Kayıt dışa aktarması (arizalar.csv) 100.000 satırda sessizce kesildi
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, server/servis.js (disaArizalar), server/toplu.js, server/app.js
**Ne oldu:** 166.748 kayıtlık dönemde dosyaya 100.000 satır yazıldı; eskiden yeniye sıralı olduğu için en yeni 66.748 kayıt eksikti. HTTP 200, dosyada ve başlıkta not yoktu; özet ise öteki uçtan (en yeni 100.000) kesiyordu.
**Kök neden:** Dışa aktarma, listeyle aynı sınırlı depo işlevini kullanıyor ve dosyayı bellekte tek metin olarak kuruyordu; sınır yalnız bir kod yorumunda yazıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): CSV satır sayısı, aynı süzgeçle /v1/arizalar `toplam` alanı ve SQL COUNT ile karşılaştırıldı.
**Düzeltme:** ariza-defteri #77: CSV 5.000 kayıtlık parçalarla, (başlangıç, kayıt no) anahtarıyla sayfalanarak akışla yazılır; üst sınır yok; yazarken hata olursa bağlantı koparılır.
**Kural:** K2: dışa aktarma mümkünse sınırsız (akışla) yazılır; değilse dosyanın sonuna ve arayüze "kesildi: N / M" notu düşülür.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (CI: test.yml, `npm test`): 100.001 kayıtta CSV 100.001 veri satırı, son satır en yeni kayıt, kayıt no'ları tekil; parça sınırında aynı dakikadaki kayıtlar yinelenmez. ortak: yok: akış kodu projeye özgü.
**Türdeş:** Öteki dışa aktarmalar: ozet.csv (ekipman başına satır, sınırsız), tanım CSV'leri (5.000 kayıt sınırı tanımda, sınırsız yazılır), üretim şablonu (boş). Başka kesilen dışa aktarma yok.
**Anahtar:** dışa aktarma, CSV, kesildi, akış, sayfalama, K2
