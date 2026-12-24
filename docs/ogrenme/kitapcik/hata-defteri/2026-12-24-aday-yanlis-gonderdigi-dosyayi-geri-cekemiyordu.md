<!-- bolum: Ürün ve iş mantığı -->
### Aday yanlış gönderdiği dosyayı geri çekemiyordu
**Etiket:** proje=aday_atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** aday_atolyesi · Hesap ve ayarlar › Teslimlerim; `server/pilot-service.mjs` (24 Aralık 2026)
**Ne oldu:** Yanlış dosya yüklenince tek yol revizyondu; ilk dosya değerlendiricide kalıyordu.
**Kök neden:** Teslim yalnız ileri giden bir akış olarak tasarlandı; geri alma adımı yazılmamıştı.
**Nasıl yakalandı:** Denetimde sunucunun işlem listesi ile ekrandaki düğmeler karşılaştırıldı.
**Düzeltme:** `op=withdraw`: yalnız sahibi, taslak ya da geri bildirim yokken. Dosya silinir, `pilot_withdrawals`'ta adsız iz kalır. Koşul silme sorgusunun içinde yeniden bakılır; geri bildirim de yalnız teslim duruyorsa yazılır.
**Kural:** Dosya gönderilen her akışta "yanlış gönderdim" yolu olur; karşı taraf işe başlamadan geri alınır, iz kalır.
**Koruma:** `tests/check-geri-cek.mjs` (yetkisiz roller, iki yönlü yarış, depo hatası, eski veritabanı; CI: npm test)
**Türdeş:** Aynı serviste dosya kabul eden başka işlem yok. Öteki depolarda aranmadı.
**Anahtar:** geri çekme, dosya silme, yarış, iz kaydı, göç
