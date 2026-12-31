<!-- bolum: Ürün ve iş mantığı -->
### Yanıtı kaybolan öneri yeniden gönderilince iki kez açıldı (tekrar)
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `app/api/command/route.ts` create, `app/uygulama.tsx` öneri formu (29 Aralık 2026)
**Ne oldu:** Sunucu öneriyi kaydetti, yanıt telefona ulaşmadı. Ekran "Bağlantı kurulamadı. Sayfayı yenileyin." dedi; yeniden gönderince aynı öneriden iki tane oldu.
**Kök neden:** İstek gönderim kimliği taşımıyordu. Aynı kural 24 Aralık'ta Emanet'te yazılmıştı, türdeş taramada İvme listede yoktu.
**Nasıl yakalandı:** Kör testin sonunda "neye bakmadık" sorusuyla yapılan zayıf internet denemesi: yanıt bilerek kesildi.
**Düzeltme:** Gönderim kimliği kişiye bağlı, öneriyle aynı toplu yazmada `ws_gonderim` tablosuna yazılır; yinelenirse ilk önerinin numarası döner. Kimlik yazılan metne bağlıdır, taslakla saklanır.
**Kural:** Kayıt açan her istek gönderim kimliği taşır. Kimlik içeriğe bağlanır: metin değişip kimlik aynı kalırsa yeni kayıt eskisinin tekrarı sanılıp kaybolur. Hata iletisi yazılanı sildirecek bir şey (sayfayı yenile) önermez.
**Koruma:** ivme-oneri-kaizen `tests/kor-test-acil.integration.cjs`, `tests/ekran/kor_test_acil.py` (CI). ortak: yok: kayıt açma yolu her projede farklı, statik kural yanlış alarm verir; yanıtı kesen deneme projenin kendi testinde.
**Türdeş:** Girişi olan on projede bakıldı (29 Aralık 2026, kod okuması): ariza-defteri, nabiz, kalkan ve emanet kimlik kullanıyor; pusula kimliği istemcide üretiyor; destek-merkezi aynı kaydı çakışma kuralıyla reddediyor. zimmet, termin-olasiligi, diyalog-atolyesi ve nabiz-analiz'de gönderim kimliği yok; yanıt kesilerek denenmedi, açık iş.
**Anahtar:** çift kayıt, idempotency, yanıt kaybı, yeniden deneme, taslak
