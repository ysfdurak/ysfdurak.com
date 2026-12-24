<!-- bolum: Ürün ve iş mantığı -->
### Fotoğraf deposu işlem kapanırken dolunca fotoğraf sessizce kayboluyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** durus-ergonomi, `MDB` (IndexedDB yardımcısı), saha fotoğrafı ekleme (24 Aralık 2026)
**Ne oldu:** Tarayıcı deponun dolduğunu işlem kapanırken bildirirse yalnız `abort` olayı gelir. Kod `error` dinliyordu; söz hiç sonuçlanmadı, eklenen fotoğraf ekranda görünmedi, ileti de çıkmadı.
**Kök neden:** `t.onabort` bağlı değildi.
**Nasıl yakalandı:** VZE-04 düzeltilirken IndexedDB kullanan depolarda aynı kalıp arandı.
**Düzeltme:** `t.onabort` da reddeder; `storePhoto` fotoğrafı kaydın içinde tutar.
**Kural:** IndexedDB yazmasında `oncomplete`, `onerror` ve `onabort` üçü birden bağlanır.
**Koruma:** `durus-ergonomi` tools/e2e/arayuz-test.py › test_dolu_fotograf_deposu` (eski kodda kırmızı).
**Türdeş:** Portföyde `indexedDB` geçen bütün depolar arandı. Üçü de bağlı: warehouse-decision-lab, butce-sapmasi demo. Düzeltildi: video-zaman-etudu (PR #74), otopano arşivi (aynı turdaki PR). Eksik kalan, bu grubun dışında: kalkan `web/app.js › kuyrukIslem` ve ingilizce-ogrenme-atolyesi `app.js` 458 (ikisinde `onabort` yok).
**Anahtar:** IndexedDB, onabort, kota, fotoğraf kaybı
