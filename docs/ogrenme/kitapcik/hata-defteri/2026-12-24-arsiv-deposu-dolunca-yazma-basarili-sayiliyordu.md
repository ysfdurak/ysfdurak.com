<!-- bolum: Ürün ve iş mantığı -->
### Arşiv deposu dolunca yazma "başarılı" sayılıyordu
**Etiket:** proje=otopano · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/arsiv.js › arsKv` (küp arşivi, IndexedDB) (24 Aralık 2026)
**Ne oldu:** Depo işlem kapanırken dolarsa arşiv yazılmıyor, program yazıldı sanıyordu.
**Kök neden:** Söz, `request.onsuccess` ile kapanıyordu; işlemin (transaction) bitişi beklenmiyordu.
**Nasıl yakalandı:** VZE-04 düzeltilirken `indexedDB` geçen depolar arandı; test eski kodda "yazıldı sanıldı" verdi.
**Düzeltme:** `tx.oncomplete` beklenir, `tx.onabort` ve `tx.onerror` hata verir.
**Kural:** IndexedDB yazması işlem kapanınca biter.
**Koruma:** `html/test/tarih_ve_etiket.js` son sınaması.
**Türdeş:** bkz. VZE-04b-durus.md
**Anahtar:** IndexedDB, arşiv, kota, onabort, sessiz kayıp
