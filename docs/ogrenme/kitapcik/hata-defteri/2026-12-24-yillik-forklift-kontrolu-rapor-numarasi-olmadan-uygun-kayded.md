<!-- bolum: Ürün ve iş mantığı -->
### Yıllık forklift kontrolü rapor numarası olmadan uygun kaydediliyordu
**Etiket:** proje=kalkan · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Kalkan › Kontrol kaydı gir (24 Aralık 2026)
**Ne oldu:** Yalnız "uygun" ve tarihle kayıt giriliyor, araç bir yıl "zamanında" görünüyor, risk puanı buna dayanarak düşürülebiliyordu. Zimmet aynı kontrolde rapor istiyordu.
**Kök neden:** Yapan alanı isteğe bağlıydı; iki uygulamanın aynı kayda bakışı karşılaştırılmamıştı.
**Nasıl yakalandı:** İki uygulamada aynı forkliftin kontrolü girilince.
**Düzeltme:** Raf, kaldırma ve elektrikte yapan ve rapor numarası zorunlu (kullanıcı kararı). "Uygunsuz" kaydı bunu beklemez.
**Kural:** Belgeye dayanan kayıt belgenin numarasını ister; tehlike bildiren kayıt hiçbir zaman belge beklemez.
**Koruma:** `kalkan` tests/denetim-24.test.js (demo verisi de aynı kuralla denetlenir).
**Türdeş:** Zimmet doğruydu.
**Anahtar:** periyodik kontrol, rapor numarası, forklift
