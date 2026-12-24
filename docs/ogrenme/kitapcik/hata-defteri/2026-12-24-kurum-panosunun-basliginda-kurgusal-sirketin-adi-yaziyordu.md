<!-- bolum: Belge ve içerik doğruluğu -->
### Kurum panosunun başlığında kurgusal şirketin adı yazıyordu
**Etiket:** proje=ariza-defteri · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri · `web/index.html` başlık, sekme adı, sayfa açıklaması (24 Aralık 2026)
**Ne oldu:** Kurum kipinde (SENTETIK=false) başlık "Yıldız Ev & Yaşam deposu…" ve açıklama "Veri sentetiktir" diyordu.
**Kök neden:** Örnek veri rozeti kipe bağlanmıştı, statik HTML'deki hikâye metni bağlanmamıştı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: kurum kipinde açılan pano okundu.
**Düzeltme:** `kurumBasligi()` kurum kipinde başlığı sunucuda düzenler; ad `KURUM_ADI` ayarından kaçışla yazılır, boşsa yalnız "Arıza Defteri" (0.7.1).
**Kural:** Kurum kipi testi ana sayfanın görünen metninde kurgusal ad arar; yalnız JSON yanıtına bakmak yetmez.
**Koruma:** ariza-defteri `tests/denetim-24.test.js` (AD-09)
**Türdeş:** nabiz, zimmet, kalkan ve emanet MCP talimatı kurum kipinde de kurgusal şirketi anlatıyordu; dördü de düzeltildi. Ekran başlıkları: zimmet ve kalkan demo şeridini yalnız demoda gösteriyor, emanet kendi verisinde "Yerel veri" yazıyor (sorun yok).
**Anahtar:** kurum kipi, Yıldız Ev & Yaşam, başlık, KURUM_ADI
