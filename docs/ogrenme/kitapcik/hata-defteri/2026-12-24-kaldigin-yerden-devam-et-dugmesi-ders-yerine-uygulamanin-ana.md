<!-- bolum: Arayüz -->
### Kaldığın yerden devam et düğmesi ders yerine uygulamanın ana sayfasını açıyordu
**Etiket:** proje=ysfdurak.github.io, kesit-sql, kesit-powerbi, kesit-python, kesit-excel, kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Kesit ana sayfası, uygulama kartları (24 Aralık 2026)
**Ne oldu:** Düğme "Kaldığın yerden devam et" diyor ama uygulamanın ana sayfasına götürüyordu. Kullanıcı dersi bir kez daha arıyordu.
**Kök neden:** Uygulamalar ana sayfaya yalnız biten ders sayısını bildiriyordu; son dersin adresi hiç yazılmıyordu. Düğmenin metni elde olmayan bilgiye göre yazılmıştı.
**Nasıl yakalandı:** Kullanıcı tek uygulama gibi geçiş isteyince kartın bağlantısı kodda izlendi.
**Düzeltme:** Her uygulama çıkışta `kesit.son.*` kaydını yazar; kart dersi, ders bittiyse sıradakini açar.
**Kural:** Düğmenin metni neyi söylüyorsa testte o doğrulanır: "devam et" denince açılan ekranın başlığı son dersin adı olmalı.
**Koruma:** `ysfdurak.github.io/tests/gezinme/gezinme.py`: altı depoyu tek adreste açar; `main`'e her birleşmede ve her pazartesi.
**Türdeş:** Beş uygulamanın kartı da aynıydı, hepsi düzeltildi. 26 depoda arandı: İngilizce Atölyesi, Aday Atölyesi, Kıvılcım ve İvme düğmesi kodda doğru yere bağlı, orada çıkmadı.
**Anahtar:** devam et, kaldığın yer, bağlantı, kart, son ders
