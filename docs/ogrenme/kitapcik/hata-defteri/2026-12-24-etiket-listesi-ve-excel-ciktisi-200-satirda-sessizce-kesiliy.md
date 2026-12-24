<!-- bolum: Ürün ve iş mantığı -->
### Etiket listesi ve Excel çıktısı 200 satırda sessizce kesiliyordu
**Etiket:** proje=nabiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz · `server/servis.js` `etiketler()`, `disaEtiketler()`; `server/store.js` (24 Aralık 2026)
**Ne oldu:** 432 açık etikette ekran "200 etiket" dedi; Excel dosyası da 200 satırdı. Kesildiği hiçbir yerde yazmıyordu.
**Kök neden:** Sorgudaki sınır yanıta taşınmıyordu. Excel çıktısı ekran listesinin fonksiyonunu kullandığı için aynı sınırı alıyordu. MCP'de aynı hata daha önce düzeltilmiş, ekrana bakılmamıştı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: 432 etiketle listeye bakıldı.
**Düzeltme:** Yanıt `toplam` ve `devamiVar` taşır, `atla` ile devamı gelir; ekran "200 / 432 etiket gösteriliyor" ve "Devamını göster" der. Excel bütün satırları verir. Dönem hesabındaki 5.000 kontrol sınırı 100.000'e çıktı (0.4.1).
**Kural:** Sınır koyan her sorgu, sınıra çarptığını yanıtta söyler. Dışa aktarma ekran listesinin sınırını kullanmaz.
**Koruma:** nabiz `tests/denetim-24.test.js` (NB-09), `tests/tarayici/buyuk_liste_test.py`
**Türdeş:** nabiz CSV dökümü ile 2.000 ve 5.000 satırlık dönem sınırları da sessizce kesiyordu; düzeltildi. ariza-defteri toplamı ve devamı olduğunu zaten söylüyor; nabiz-analiz veriyi pencere pencere okuyor (sorun yok).
**Anahtar:** limit, kesilen liste, 200 satır, Excel eksik, toplam
