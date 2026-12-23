<!-- bolum: Belge ve içerik doğruluğu -->
### Şık kısaltılırken dersin öğrettiği kalıp silindi
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi `veri/gorevler.js`, `exb.js` (23 Aralık 2026)
**Ne oldu:** Doğru şık boyundan anlaşılmasın diye kısaltıldı. Doğru cevabın kendisi öğretilen kalıptı (“the devil is in the detail”, “err on the side of caution”); 80 kadar soruda kalıp şıktan çıktı, açıklama artık olmayan bir ifadeyi anlatıyordu. Aynı turda Power BI'da ters bir ipucu da doğdu: yanlışlardan silinen “için” doğru şıklara eklenince bu kez doğrunun işareti oldu.
**Kök neden:** Şık yalnız boyu ve kelimesiyle düzeltildi; sorunun neyi öğrettiği ve yapılan değişikliğin toplamı bakılmadan yazıldı.
**Nasıl yakalandı:** Yayından önce açıklamaların alıntıladığı ifadeler şıklarla karşılaştırıldı; “için” ise ele veren kelime listesinde görüldü.
**Düzeltme:** Kalıplar kısa cümlelerle geri kondu. Eski ve yeni yazım arasından çözücünün en az güvendiği birleşim seçildi.
**Kural:** Şık değiştirilmeden önce açıklaması okunur; tırnak içindeki ifade şıkta kalır. Her turdan sonra ele veren kelimeler iki yönde de listelenir.
**Koruma:** `ingilizce-ogrenme-atolyesi/tests/aciklama-alintisi.cjs` CI'da: açıklamanın alıntıladığı ifade şıklarda yoksa ve sayı tabanı geçerse kırmızı.
**Türdeş:** Kesit Power BI, Kesit SQL ve Aday açıklamaları aynı gün tarandı, kopuk alıntı çıkmadı.
**Anahtar:** şık, açıklama, kalıp, kör çözücü, soru bankası
