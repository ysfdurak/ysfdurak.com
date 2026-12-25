<!-- bolum: Sunucu, yük ve yayın -->
### Kurum kaydının şifresi komşulara kaldı, üç komşu kayıt 0 adım attı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** `sablonlar/kurum-paketi/yuk/ortak/calistir.sh` (tarayıcı kaydı döngüsü ve ajan) (25 Aralık 2026)
**Ne oldu:** 24 Aralık gece yük testinin kurum komşu işlerinde komşu kayıtlar boş kaldı. nabiz-kurum işinde demo Nabız 12 tarayıcıda da `#sifre` bekleyip 0 adım attı ("GEÇERSİZ ÖLÇÜM · nabiz"). kalkan-kurum ve zimmet-kurum işlerinde demo Kalkan (`#bildir-bolge`) ile demo Zimmet (`a.ekipman-kutu`) aynı biçimde düştü. Aynı işte görünen `'pareto' #pareto tr` zaman aşımı Arıza Defteri'nin senaryosuna aitti; Nabız'la ilgisi yoktu (kurumsuz Nabız komşu işinde de var).
**Kök neden:** Döngü her kaydın `kayit_env`'ini (kurum site şifresi, kurum parolası) `eval "export …"` ile ana kabukta tanımlıyordu. Komşu kipinde ilk kaydedilen kurum hedefiydi; değişkenleri sonraki komşu kayıtlarına da gitti. Demo senaryoları aynı değişkene bakıp kurum girişi aradı (Nabız `YUK_SITE_SIFRESI`, Kalkan ve Zimmet `YUK_KURUM_PAROLA`). Sızıntı eskiydi. 0 adım denetimi 24 Aralık'ta (#672) geldiği için ilk kez görünür oldu.
**Nasıl yakalandı:** Nabız kurum 403 bulgusu incelenirken komşu işinin günlüğünde (koşu 51675879626) Nabız'ın `başarısız: {'basla': 12}` satırı, Kalkan ve Zimmet'in aynı satırı ile `projeler.json` `kayit_env` anahtarları yan yana kondu.
**Düzeltme:** `ortamla <kayıt> <komut>`: komut, kaydın `kayit_env`'iyle alt kabukta çalışır. Tarayıcı kaydı ve ajan bununla başlıyor, ana kabuğa hiçbir şey export edilmiyor.
**Kural:** Döngüde bir öğeye özgü ortam değişkeni ana kabukta export edilmez: alt kabuk ya da `env` ile yalnız o komuta verilir. Sıra bağımlı bir sızıntı, ilk öğede görünmez.
**Koruma:** `sablonlar/kurum-paketi/yuk/ortak/test_ayar_kontrol.py` › `KayitOrtami`. Değişken yalnız kendi kaydına gider, sonraki kayda ve kabuğa kalmaz; `ortamla` dışında `kayit_env` export'u kalmaz. Eski calistir.sh'de kırmızı.
**Türdeş:** `kurum_tohum` (`docker exec -e …`) değişkenleri zaten komut başına veriyordu. Oynatma (`oynat.mjs`) ortam değişkeni okumuyor. 24 Aralık gecesi kurum komşu işlerinde boş kalan kayıtlar yalnız bu üçüydü.
**Anahtar:** kayit_env, export, ortam değişkeni sızıntısı, komşu kipi, 0 adım, GEÇERSİZ ÖLÇÜM, calistir.sh, kurum şifresi
