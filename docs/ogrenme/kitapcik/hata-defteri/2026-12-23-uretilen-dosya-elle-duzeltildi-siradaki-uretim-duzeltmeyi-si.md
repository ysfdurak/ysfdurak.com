<!-- bolum: Ürün ve iş mantığı -->
### Üretilen dosya elle düzeltildi, sıradaki üretim düzeltmeyi silecekti (tekrar)
**Etiket:** proje=aday_atolyesi, kesit-python · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Aday Atölyesi `web/modules/rol/content.js` ve `web/case-data.js` (23 Aralık 2026); bir gün önce Kesit Python'da
**Ne oldu:** 64 şık ve 20 vakanın metni üretilen dosyada değiştirildi, yayına çıktı. Mülakat soruları sayfaları eski şıkları gösteriyordu; üretici yeniden çalışsa düzeltmelerin hepsi geri gidecekti.
**Kök neden:** Dosyanın bir üreticisi olduğu bakılmadan düzenlendi. 52 test geçti, çünkü hiçbiri üretilen dosyayı kaynağıyla karşılaştırmıyordu.
**Nasıl yakalandı:** Aynı sorunun dosyada iki kez geçtiği görülünce üretici arandı.
**Düzeltme:** Metinler `content/` altına taşındı, üreticiler bu dosyaları okuyor; iki çıktı da kaynaktan aynı üretiliyor.
**Kural:** İçerik dosyası değiştirilmeden önce `tools/` ve `scripts/` içinde o dosyaya yazan betik aranır; varsa düzeltme kaynağa yazılır.
**Koruma:** `aday_atolyesi/tests/check-uretim.cjs` her PR'da yeniden üretip karşılaştırır; bozuk hâlde kırmızı olduğu denendi.
**Türdeş:** Kesit Power BI ve Python'da düzeltmeler kaynak dalındadır. İngilizce Atölyesi, Ünite Atölyesi ve Hâkimiyet kitapçığında üretilen dosya zaten CI'da karşılaştırılıyor.
**Anahtar:** üretilen dosya, kaynak, üretici, content.js, build
