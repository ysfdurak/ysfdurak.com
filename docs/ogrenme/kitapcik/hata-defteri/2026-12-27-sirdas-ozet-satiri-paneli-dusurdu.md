<!-- bolum: Arayüz -->
### Word belgesinde kontrol paneli boş kaldı, indirme açıktı; metin ekranı açık ad parçasını söylemeden yeşil yazdı
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sirdas, `src/ofis.js` (docMask), `src/app.js` (renderCheck, renderNear), `mcp/islemler.mjs`
**Ne oldu:** Word’de `Ayşe Demir` gizliyken başka paragraftaki `Demirin` yüzünden panel TypeError ile boş kaldı, indirme düğmesi açıktı; MCP "undefined kez" yazdı. Serbest metinde aynı durum hiç söylenmedi, yeşil yazı çıktı.
**Kök neden:** Yeni özet satırı (`pieceSum`) tablo yolunda sayısıyla üretildi; Word yolu listeyi eski alanlarla yeniden kurduğu için `n` ve `owners` düştü, metin ekranı ise listeyi hiç almıyordu. Panel hatası yakalanmıyor, düğmeler panelden önce açılıyordu.
**Nasıl yakalandı:** Zor veri turu, üçüncü tur (27 Aralık 2026): denetçi dört paragraflık belgeyi gerçek tarayıcıda açtı.
**Düzeltme:** sirdas #70: Word, metin, tablo ve MCP aynı biçimi (`n`, `owners`, `near.piece`) kullanır; açık parça varken yeşil yazı çıkmaz, tek satır görünür. Panel çizilemezse hata yazar, kopyalama ve indirme kapanır.
**Kural:** Listeye yeni kayıt türü eklenince o listeyi okuyan ve yeniden kuran her yer aranıp sınanır; denetim ekranı çizilemiyorsa çıktı verilmez.
**Koruma:** sirdas `mcp/ofis.test.mjs`, `mcp/sunucu.test.mjs` (CI: `npm test`), `test/tarayici/duman_test.py` (CI: tarayıcı duman testi). ortak: yok: denetim paneli Sırdaş’a özgü.
**Türdeş:** Excel eklentisi `maskBook` çıktısını doğrudan kullanıyor, alanlar tam. JSON/XML yolu da `pieceLog` üzerinden tam.
**Anahtar:** sırdaş, kontrol paneli, undefined, pieceSum, yeşil yazı, indirme, Word, MCP
