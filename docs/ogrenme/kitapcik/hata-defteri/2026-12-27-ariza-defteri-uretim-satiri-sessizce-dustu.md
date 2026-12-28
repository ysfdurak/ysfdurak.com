<!-- bolum: Belge ve içerik doğruluğu -->
### Diziye takılan "kotu" listesi map ile kayboldu, talimat denenmeden yazılmıştı
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ysfdurak.com, sablonlar/ice-aktarma/GUNCELLEME.md (ariza-defteri satırı); ariza-defteri, server/toplu.js (uretimYaz)
**Ne oldu:** Talimat uygulanınca üretim dosyasındaki `…;1;FL-02;;200` satırı iletisiz düştü: 4 satırın 3'ü yazıldı.
**Kök neden:** Atlananlar dizinin özelliği olarak taşınıyordu; uretimYaz `satirlar.map(...)` ile yeni dizi kuruyor.
**Nasıl yakalandı:** Şablon denetimi (5-01, 27 Aralık 2026).
**Düzeltme:** ariza-defteri #77: okuma kapısı (dosya-oku.js) hatayı kendisi fırlatır; bilgi ayrı nesneyle döner.
**Kural:** Hata bilgisi dizinin özelliği olarak taşınmaz; okuma işlevi ya fırlatır ya ayrı alan döndürür. Depolara dağıtılan talimat her akışta bir kez koşulur.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` "5-01" (npm test) · ortak: yok: talimat metni kodla denetlenemez.
**Türdeş:** toplu.js'teki öteki akış (geçmiş) etkilenmiyordu; aynı yapıya geçti.
**Anahtar:** üretim, atlanan satır, map, talimat, GUNCELLEME
