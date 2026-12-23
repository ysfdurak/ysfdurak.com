<!-- bolum: Ürün ve iş mantığı -->
### İngilizce alan sorularının düzeltmesi üretilen dosyaya yazılmıştı (tekrar)
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi `exb.js`, kaynağı `tools/icerik/alan_ceviri.py` ve `alan_okuma.py` (23 Aralık 2026)
**Ne oldu:** 25 alan sorusunun şıkları ve açıklamaları yalnız `exb.js`'te düzeltilmişti. `uret.py alan` çalışsa hepsi eski hâline dönecekti. Aday'daki aynı hata yazılırken İngilizce için "zaten karşılaştırılıyor" denmişti; yanlıştı.
**Kök neden:** Aynı hatanın öbür depolarda olup olmadığına kanıtla değil, hatırlayarak cevap verildi.
**Nasıl yakalandı:** Üretici geçici bir kopyada çalıştırılıp çıktısı depodakiyle karşılaştırıldı.
**Düzeltme:** Düzeltmeler kaynağa taşındı; üretim artık birebir aynı.
**Kural:** "Türdeş" satırına yalnız o depoda çalıştırılan komutun sonucu yazılır. Üretici varsa geçici kopyada çalıştırılıp fark alınır.
**Koruma:** `ingilizce-ogrenme-atolyesi/tests/uretim-denetimi.py` her PR'da yeniden üretip karşılaştırır; bozuk hâlde kırmızı olduğu denendi.
**Türdeş:** Üreticisi olan soru bankaları Aday (`tests/check-uretim.cjs`), İngilizce ve Hâkimiyet'tir. Ünite'nin birleştiricisi depoda çalışmıyor (sabit yollar); düzeltmeler hem kitaba hem `icerik/sik` kaynağına yazıldı.
**Anahtar:** üretilen dosya, kaynak, exb.js, türdeş, tekrar
