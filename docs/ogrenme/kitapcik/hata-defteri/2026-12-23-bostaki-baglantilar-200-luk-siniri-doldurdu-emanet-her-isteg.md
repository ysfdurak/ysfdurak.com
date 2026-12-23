<!-- bolum: Sunucu, yük ve yayın -->
### Boştaki bağlantılar 200'lük sınırı doldurdu, Emanet her isteğe 503 verdi
**Etiket:** proje=emanet · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=vps
**Nerede:** Emanet `emanet/__main__.py` (uvicorn `limit_concurrency`), `emanet/api.py` ara katmanı (23 Aralık 2026)
**Ne oldu:** Gece yük testinde kurum kurulumu 20, 21 ve 22 Aralık'ta üst üste komşu yükünde %7,2 / %11,1 / %5,8 hata verdi; 22 Aralık'ta demo da %9,2. Hataların çoğu 503'tü, `stil.css` gibi düz dosyalarda da. Girişi 503 alanın sonraki istekleri 401 oldu.
**Kök neden:** `limit_concurrency=200` uvicorn'da iş değil açık bağlantı sayar; boşta bekleyen keep-alive bağlantısı da sayılır. Yanıt biraz yavaşlayınca sınır doldu, sunucu her isteği geri çevirdi. Kilit ve şifre sırası bekleyen API istekleri de 40'lık iş parçacığı havuzunu doldurup statik dosyaları bekletti. 21 Aralık'taki düzeltme (#70) olay döngüsünü serbest bırakınca bağlantılar daha hızlı birikti.
**Nasıl yakalandı:** Sabah izleme görevi; kullanıcı "kaç gündür, kalıcı çözüm" dedi. Gece günlüklerinden üç gecelik seri çıkarıldı, yerelde tek çekirdekte aynı 503 üretildi.
**Düzeltme:** `/api` istekleri bir kapıdan geçer (`emanet/kapi.py`): aynı anda 32 iş + 6 giriş, fazlası olay döngüsünde bekler, 20 sn (giriş 45 sn) sonra 503. Havuz 48, 10'u statiğe kalır. Bağlantı sınırı 4000, yalnız emniyet. Yerel denemede kurum %67,6 → %0, demo %58,5 → %0 hata (emanet #89).
**Kural:** Yoğunluk sınırı bağlantıyı değil işi sayar; fazlası önce bekler, ancak süre dolunca reddedilir. Statik dosya ve sağlık denetimi ağır işle aynı sıraya girmez.
**Koruma:** Emanet `tests/test_kapi.py`: 300 boştaki bağlantıda statik ve API 200; kilit tutulurken havuzdan fazla API isteğinde statik 1 sn içinde (iki test eski kodda kırmızı), her PR'da. Gece yük testi hatayı eşikle kırmızıya çevirir.
**Türdeş:** Aynı kalıp `sablonlar/python-servis/servis/__main__.py` ve Nabız Analiz `analiz/__main__.py` içinde vardı (`limit_concurrency=64`); ikisine de iş kapısı eklendi, şablondaki `servis/kapi.py` Nabız Analiz'e aynen kopyalandı (ysfdurak.com #600, nabiz-analiz #27; boştaki bağlantı testi eski sınırla kırmızı). Depolarda `limit_concurrency` arandı; yalnız bu üçü çıktı. Node sunucularında bağlantı sınırı yok.
**Anahtar:** 503, limit_concurrency, uvicorn, keep-alive, bağlantı sınırı, iş parçacığı havuzu, yük testi, Emanet
