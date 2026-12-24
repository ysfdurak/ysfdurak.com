<!-- bolum: Ürün ve iş mantığı -->
### Depo dolunca ham tarayıcı metni, bazen de sessizce kaybolan kayıt
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** video-zaman-etudu, `Web/js/store.js` (save, saveChecked), `Web/js/app.js` (guard) (24 Aralık 2026)
**Ne oldu:** Yazma hatasında pencerede yalnız tarayıcının teknik cümlesi çıkıyordu. Ayrıca depo dolduğu işlem kapanırken bildirilirse hata hiç görünmüyor, kayıt yazılmış sayılıyordu.
**Kök neden:** Hata olduğu gibi gösteriliyordu. Yazma, `put` isteğinin başarısını bekliyor, işlemin (transaction) kapanışını beklemiyordu; IndexedDB'de kota hatası çoğu zaman kapanışta gelir.
**Nasıl yakalandı:** Ham metin portföy denetiminde (`QuotaExceededError` taklidi). Sessiz kayıp, düzeltmenin testi yazılırken: kapanışta iptal eden taklit depoda `save` hata vermedi.
**Düzeltme:** Yazma `oncomplete`/`onabort` olayını bekler; hata `store.full` ya da `store.writeFailed` anahtarı taşır. Pencerede ne olduğu, değişikliğin yalnız bu pencerede durduğu ve "Şimdi yedek al" düğmesi var (TR/EN). Yedek, depoya yazılamayan son hâli de içerir.
**Kural:** IndexedDB'de "yazıldı" demek işlem kapandı demektir; `put` başarısı yetmez. Kayıt hatası iletisi üç şey söyler: ne oldu, veri nerede, şimdi ne yapılmalı.
**Koruma:** `Web/tests/v31.test.mjs` (put'ta ve kapanışta dolu depo), `Web/tests/e2e_chrome.py` (iki dilde pencere ve yedeğin içeriği).
**Türdeş:** Bu depodaki bütün etüt yazmaları (6 çağrı) aynı işlevden geçiyor. Video tutamacı (`saveHandle`) bilerek sessiz: saklanamazsa video elle bağlanır. Öteki depolardaki arama: bkz. VZE-04b-durus.md.
**Anahtar:** IndexedDB, QuotaExceededError, depo dolu, transaction, oncomplete, sessiz kayıp, yedek
