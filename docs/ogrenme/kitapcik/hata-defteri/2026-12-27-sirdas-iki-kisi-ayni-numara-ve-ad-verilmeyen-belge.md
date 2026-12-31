<!-- bolum: Güvenlik ve gizlilik -->
### Aynı ilk adı taşıyan başka kişi gizli kişinin numarasını aldı; ad verilmeyen iş belgesinde listede olmayan adlar sessiz açık kaldı
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (ownerOf, tagsFor, findCandidates), `src/app.js`, `mcp/islemler.mjs`
**Ne oldu:** "Esra Emir Tosun formu doldurdu. Komşu depodan Esra Emir Hanım da imzaladı." metninde ikinci kişi [AD_1_ILK] aldı; yapay zekâ [AD_1] yazarsa başkasının tam adı açılırdı. Kargo tutanağı, İSG formu, yoklama ve sohbet dökümünde kullanıcı ad vermezse 1.431 harf ne gizleniyor ne söyleniyordu; ekran yine yeşil yazıyordu.
**Kök neden:** "Tek sahibi varsa onundur" kuralı metinde görünmeyen kişiyi hesaba katmaz. Ad bulma yalnız ad listesine dayanıyordu; belgenin düzeni (etiket, gönderen, sıra, sütun) kullanılmıyordu.
**Nasıl yakalandı:** Rövanş hakeminin yeni belge türleriyle ve aynı adlı kişi üreten hedefli ölçümle.
**Düzeltme:** sirdas #71: ilk ad ya da soyadı unvan veya hitapla geçerse ve onu taşıyan tek gizli kişi varsa aynı kişi sayılır; birden çoksa ya da başka biri olduğu anlaşılıyorsa ayrı numara verilir ve ekranda söylenir; ad belge düzeninden de bulunur; hiç ad verilmediyse "Yalnız otomatik bulunanlar gizlendi" satırı çıkar.
**Kural:** İki kaydı aynı kimliğe bağlayan kural, yalnız kesin kanıtla bağlar; belirsizse ayrı kimlik verir. "Temiz" sonucu, neyin aranmadığını da söyler.
**Koruma:** sirdas `test/duzen-adlari.test.js` (CI'da `npm test`; 3.000 liste × 2 yol) · ortak: yok: kural ürüne özgü
**Türdeş:** Tablo, Word, JSON ve MCP yolları aynı çekirdeği kullanıyor; satır sonunu ve hücreyi aşan eşleşme de aynı kurala bağlandı.
**Anahtar:** kişi bağı, numara, ilk ad, otomatik bulma, etiketli alan, WhatsApp, yoklama, yeşil yazı
