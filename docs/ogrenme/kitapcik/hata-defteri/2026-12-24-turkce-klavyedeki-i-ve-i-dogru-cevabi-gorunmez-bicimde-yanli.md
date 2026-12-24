<!-- bolum: Ürün ve iş mantığı -->
### Türkçe klavyedeki "ı" ve "İ" doğru cevabı görünmez biçimde yanlış yaptı
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ingilizce-ogrenme-atolyesi · `app.js` (`grN`, `nzE`) (24 Aralık 2026)
**Ne oldu:** "The fılm ended at ten" yanlış, "TİCKET" yazım hatası sayıldı; ekranda iki yazı neredeyse aynı görünüyordu.
**Kök neden:** `toLowerCase()` "İ" harfini iki karaktere çevirir, "ı" harfine hiç dokunmaz. Kelime çalışmasında dönüşüm vardı, dilbilgisinde yoktu.
**Nasıl yakalandı:** Uyumluluk gözüyle denetimde.
**Düzeltme:** İngilizce cevap sadeleştirilirken `ı` ve `İ` önce `i` yapılır.
**Kural:** Kullanıcının yazdığı İngilizce metin karşılaştırılmadan önce ı ve İ harfleri i yapılır.
**Koruma:** `ingilizce-ogrenme-atolyesi` tools/cevap-kontrol.mjs (CI: Kontroller)
**Türdeş:** Açık uçlu cevap denetimi (`nzE`) aynı hatayı taşıyordu, düzeldi. Kelime yazma (`nz`) temizdi. Dikte `grN` kullandığı için birlikte düzeldi.
**Anahtar:** Türkçe I, noktasız ı, toLowerCase, klavye, karşılaştırma
